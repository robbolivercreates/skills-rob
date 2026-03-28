---
name: gemini-voice-agent
description: Creates real-time, low-latency voice agents using the Gemini Live API. Use for building conversational AI applications that process and respond to continuous streams of audio.
---

# Gemini Voice Agent (Live API)

## Description
This skill is designed to build interactive, real-time voice agents using the **Gemini Live API**. It enables low-latency, human-like spoken conversations by processing continuous streams of audio and delivering immediate responses. This is ideal for creating natural and engaging conversational experiences.

## Instructions

### 1. Implementation Approach

The Live API uses **WebSockets** for communication. You have two main implementation choices:

*   **Client-to-Server (Recommended for Performance):** Your frontend application connects directly to the Live API. This minimizes latency but requires using **ephemeral tokens** for security instead of standard API keys.
*   **Server-to-Server:** Your backend acts as a proxy, receiving audio from the client and forwarding it to the Live API. This adds a layer of security but can increase latency.

### 2. Core Features to Leverage

*   **Voice Activity Detection (VAD):** The API automatically detects when the user starts and stops speaking, enabling natural turn-taking in conversation.
*   **Tool Use and Function Calling:** Your voice agent can interact with external APIs and tools. For example, it could check the weather, book an appointment, or control a smart home device in response to a spoken command.
*   **Session Management:** Maintain context over long-running conversations, allowing for more coherent and intelligent interactions.

### 3. Audio Configuration

*   **Input Audio:** Must be in **16-bit PCM, 16kHz, mono** format.
*   **Output Audio:** Is received at a **24kHz** sample rate.

## Code Snippet: Basic Microphone Streaming (Server-Side)

This example demonstrates the core logic for streaming audio from a microphone to the Live API and playing back the response. Note that a full implementation requires a client application and careful handling of audio I/O.

```python
import asyncio
from google import genai
import pyaudio # Requires installation and system dependencies

client = genai.Client()

# --- Audio Configuration ---
FORMAT = pyaudio.paInt16
CHANNELS = 1
SEND_SAMPLE_RATE = 16000
RECEIVE_SAMPLE_RATE = 24000
CHUNK_SIZE = 1024

# --- Live API Configuration ---
MODEL = "gemini-2.5-flash-native-audio-preview-12-2025"
CONFIG = {
    "response_modalities": ["AUDIO"],
    "system_instruction": "You are a helpful and friendly AI assistant.",
}

async def run_voice_agent():
    """Main function to connect to Live API and handle audio streams."""
    try:
        async with client.aio.live.connect(model=MODEL, config=CONFIG) as live_session:
            print("Voice agent connected. Start speaking!")
            
            # In a real application, you would create tasks for:
            # 1. Listening to the microphone and sending audio to the session
            # 2. Receiving audio from the session
            # 3. Playing the received audio to the user
            
            # This is a simplified placeholder for the full audio loop
            await asyncio.sleep(30) # Keep the connection open for 30 seconds

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        print("\nConnection closed.")

if __name__ == "__main__":
    # Note: Use headphones to prevent echo and self-interruption
    asyncio.run(run_voice_agent())
```

## Use Cases

*   **Customer Service Voicebots:** Provide instant, 24/7 support to customers over the phone or in-app.
*   **In-Car Assistants:** Enable hands-free control and information access for drivers.
*   **Real-Time Translation:** Build applications that can listen to one language and speak in another in real time.
*   **Interactive Tutors:** Create educational applications where students can have spoken conversations with an AI tutor.

## Best Practices

*   **Use Headphones:** During development and testing, use headphones to prevent the model from hearing its own output, which can cause it to interrupt itself.
*   **Handle Latency:** While the Live API is low-latency, network conditions can vary. Design your UI to handle small delays gracefully.
*   **Secure Your API Keys:** In production client-side applications, always use ephemeral tokens for authentication.
