# Live API Reference

## Table of Contents

- [Overview](#overview)
- [Models](#models)
- [Python Example](#python-example)
- [JavaScript Example](#javascript-example)
- [Key Concepts](#key-concepts)

---

## Overview

The Live API enables low-latency, real-time voice and video interactions via **WebSocket** connections. It processes continuous streams of audio, video, or text for immediate spoken responses.

**Key features**:
- Voice Activity Detection (automatic interruption handling)
- Tool use and function calling in real-time
- Session management for long-running conversations
- Ephemeral tokens for secure client-side authentication

---

## Models

| Model | ID | Best For |
|-------|-----|---------|
| Flash Live | `gemini-2.5-flash-native-audio-preview-12-2025` | Real-time voice/video agents |
| Flash TTS | `gemini-2.5-flash-preview-tts` | Text-to-speech, low-latency |
| Pro TTS | `gemini-2.5-pro-preview-tts` | High-fidelity speech (podcasts, audiobooks) |

---

## Python Example

### Prerequisites

```bash
pip install google-genai pyaudio
```

### Full Real-time Audio Chat

```python
import asyncio
from google import genai
import pyaudio

client = genai.Client()

# Audio config
FORMAT = pyaudio.paInt16
CHANNELS = 1
SEND_SAMPLE_RATE = 16000
RECEIVE_SAMPLE_RATE = 24000
CHUNK_SIZE = 1024

pya = pyaudio.PyAudio()

# Live API config
MODEL = "gemini-2.5-flash-native-audio-preview-12-2025"
CONFIG = {
    "response_modalities": ["AUDIO"],
    "system_instruction": "You are a helpful and friendly AI assistant.",
}

audio_queue_output = asyncio.Queue()
audio_queue_mic = asyncio.Queue(maxsize=5)

async def listen_audio():
    """Captures mic input."""
    mic_info = pya.get_default_input_device_info()
    stream = await asyncio.to_thread(
        pya.open, format=FORMAT, channels=CHANNELS,
        rate=SEND_SAMPLE_RATE, input=True,
        input_device_index=mic_info["index"],
        frames_per_buffer=CHUNK_SIZE,
    )
    while True:
        data = await asyncio.to_thread(stream.read, CHUNK_SIZE)
        await audio_queue_mic.put({"data": data, "mime_type": "audio/pcm"})

async def send_realtime(session):
    """Sends mic audio to the model."""
    while True:
        msg = await audio_queue_mic.get()
        await session.send_realtime_input(audio=msg)

async def receive_audio(session):
    """Receives model audio responses."""
    while True:
        turn = session.receive()
        async for response in turn:
            if response.server_content and response.server_content.model_turn:
                for part in response.server_content.model_turn.parts:
                    if part.inline_data and isinstance(part.inline_data.data, bytes):
                        audio_queue_output.put_nowait(part.inline_data.data)
        # Clear queue on interruption
        while not audio_queue_output.empty():
            audio_queue_output.get_nowait()

async def play_audio():
    """Plays received audio."""
    stream = await asyncio.to_thread(
        pya.open, format=FORMAT, channels=CHANNELS,
        rate=RECEIVE_SAMPLE_RATE, output=True,
    )
    while True:
        data = await audio_queue_output.get()
        await asyncio.to_thread(stream.write, data)

async def run():
    async with client.aio.live.connect(model=MODEL, config=CONFIG) as session:
        print("Connected! Start speaking...")
        async with asyncio.TaskGroup() as tg:
            tg.create_task(send_realtime(session))
            tg.create_task(listen_audio())
            tg.create_task(receive_audio(session))
            tg.create_task(play_audio())

if __name__ == "__main__":
    asyncio.run(run())
```

---

## JavaScript Example

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const session = await ai.live.connect({
    model: "gemini-2.5-flash-native-audio-preview-12-2025",
    config: {
        responseModalities: ["AUDIO"],
        systemInstruction: "You are a helpful assistant.",
    },
});

// Send text
session.sendClientContent({ turns: "Hello, how are you?" });

// Receive responses
for await (const message of session) {
    if (message.serverContent?.modelTurn) {
        for (const part of message.serverContent.modelTurn.parts) {
            if (part.inlineData) {
                // Process audio data
                console.log("Received audio chunk");
            }
        }
    }
}
```

---

## Key Concepts

### Audio Format

| Direction | Format | Sample Rate |
|-----------|--------|-------------|
| Input (mic) | PCM 16-bit mono | 16,000 Hz |
| Output (speaker) | PCM 16-bit mono | 24,000 Hz |

### Voice Activity Detection

The model automatically detects when the user starts/stops speaking. When the user interrupts, the model stops its current response.

### Session Management

For long-running conversations, use session tokens to maintain state across reconnections.

### Ephemeral Tokens

For client-side (browser) authentication, use ephemeral tokens instead of exposing API keys:

```python
# Server-side: generate ephemeral token
token = client.auth.create_ephemeral_token()

# Client-side: use token for Live API WebSocket connection
```
