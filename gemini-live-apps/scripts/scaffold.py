#!/usr/bin/env python3
"""Scaffold a new Gemini Live API project.

Usage:
    python scaffold.py <app-name> --pattern <proxy|ephemeral|cli> [--features audio,video,tools,search]

Examples:
    python scaffold.py my-voice-agent --pattern proxy --features audio,tools
    python scaffold.py my-tutor --pattern ephemeral --features audio,video,tools
    python scaffold.py my-cli-bot --pattern cli --features audio
"""

import argparse
import os
import sys
import stat

PATTERNS = ["proxy", "ephemeral", "cli"]
FEATURES = ["audio", "video", "tools", "search", "transcription"]


def create_env_example(path):
    with open(os.path.join(path, ".env.example"), "w") as f:
        f.write("GEMINI_API_KEY=your_api_key_here\n")


def create_gitignore(path):
    with open(os.path.join(path, ".gitignore"), "w") as f:
        f.write(".env\n__pycache__/\nnode_modules/\n.venv/\n*.pyc\n")


def create_requirements(path, pattern):
    deps = ["google-genai", "python-dotenv"]
    if pattern == "proxy":
        deps.extend(["fastapi", "uvicorn", "websockets"])
    elif pattern == "ephemeral":
        deps.extend(["aiohttp"])
    elif pattern == "cli":
        deps.extend(["pyaudio"])
    with open(os.path.join(path, "requirements.txt"), "w") as f:
        f.write("\n".join(deps) + "\n")


def build_config(features):
    lines = [
        '    config = {',
        '        "response_modalities": ["AUDIO"],',
        '        "speech_config": {',
        '            "voice_config": {',
        '                "prebuilt_voice_config": {"voice_name": "Kore"}',
        '            }',
        '        },',
        '        "system_instruction": "You are a helpful assistant.",',
    ]
    if "transcription" in features or "audio" in features:
        lines.append('        "output_audio_transcription": {},')
        lines.append('        "input_audio_transcription": {},')
    if "tools" in features:
        lines.append('        "tools": [{"function_declarations": TOOL_DECLARATIONS}],')
    if "search" in features:
        lines.append('        "tools": [{"google_search": {}}],')
    lines.append('    }')
    return "\n".join(lines)


def build_tool_declarations(features):
    if "tools" not in features:
        return ""
    return '''
TOOL_DECLARATIONS = [
    {
        "name": "example_action",
        "description": "An example tool the AI can call mid-conversation",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The user query"}
            },
            "required": ["query"]
        }
    }
]


def handle_tool_call(name, args):
    """Handle function calls from Gemini. Add your tool implementations here."""
    if name == "example_action":
        return {"result": f"Processed: {args.get('query', '')}"}
    return {"error": f"Unknown tool: {name}"}
'''


def build_tool_handler():
    return '''
                if response.tool_call:
                    for fc in response.tool_call.function_calls:
                        result = handle_tool_call(fc.name, fc.args)
                        await session.send_tool_response(
                            function_responses=[{
                                "id": fc.id,
                                "name": fc.name,
                                "response": result
                            }]
                        )'''


