# Architecture Patterns for Gemini Live API

## Table of Contents
- [Pattern A: Backend Proxy](#pattern-a-backend-proxy)
- [Pattern B: Ephemeral Token / Direct Connection](#pattern-b-ephemeral-token--direct-connection)
- [Pattern C: Direct SDK (CLI)](#pattern-c-direct-sdk-cli)
- [When to Use Which Pattern](#when-to-use-which-pattern)
- [Combining with Other Models](#combining-with-other-models)

## Pattern A: Backend Proxy

```
Browser <--WebSocket--> FastAPI Server <--SDK/WebSocket--> Gemini Live API
```

The backend uses `google-genai` SDK to connect to Gemini. Frontend connects to backend via WebSocket. Backend proxies all audio/video/text.

**API key never leaves the server.**

### Python Backend (FastAPI)

```python
from google import genai
from fastapi import FastAPI, WebSocket
import asyncio

app = FastAPI()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.1-flash-live-preview"

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()

    config = {
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "voice_config": {
                "prebuilt_voice_config": {"voice_name": "Kore"}
            }
        },
        "system_instruction": "You are a helpful assistant.",
        "output_audio_transcription": {},
        "input_audio_transcription": {},
    }

    async with client.aio.live.connect(model=MODEL, config=config) as session:
        audio_queue = asyncio.Queue()
        video_queue = asyncio.Queue()

        async def receive_from_client():
            while True:
                data = await ws.receive_json()
                if data["type"] == "audio":
                    await audio_queue.put(data["data"])
                elif data["type"] == "video":
                    await video_queue.put(data["data"])

        async def send_audio():
            while True:
                audio_data = await audio_queue.get()
                await session.send_realtime_input(
                    audio=genai.types.Blob(
                        data=base64.b64decode(audio_data),
                        mime_type="audio/pcm;rate=16000"
                    )
                )

        async def send_video():
            while True:
                video_data = await video_queue.get()
                await session.send_realtime_input(
                    video=genai.types.Blob(
                        data=base64.b64decode(video_data),
                        mime_type="image/jpeg"
                    )
                )

        async def receive_from_gemini():
            async for response in session.receive():
                if response.server_content:
                    for part in response.server_content.model_turn.parts:
                        if part.inline_data:
                            await ws.send_json({
                                "type": "audio",
                                "data": base64.b64encode(part.inline_data.data).decode()
                            })
                    if response.server_content.output_transcription:
                        await ws.send_json({
                            "type": "transcript",
                            "text": response.server_content.output_transcription.text
                        })

        await asyncio.gather(
            receive_from_client(),
            send_audio(),
            send_video(),
            receive_from_gemini()
        )
```

### Frontend Audio Capture

```javascript
// AudioWorklet processor (pcm-processor.js)
class PCMProcessor extends AudioWorkletProcessor {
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

// Main app
const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
const audioCtx = new AudioContext({ sampleRate: 16000 });
await audioCtx.audioWorklet.addModule("pcm-processor.js");
const source = audioCtx.createMediaStreamSource(stream);
const processor = new AudioWorkletNode(audioCtx, "pcm-processor");
source.connect(processor);

processor.port.onmessage = (e) => {
    const base64 = btoa(String.fromCharCode(...new Uint8Array(e.data)));
    ws.send(JSON.stringify({ type: "audio", data: base64 }));
};
```

### Video Frame Capture

```javascript
const video = document.createElement("video");
const canvas = document.createElement("canvas");
canvas.width = 640;
canvas.height = 480;
const ctx = canvas.getContext("2d");

const stream = await navigator.mediaDevices.getUserMedia({ video: true });
video.srcObject = stream;
await video.play();

// Capture at 1 FPS (max allowed)
setInterval(() => {
    ctx.drawImage(video, 0, 0);
    const jpeg = canvas.toDataURL("image/jpeg", 0.7).split(",")[1];
    ws.send(JSON.stringify({ type: "video", data: jpeg }));
}, 1000);
```

### Screen Sharing

```javascript
const screenStream = await navigator.mediaDevices.getDisplayMedia({
    video: { frameRate: 1 }
});
// Same canvas capture pattern as video above
```

## Pattern B: Ephemeral Token / Direct Connection

```
Browser --POST /api/token--> Server (exchanges API key for ephemeral token)
Browser <--Direct WebSocket--> generativelanguage.googleapis.com
```

Lower latency. Backend only provisions tokens. All data flows directly browser-to-Google.

### Token Server (Python)

```python
from aiohttp import web
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def get_token(request):
    token_response = await client.aio.auth_tokens.create(
        config={"uses": 1}  # single-use token
    )
    return web.json_response({
        "token": token_response.token,
        "expires_at": token_response.expire_time
    })

app = web.Application()
app.router.add_post("/api/token", get_token)
```

### Direct Browser Connection

```javascript
// 1. Get ephemeral token
const { token } = await fetch("/api/token", { method: "POST" }).then(r => r.json());

// 2. Connect directly to Gemini
const MODEL = "gemini-3.1-flash-live-preview";
const ws = new WebSocket(
    `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1alpha.GenerativeService.BidiGenerateContentConstrained?access_token=${token}`
);

// 3. Send setup message
ws.onopen = () => {
    ws.send(JSON.stringify({
        setup: {
            model: `models/${MODEL}`,
            generationConfig: {
                responseModalities: ["AUDIO"],
                speechConfig: {
                    voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } }
                }
            },
            systemInstruction: { parts: [{ text: "You are helpful." }] },
            tools: [{ functionDeclarations: [...] }],
            realtimeInputConfig: {
                automaticActivityDetection: {
                    disabled: false,
                    startOfSpeechSensitivity: "START_SENSITIVITY_LOW",
                    endOfSpeechSensitivity: "END_SENSITIVITY_LOW",
                    silenceDurationMs: 100
                }
            },
            outputAudioTranscription: {},
            inputAudioTranscription: {}
        }
    }));
};

// 4. Stream audio
ws.send(JSON.stringify({
    realtimeInput: {
        audio: { mimeType: "audio/pcm;rate=16000", data: base64AudioChunk }
    }
}));

// 5. Handle responses
ws.onmessage = (event) => {
    const msg = JSON.parse(event.data);
    if (msg.serverContent?.modelTurn?.parts) {
        for (const part of msg.serverContent.modelTurn.parts) {
            if (part.inlineData) playAudio(part.inlineData.data);
        }
    }
    if (msg.toolCall) handleToolCall(msg.toolCall);
};
```

## Pattern C: Direct SDK (CLI)

Simplest pattern. No web server. Terminal only.

### Python

```python
import asyncio, base64
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def main():
    config = {
        "response_modalities": ["AUDIO"],
        "speech_config": {
            "voice_config": {
                "prebuilt_voice_config": {"voice_name": "Kore"}
            }
        }
    }

    async with client.aio.live.connect(
        model="gemini-3.1-flash-live-preview", config=config
    ) as session:
        # Send audio from microphone (using pyaudio)
        await session.send_realtime_input(
            audio=genai.types.Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
        )

        # Receive responses
        async for response in session.receive():
            if response.server_content:
                for part in response.server_content.model_turn.parts:
                    if part.inline_data:
                        play_audio(part.inline_data.data)

asyncio.run(main())
```

### Node.js / TypeScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const session = await ai.live.connect({
    model: "gemini-3.1-flash-live-preview",
    config: {
        responseModalities: ["AUDIO"],
        speechConfig: {
            voiceConfig: { prebuiltVoiceConfig: { voiceName: "Kore" } }
        }
    }
});

session.onMessage = (msg) => {
    if (msg.serverContent?.modelTurn?.parts) {
        for (const part of msg.serverContent.modelTurn.parts) {
            if (part.inlineData) playAudio(part.inlineData.data);
        }
    }
};

// Send audio chunks
session.sendRealtimeInput({ audio: { mimeType: "audio/pcm;rate=16000", data: base64 } });
```

## When to Use Which Pattern

| Pattern | Latency | Security | Complexity | Best For |
|---|---|---|---|---|
| **A: Backend Proxy** | Higher (double hop) | Best (key on server) | Medium | Production B2B apps, apps needing server-side logic |
| **B: Ephemeral Token** | Lowest | Good (short-lived tokens) | Medium | Consumer-facing apps needing low latency |
| **C: Direct SDK** | N/A | API key on device | Low | CLIs, internal tools, prototyping |

## Combining with Other Models

### Gemini Live + Other Gemini Models

Use Live API for real-time conversation, other Gemini models for async processing:

```
User speaks --> Gemini Live (real-time response)
                    |
                    +--> Tool call: "analyze_document"
                            |
                            +--> Gemini 3.1 Flash (analyze uploaded PDF)
                            +--> Return result to Live session
```

### Gemini Live + Embeddings (RAG)

Combine with Gemini Embedding 2 for knowledge-grounded conversations:

```
User asks question via voice
    |
    +--> Gemini Live receives audio
    +--> Tool call: "search_knowledge_base"
            |
            +--> Embed query with Gemini Embedding 2
            +--> Vector search in Pinecone/Weaviate
            +--> Return relevant docs
    +--> Gemini Live speaks answer grounded in docs
```

### Gemini Live + Image Generation

Voice-controlled image creation:

```
User: "Create a logo with a mountain and sunset"
    |
    +--> Gemini Live understands request
    +--> Tool call: "generate_image"
            |
            +--> Gemini 3.1 Flash (image gen) or Imagen 4
            +--> Return image URL
    +--> Gemini Live: "I've created your logo, take a look!"
```

### Multi-Agent with Gemini Live as Frontend

```
User <--voice--> Gemini Live Agent (orchestrator)
                    |
                    +--> Gemini Flash (research agent)
                    +--> Gemini Flash (writing agent)
                    +--> Gemini Flash (code agent)
                    +--> External APIs (CRM, calendar, etc.)
```

### Function Calling for Tool Integration

```python
tools = [
    {
        "function_declarations": [
            {
                "name": "search_products",
                "description": "Search product catalog",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"},
                        "category": {"type": "string"}
                    },
                    "required": ["query"]
                }
            },
            {
                "name": "place_order",
                "description": "Place an order for a product",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_id": {"type": "string"},
                        "quantity": {"type": "integer"}
                    },
                    "required": ["product_id", "quantity"]
                }
            }
        ]
    }
]

# Handle tool calls in receive loop
async for response in session.receive():
    if response.tool_call:
        for fc in response.tool_call.function_calls:
            if fc.name == "search_products":
                result = search_products(**fc.args)
            elif fc.name == "place_order":
                result = place_order(**fc.args)

            await session.send_tool_response(
                function_responses=[{
                    "id": fc.id,
                    "name": fc.name,
                    "response": {"result": result}
                }]
            )
```
