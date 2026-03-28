# Gemini Live API Reference

## Table of Contents
- [Models](#models)
- [Pricing](#pricing)
- [Session Limits](#session-limits)
- [Configuration](#configuration)
- [WebSocket Protocol](#websocket-protocol)
- [Voice Activity Detection](#voice-activity-detection)
- [Audio Format](#audio-format)
- [SDKs](#sdks)
- [Limitations](#limitations)

## Models

| Model | ID | Notes |
|---|---|---|
| Gemini 3.1 Flash Live | `gemini-3.1-flash-live-preview` | Latest. Optimized for real-time dialogue. Synchronous function calling only. |
| Gemini 2.5 Flash Live | `gemini-2.5-flash-native-audio-preview-12-2025` | Async function calling (`NON_BLOCKING`), proactive audio, affective dialog. |

### Key Differences

| Feature | 3.1 Flash Live | 2.5 Flash Live |
|---|---|---|
| Thinking config | `thinkingLevel` (minimal/low/medium/high) | `thinkingBudget` (token count) |
| Function calling | Synchronous only | Async (`NON_BLOCKING`) with `INTERRUPT`, `WHEN_IDLE`, `SILENT` |
| Proactive audio | No | Yes (model can decide not to respond) |
| Affective dialog | No | Yes (adapts tone to user emotion) |
| `send_client_content` | Initial history seeding only | Throughout session |
| Turn coverage default | `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO` | `TURN_INCLUDES_ONLY_ACTIVITY` |

## Pricing

### Gemini 3.1 Flash Live (per 1M tokens)

| Type | Price |
|---|---|
| Audio input | $3.00 ($0.005/min) |
| Audio output | $12.00 ($0.018/min) |
| Text input | $0.75 |
| Image/Video input | $1.00 ($0.002/min) |

### Free Tier
5,000 prompts/month with 3.1 Flash Live.

## Session Limits

- Audio-only: **15 minutes** max
- Audio + video: **2 minutes** max
- Context window: **128k tokens** (native audio), **32k tokens** (other)
- Input token limit: 131,072
- Output token limit: 65,536
- Video input: max **1 FPS**

## Configuration

```python
config = {
    "response_modalities": ["AUDIO"],           # or ["TEXT"]
    "speech_config": {
        "voice_config": {
            "prebuilt_voice_config": {"voice_name": "Kore"}
        }
    },
    "system_instruction": "...",
    "tools": [...],
    "thinking_config": {
        "thinking_level": "low",                # minimal|low|medium|high
        "include_thoughts": True
    },
    "output_audio_transcription": {},
    "input_audio_transcription": {},
    "media_resolution": "MEDIA_RESOLUTION_LOW",
    "enable_affective_dialog": True,            # 2.5 only
    "proactivity": {"proactive_audio": True},   # 2.5 only
    "realtime_input_config": {
        "automatic_activity_detection": {
            "disabled": False,
            "start_of_speech_sensitivity": "START_SENSITIVITY_LOW",
            "end_of_speech_sensitivity": "END_SENSITIVITY_LOW",
            "prefix_padding_ms": 20,
            "silence_duration_ms": 100
        },
        "activity_handling": "START_OF_ACTIVITY_INTERRUPTS",
        "turn_coverage": "TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO"
    },
    "session_resumption": {...},
    "context_window_compression": {...}
}
```

### Available Voices
Puck, Charon, Kore, Fenrir, Aoede

## WebSocket Protocol

### Connection URL
```
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent
```

### Client-to-Server Messages

| Message | Purpose |
|---|---|
| `BidiGenerateContentSetup` | Session config (first message only) |
| `BidiGenerateContentClientContent` | Conversation updates / history seeding |
| `BidiGenerateContentRealtimeInput` | Real-time audio/video/text streams |
| `BidiGenerateContentToolResponse` | Function call responses |

### Server-to-Client Messages

| Message | Purpose |
|---|---|
| `setupComplete` | Config acknowledged |
| `serverContent` | Model output (with `generationComplete` and `turnComplete` flags) |
| `toolCall` | Function execution requests |
| `toolCallCancellation` | Cancel tool calls |
| `goAway` | Disconnection warning |
| `sessionResumptionUpdate` | Session state for resumption |

## Voice Activity Detection

### Automatic VAD (default)
- `start_of_speech_sensitivity`: LOW or HIGH
- `end_of_speech_sensitivity`: LOW or HIGH
- `prefix_padding_ms`: padding before speech (e.g., 20ms)
- `silence_duration_ms`: silence threshold (e.g., 100ms)
- Send `audioStreamEnd` when pausing audio for >1 second

### Manual VAD
Set `automatic_activity_detection.disabled: true`, then send `activityStart`/`activityEnd` events manually.

## Audio Format

- **Input**: Raw 16-bit PCM, 16kHz, little-endian (`audio/pcm;rate=16000`)
- **Output**: Raw 16-bit PCM, 24kHz, little-endian

## SDKs

| SDK | Package |
|---|---|
| Python | `google-genai` |
| JavaScript | `@google/genai` |
| Raw WebSocket | Direct WSS connection (any language) |

### Partner Integrations
LiveKit Agents, Pipecat (Daily), Fishjam (Software Mansion), Vision Agents (Stream), Voximplant, Firebase AI SDK, Agent Development Kit (ADK) Streaming

## Limitations

1. Native audio models respond ONLY in audio (use transcription config for text)
2. 3.1 Flash does NOT support: proactive audio, affective dialog, async function calling
3. Not supported: batch API, caching, code execution, file search, image generation, structured outputs, URL context
4. Ephemeral tokens: 1 min for new sessions, 30 min for active connections
5. Preview status (not GA)
6. 97+ languages supported