def create_proxy_app(path, features):
    config_block = build_config(features)
    tool_decl = build_tool_declarations(features)
    tool_handler = build_tool_handler() if "tools" in features else ""

    video_sender = ""
    if "video" in features:
        video_sender = '''
        async def send_video():
            while True:
                video_data = await video_queue.get()
                await session.send_realtime_input(
                    video=genai.types.Blob(
                        data=base64.b64decode(video_data),
                        mime_type="image/jpeg"
                    )
                )
'''

    video_queue_init = '        video_queue = asyncio.Queue()\n' if "video" in features else ""
    video_task = "            send_video()," if "video" in features else ""
    video_recv = ""
    if "video" in features:
        video_recv = '''
                    elif data["type"] == "video":
                        await video_queue.put(data["data"])'''

    main_py = f'''#!/usr/bin/env python3
"""Gemini Live API - Backend Proxy Pattern"""

import asyncio
import base64
import json
import os

from dotenv import load_dotenv
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from google import genai

load_dotenv()

app = FastAPI()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.1-flash-live-preview"
{tool_decl}

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()

{config_block}

    async with client.aio.live.connect(model=MODEL, config=config) as session:
        audio_queue = asyncio.Queue()
{video_queue_init}
        async def receive_from_client():
            try:
                while True:
                    data = await ws.receive_json()
                    if data["type"] == "audio":
                        await audio_queue.put(data["data"]){video_recv}
            except WebSocketDisconnect:
                pass

        async def send_audio():
            while True:
                audio_data = await audio_queue.get()
                await session.send_realtime_input(
                    audio=genai.types.Blob(
                        data=base64.b64decode(audio_data),
                        mime_type="audio/pcm;rate=16000"
                    )
                )
{video_sender}
        async def receive_from_gemini():
            async for response in session.receive():
                if response.server_content:
                    if response.server_content.model_turn:
                        for part in response.server_content.model_turn.parts:
                            if part.inline_data:
                                await ws.send_json({{
                                    "type": "audio",
                                    "data": base64.b64encode(part.inline_data.data).decode()
                                }})
                    if response.server_content.output_transcription:
                        await ws.send_json({{
                            "type": "transcript",
                            "text": response.server_content.output_transcription.text
                        }}){tool_handler}

        await asyncio.gather(
            receive_from_client(),
            send_audio(),
{video_task}
            receive_from_gemini()
        )


@app.get("/")
async def root():
    return {{"status": "ok", "model": MODEL}}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''
    with open(os.path.join(path, "main.py"), "w") as f:
        f.write(main_py)

    # Create frontend
    frontend_dir = os.path.join(path, "frontend")
    os.makedirs(frontend_dir, exist_ok=True)

    index_html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gemini Live Agent</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: system-ui; background: #0a0a0a; color: #fff; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
        .container { text-align: center; max-width: 600px; padding: 2rem; }
        h1 { margin-bottom: 1rem; font-size: 1.5rem; }
        .status { color: #888; margin-bottom: 2rem; }
        .status.connected { color: #4ade80; }
        .status.error { color: #f87171; }
        button { padding: 1rem 2rem; font-size: 1.1rem; border: none; border-radius: 12px; cursor: pointer; transition: all 0.2s; }
        button.start { background: #3b82f6; color: white; }
        button.start:hover { background: #2563eb; }
        button.stop { background: #ef4444; color: white; }
        button.stop:hover { background: #dc2626; }
        button:disabled { opacity: 0.5; cursor: not-allowed; }
        #transcript { margin-top: 2rem; text-align: left; max-height: 300px; overflow-y: auto; padding: 1rem; background: #1a1a1a; border-radius: 8px; font-size: 0.9rem; line-height: 1.6; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Gemini Live Agent</h1>
        <p class="status" id="status">Disconnected</p>
        <button class="start" id="toggleBtn" onclick="toggleSession()">Start Conversation</button>
        <div id="transcript"></div>
    </div>
    <script src="app.js"></script>
</body>
</html>'''
    with open(os.path.join(frontend_dir, "index.html"), "w") as f:
        f.write(index_html)

    app_js = '''let ws = null;
let audioCtx = null;
let mediaStream = null;
let isRunning = false;

const statusEl = document.getElementById("status");
const toggleBtn = document.getElementById("toggleBtn");
const transcriptEl = document.getElementById("transcript");

async function toggleSession() {
    if (isRunning) {
        stopSession();
    } else {
        await startSession();
    }
}

async function startSession() {
    try {
        ws = new WebSocket(`ws://${location.host}/ws`);
        ws.onopen = () => {
            statusEl.textContent = "Connected";
            statusEl.className = "status connected";
            toggleBtn.textContent = "Stop";
            toggleBtn.className = "stop";
            isRunning = true;
            startAudioCapture();
        };
        ws.onmessage = (event) => {
            const msg = JSON.parse(event.data);
            if (msg.type === "audio") playAudio(msg.data);
            if (msg.type === "transcript") addTranscript(msg.text);
        };
        ws.onclose = () => stopSession();
        ws.onerror = () => {
            statusEl.textContent = "Error";
            statusEl.className = "status error";
        };
    } catch (err) {
        console.error(err);
    }
}

function stopSession() {
    if (ws) ws.close();
    if (mediaStream) mediaStream.getTracks().forEach(t => t.stop());
    if (audioCtx) audioCtx.close();
    ws = null;
    mediaStream = null;
    audioCtx = null;
    isRunning = false;
    statusEl.textContent = "Disconnected";
    statusEl.className = "status";
    toggleBtn.textContent = "Start Conversation";
    toggleBtn.className = "start";
}

async function startAudioCapture() {
    mediaStream = await navigator.mediaDevices.getUserMedia({ audio: true });
    audioCtx = new AudioContext({ sampleRate: 16000 });
    const source = audioCtx.createMediaStreamSource(mediaStream);

    await audioCtx.audioWorklet.addModule("pcm-processor.js");
    const processor = new AudioWorkletNode(audioCtx, "pcm-processor");
    source.connect(processor);

    processor.port.onmessage = (e) => {
        if (ws && ws.readyState === WebSocket.OPEN) {
            const base64 = arrayBufferToBase64(e.data);
            ws.send(JSON.stringify({ type: "audio", data: base64 }));
        }
    };
}

function playAudio(base64Data) {
    const bytes = atob(base64Data);
    const buffer = new ArrayBuffer(bytes.length);
    const view = new Uint8Array(buffer);
    for (let i = 0; i < bytes.length; i++) view[i] = bytes.charCodeAt(i);

    const pcm16 = new Int16Array(buffer);
    const float32 = new Float32Array(pcm16.length);
    for (let i = 0; i < pcm16.length; i++) float32[i] = pcm16[i] / 32768;

    const playCtx = new AudioContext({ sampleRate: 24000 });
    const audioBuffer = playCtx.createBuffer(1, float32.length, 24000);
    audioBuffer.getChannelData(0).set(float32);
    const source = playCtx.createBufferSource();
    source.buffer = audioBuffer;
    source.connect(playCtx.destination);
    source.start();
}

function addTranscript(text) {
    transcriptEl.innerHTML += `<p>${text}</p>`;
    transcriptEl.scrollTop = transcriptEl.scrollHeight;
}

function arrayBufferToBase64(buffer) {
    const bytes = new Uint8Array(buffer);
    let binary = "";
    for (let i = 0; i < bytes.length; i++) binary += String.fromCharCode(bytes[i]);
    return btoa(binary);
}
'''
    with open(os.path.join(frontend_dir, "app.js"), "w") as f:
        f.write(app_js)

    pcm_processor = '''class PCMProcessor extends AudioWorkletProcessor {
    process(inputs) {
        const input = inputs[0][0];
        if (input) {
            const pcm16 = new Int16Array(input.length);
            for (let i = 0; i < input.length; i++) {
                pcm16[i] = Math.max(-32768, Math.min(32767, input[i] * 32768));
            }
            this.port.postMessage(pcm16.buffer);
        }
        return true;
    }
}
registerProcessor("pcm-processor", PCMProcessor);
'''
    with open(os.path.join(frontend_dir, "pcm-processor.js"), "w") as f:
        f.write(pcm_processor)


