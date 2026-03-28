---
name: gemini-live-apps
description: Build profitable real-time multimodal apps with Google's Gemini Live API. Covers voice agents, video+voice apps, screen-sharing tools, and function calling over WebSocket. Includes 16 profitable app ideas with monetization, 3 architecture patterns (backend proxy, ephemeral token, direct SDK), Python/JS code, and model selection guidance. Use when building Gemini Live API apps, real-time voice/video agents, multimodal WebSocket apps, AI receptionist/call center, visual tech support, screen-sharing tutor, voice SaaS products, or choosing architecture for Gemini real-time streaming. Triggers on "Gemini Live", "Live API", "real-time voice agent", "multimodal streaming", "voice SaaS", "AI receptionist", "AI call center", "screen sharing AI", "visual tech support", "voice agent monetization", "Gemini WebSocket", "ephemeral token", "BidiGenerateContent".
---

# Gemini Live Apps

Build profitable real-time multimodal applications with Google's Gemini Live API -- the only API that natively combines voice + vision + screen sharing + tool use in a single WebSocket session.

## Quick Start

### Prerequisites
```bash
pip install google-genai fastapi uvicorn websockets python-dotenv
# or
npm install @google/genai
```

Set `GEMINI_API_KEY` in `.env`. Get one free at https://aistudio.google.com/apikey

### Scaffold a new project

```bash
python3 /path/to/skill/scripts/scaffold.py <app-name> --pattern proxy --features audio,video,tools
```

Patterns: `proxy` (backend handles API), `ephemeral` (browser connects directly), `cli` (terminal app).

## Workflow

### 1. Choose Your App Category

Decide what to build based on Gemini's unique capabilities. See [references/profitable-apps.md](references/profitable-apps.md) for 16 detailed app ideas with pricing and revenue projections across 4 tiers:

| Tier | Category | Gemini Advantage | Examples |
|---|---|---|---|
| **1** | Vision + Voice | Only API with native video+audio | Visual tech support, quality inspection, screen-sharing tutor |
| **2** | Voice-First Agents | Cheapest pricing, 97 languages | AI receptionist, SDR, multilingual support |
| **3** | Education/Consumer | Screen sharing + voice | Language tutor, study buddy, elderly companion |
| **4** | Niche Verticals | Less competition | Trades scheduling, hotel concierge, auto service |

**Key insight**: Tier 1 apps have the strongest moat because no competitor (OpenAI Realtime, ElevenLabs, Retell) can do real-time video + voice + tool use.

### 2. Choose Architecture Pattern

See [references/architecture-patterns.md](references/architecture-patterns.md) for full code examples.

| Pattern | When to Use | Latency | Security |
|---|---|---|---|
| **Backend Proxy** | B2B apps, server-side logic needed | Higher | Best |
| **Ephemeral Token** | Consumer apps, low-latency critical | Lowest | Good |
| **Direct SDK (CLI)** | Prototyping, internal tools | N/A | Key on device |

### 3. Choose Model

| Model | Use When |
|---|---|
| `gemini-3.1-flash-live-preview` | Default choice. Best for most apps. Synchronous tool use. |
| `gemini-2.5-flash-native-audio-preview-12-2025` | Need async function calling, proactive audio (AI decides when to speak), or affective dialog (tone matching). |

### 4. Configure Core Features

```python
from google import genai

client = genai.Client(api_key="YOUR_KEY")

config = {
    "response_modalities": ["AUDIO"],
    "speech_config": {
        "voice_config": {
            "prebuilt_voice_config": {"voice_name": "Kore"}  # Puck|Charon|Kore|Fenrir|Aoede
        }
    },
    "system_instruction": "You are a helpful assistant for [your vertical].",
    "tools": [{"function_declarations": [...]}],
    "output_audio_transcription": {},   # Get text of AI speech
    "input_audio_transcription": {},    # Get text of user speech
}

async with client.aio.live.connect(
    model="gemini-3.1-flash-live-preview", config=config
) as session:
    # Send audio: session.send_realtime_input(audio=Blob(...))
    # Send video: session.send_realtime_input(video=Blob(...))
    # Receive: async for response in session.receive()
```

### 5. Add Function Calling (Tool Use)

Define tools the AI can invoke mid-conversation:

```python
tools = [{
    "function_declarations": [{
        "name": "book_appointment",
        "description": "Book an appointment for the caller",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {"type": "string"},
                "time": {"type": "string"},
                "service": {"type": "string"}
            },
            "required": ["date", "time", "service"]
        }
    }]
}]

# Handle in receive loop
async for response in session.receive():
    if response.tool_call:
        for fc in response.tool_call.function_calls:
            result = your_function(fc.name, fc.args)
            await session.send_tool_response(
                function_responses=[{"id": fc.id, "name": fc.name, "response": {"result": result}}]
            )
```

### 6. Handle Session Limits

- Audio-only: **15 min** max. Use `session_resumption` config to reconnect seamlessly.
- Audio + video: **2 min** max. Implement reconnection with state preservation.
- Listen for `goAway` server events to gracefully handle disconnections.

## Key Constraints

- Audio format: Input 16-bit PCM 16kHz, Output 16-bit PCM 24kHz
- Video: max 1 FPS, JPEG or PNG
- Native audio models respond ONLY in audio (enable transcription for text)
- Context window: 128k tokens (native audio), 32k tokens (other)
- API is in **preview** status (not GA)
- Free tier: 5,000 prompts/month

## Combining with Other Models

Gemini Live as the real-time voice frontend, other models for async processing:

- **+ Gemini Embeddings**: RAG-powered voice assistants with knowledge base search via tool calls
- **+ Gemini Flash (non-live)**: Offload document analysis, image generation, or complex reasoning to async calls
- **+ Google Search grounding**: Enable real-time web search during conversation (add `google_search` tool)
- **Multi-agent**: Live API as orchestrator, spawning specialized agents via function calls

See [references/architecture-patterns.md](references/architecture-patterns.md) for implementation patterns.

## References

- [API Reference](references/api-reference.md) -- models, pricing, config, WebSocket protocol, SDKs, limits
- [Profitable App Ideas](references/profitable-apps.md) -- 16 app ideas with pricing, monetization, competitive analysis
- [Architecture Patterns](references/architecture-patterns.md) -- 3 patterns with full Python/JS code, combining with other models
- [Google Docs](https://ai.google.dev/gemini-api/docs/live-api) -- official documentation
- [Example Repo](https://github.com/google-gemini/gemini-live-api-examples) -- official examples