def create_ephemeral_app(path, features):
    config_block = build_config(features)

    server_py = f'''#!/usr/bin/env python3
"""Gemini Live API - Ephemeral Token Pattern. Browser connects directly to Gemini."""

import os
from aiohttp import web
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


async def get_token(request):
    """Exchange API key for a short-lived ephemeral token."""
    token_response = await client.aio.auth_tokens.create(config={{"uses": 1}})
    return web.json_response({{
        "token": token_response.token,
    }})


async def index(request):
    return web.FileResponse("frontend/index.html")


app = web.Application()
app.router.add_post("/api/token", get_token)
app.router.add_get("/", index)
app.router.add_static("/", "frontend")

if __name__ == "__main__":
    web.run_app(app, port=8000)
'''
    with open(os.path.join(path, "server.py"), "w") as f:
        f.write(server_py)

    # Create frontend
    frontend_dir = os.path.join(path, "frontend")
    os.makedirs(frontend_dir, exist_ok=True)

    with open(os.path.join(frontend_dir, "index.html"), "w") as f:
        f.write('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gemini Live Agent (Direct)</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: system-ui; background: #0a0a0a; color: #fff; display: flex; justify-content: center; align-items: center; min-height: 100vh; }
        .container { text-align: center; max-width: 600px; padding: 2rem; }
        h1 { margin-bottom: 1rem; }
        .status { color: #888; margin-bottom: 2rem; }
        .status.connected { color: #4ade80; }
        button { padding: 1rem 2rem; font-size: 1.1rem; border: none; border-radius: 12px; cursor: pointer; background: #3b82f6; color: white; }
        button:hover { background: #2563eb; }
        #transcript { margin-top: 2rem; text-align: left; max-height: 300px; overflow-y: auto; padding: 1rem; background: #1a1a1a; border-radius: 8px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Gemini Live (Direct Connection)</h1>
        <p class="status" id="status">Ready</p>
        <button onclick="start()">Start Conversation</button>
        <div id="transcript"></div>
    </div>
    <script src="app.js"></script>
</body>
</html>''')

    with open(os.path.join(frontend_dir, "app.js"), "w") as f:
        f.write('''const MODEL = "gemini-3.1-flash-live-preview";
const API_VERSION = "v1alpha";

async function start() {
    const statusEl = document.getElementById("status");

    // 1. Get ephemeral token
    const { token } = await fetch("/api/token", { method: "POST" }).then(r => r.json());

    // 2. Connect directly to Gemini
    const url = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.${API_VERSION}.GenerativeService.BidiGenerateContentConstrained?access_token=${token}`;
    const ws = new WebSocket(url);

    ws.onopen = () => {
        statusEl.textContent = "Connected";
        statusEl.className = "status connected";

        // 3. Send setup
        ws.send(JSON.stringify({
            setup: {
                model: `models/${MODEL}`,
                generationConfig: {
                    responseModalities: ["AUDIO"],
                    speechConfig: {
                        voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } }
                    }
                },
                systemInstruction: { parts: [{ text: "You are a helpful assistant." }] },
                outputAudioTranscription: {},
                inputAudioTranscription: {},
                realtimeInputConfig: {
                    automaticActivityDetection: {
                        disabled: false,
                        startOfSpeechSensitivity: "START_SENSITIVITY_LOW",
                        endOfSpeechSensitivity: "END_SENSITIVITY_LOW",
                        silenceDurationMs: 100
                    }
                }
            }
        }));

        startAudioCapture(ws);
    };

    ws.onmessage = (event) => {
        const msg = JSON.parse(event.data);
        if (msg.serverContent?.modelTurn?.parts) {
            for (const part of msg.serverContent.modelTurn.parts) {
                if (part.inlineData) playAudio(part.inlineData.data);
            }
        }
        if (msg.serverContent?.outputTranscription?.text) {
            document.getElementById("transcript").innerHTML +=
                `<p>${msg.serverContent.outputTranscription.text}</p>`;
        }
    };
}

async function startAudioCapture(ws) {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const audioCtx = new AudioContext({ sampleRate: 16000 });
    await audioCtx.audioWorklet.addModule("pcm-processor.js");
    const source = audioCtx.createMediaStreamSource(stream);
    const processor = new AudioWorkletNode(audioCtx, "pcm-processor");
    source.connect(processor);

    processor.port.onmessage = (e) => {
        if (ws.readyState === WebSocket.OPEN) {
            const bytes = new Uint8Array(e.data);
            let binary = "";
            for (let i = 0; i < bytes.length; i++) binary += String.fromCharCode(bytes[i]);
            const base64 = btoa(binary);
            ws.send(JSON.stringify({
                realtimeInput: { audio: { mimeType: "audio/pcm;rate=16000", data: base64 } }
            }));
        }
    };
}

function playAudio(base64Data) {
    const bytes = atob(base64Data);
    const buffer = new ArrayBuffer(bytes.length);
    const view = new Uint8Array(buffer);
    for (let i = 0; i < bytes.length; i++) view[i] = bytes.charCodeAt(i);
    const pcm16 = new Int16Array(buffer);
    const float32 = new Float32Array(pcm16.length);
    for (let i = 0; i < pcm16.length; i++) float32[i] = pcm16[i] / 32768;
    const ctx = new AudioContext({ sampleRate: 24000 });
    const audioBuffer = ctx.createBuffer(1, float32.length, 24000);
    audioBuffer.getChannelData(0).set(float32);
    const source = ctx.createBufferSource();
    source.buffer = audioBuffer;
    source.connect(ctx.destination);
    source.start();
}
''')

    with open(os.path.join(frontend_dir, "pcm-processor.js"), "w") as f:
        f.write('''class PCMProcessor extends AudioWorkletProcessor {
    process(inputs) {
        const input = inputs[0][0];
        if (input) {
            const pcm16 = new Int16Array(input.length);
            for (let i = 0; i < input.length; i++) {
                pcm16[i] = Math.max(-32768, Math.min(32767, input[i] * 32768));
            }
            this.port.postMessage(pcm16.buffer);
        }
        return true;
    }
}
registerProcessor("pcm-processor", PCMProcessor);
''')


def create_cli_app(path, features):
    tool_decl = build_tool_declarations(features)

    main_py = f'''#!/usr/bin/env python3
"""Gemini Live API - CLI Voice Agent"""

import asyncio
import os
import sys

from dotenv import load_dotenv
from google import genai

load_dotenv()

try:
    import pyaudio
except ImportError:
    print("Install pyaudio: pip install pyaudio")
    sys.exit(1)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.1-flash-live-preview"

INPUT_RATE = 16000
OUTPUT_RATE = 24000
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
{tool_decl}

async def main():
    config = {{
        "response_modalities": ["AUDIO"],
        "speech_config": {{
            "voice_config": {{
                "prebuilt_voice_config": {{"voice_name": "Kore"}}
            }}
        }},
        "system_instruction": "You are a helpful voice assistant.",
    }}

    pa = pyaudio.PyAudio()

    # Input stream (microphone)
    input_stream = pa.open(
        format=FORMAT, channels=CHANNELS, rate=INPUT_RATE,
        input=True, frames_per_buffer=CHUNK
    )

    # Output stream (speaker)
    output_stream = pa.open(
        format=FORMAT, channels=CHANNELS, rate=OUTPUT_RATE,
        output=True, frames_per_buffer=CHUNK
    )

    print("Connecting to Gemini Live...")

    async with client.aio.live.connect(model=MODEL, config=config) as session:
        print("Connected! Start speaking...")

        async def send_audio():
            while True:
                data = input_stream.read(CHUNK, exception_on_overflow=False)
                await session.send_realtime_input(
                    audio=genai.types.Blob(data=data, mime_type="audio/pcm;rate=16000")
                )
                await asyncio.sleep(0.01)

        async def receive_audio():
            async for response in session.receive():
                if response.server_content and response.server_content.model_turn:
                    for part in response.server_content.model_turn.parts:
                        if part.inline_data:
                            output_stream.write(part.inline_data.data)

        try:
            await asyncio.gather(send_audio(), receive_audio())
        except KeyboardInterrupt:
            print("\\nDisconnected.")
        finally:
            input_stream.stop_stream()
            input_stream.close()
            output_stream.stop_stream()
            output_stream.close()
            pa.terminate()


if __name__ == "__main__":
    asyncio.run(main())
'''
    with open(os.path.join(path, "main.py"), "w") as f:
        f.write(main_py)


def main():
    parser = argparse.ArgumentParser(description="Scaffold a Gemini Live API project")
    parser.add_argument("name", help="Project name")
    parser.add_argument("--pattern", choices=PATTERNS, default="proxy", help="Architecture pattern")
    parser.add_argument("--features", default="audio,transcription", help="Comma-separated features")
    parser.add_argument("--output", default=".", help="Output directory")
    args = parser.parse_args()

    features = [f.strip() for f in args.features.split(",")]
    project_path = os.path.join(args.output, args.name)

    if os.path.exists(project_path):
        print(f"Error: {project_path} already exists")
        sys.exit(1)

    os.makedirs(project_path)
    print(f"Creating {args.name} with pattern={args.pattern}, features={features}")

    create_env_example(project_path)
    create_gitignore(project_path)
    create_requirements(project_path, args.pattern)

    if args.pattern == "proxy":
        create_proxy_app(project_path, features)
    elif args.pattern == "ephemeral":
        create_ephemeral_app(project_path, features)
    elif args.pattern == "cli":
        create_cli_app(project_path, features)

    print(f"\nProject created at: {project_path}")
    print(f"\nNext steps:")
    print(f"  cd {args.name}")
    print(f"  cp .env.example .env  # Add your GEMINI_API_KEY")
    print(f"  pip install -r requirements.txt")
    if args.pattern == "proxy":
        print(f"  python main.py  # Starts on http://localhost:8000")
    elif args.pattern == "ephemeral":
        print(f"  python server.py  # Starts on http://localhost:8000")
    elif args.pattern == "cli":
        print(f"  python main.py  # Start talking!")


if __name__ == "__main__":
    main()
