---
name: gemini-api
description: Comprehensive guide for integrating with the Google Gemini API. Covers all model families (Gemini 3.x, 2.5, 2.0), endpoints, and capabilities. Use when building applications with Gemini for (1) text generation and chat, (2) native image generation/editing with Nano Banana models, (3) function calling and tool use, (4) real-time audio/video with Live API, (5) text embeddings for search/RAG, (6) multimodal inputs (text, images, audio, video), (7) streaming responses, or any other Gemini API integration task.
---

# Gemini API Skill

Integrate with Google's Gemini API across all model families and capabilities.

## Quick Start

### Python

```python
from google import genai

client = genai.Client()  # Uses GEMINI_API_KEY env var

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="How does AI work?"
)
print(response.text)
```

### JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
    model: "gemini-3-flash-preview",
    contents: "How does AI work?",
});
console.log(response.text);
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{"contents": [{"parts": [{"text": "How does AI work?"}]}]}'
```

## SDK Setup

| Language | Package | Install |
|----------|---------|---------|
| Python | `google-genai` | `pip install google-genai` |
| JavaScript | `@google/genai` | `npm install @google/genai` |
| Go | `google.golang.org/genai` | `go get google.golang.org/genai` |
| Java | `com.google.genai` | Maven/Gradle dependency |

**Authentication**: Set `GEMINI_API_KEY` env var or pass via `x-goog-api-key` header. Get a key at [Google AI Studio](https://aistudio.google.com/app/apikey).

## Model Selection Guide

Choose the right model for the task:

| Use Case | Recommended Model | Model ID |
|----------|-------------------|----------|
| **General chat/text** | Gemini 3 Flash | `gemini-3-flash-preview` |
| **Complex reasoning/coding** | Gemini 3.1 Pro | `gemini-3.1-pro-preview` |
| **Fast, budget-friendly** | Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite-preview` |
| **Image generation (fast)** | Nano Banana 2 | `gemini-3.1-flash-image-preview` |
| **Image generation (pro)** | Nano Banana Pro | `gemini-3-pro-image-preview` |
| **Image generation (efficient)** | Nano Banana | `gemini-2.5-flash-image` |
| **Real-time voice/video** | Flash Live | `gemini-2.5-flash-native-audio-preview-12-2025` |
| **Text-to-speech** | Flash TTS | `gemini-2.5-flash-preview-tts` |
| **Video generation** | Veo 3.1 | `veo-3.1-generate-preview` |
| **Text embeddings** | Gemini Embeddings | `gemini-embedding-001` |
| **Music generation** | Lyria | `lyria-realtime-exp` |

> For complete model details, capabilities and version patterns, see [models.md](references/models.md).

## Capabilities Reference

Each capability has a dedicated reference file with code examples in Python, JavaScript, Go, Java, and REST:

- **Text generation, chat, streaming, thinking**: See [text-generation.md](references/text-generation.md)
- **Image generation and editing (Nano Banana)**: See [image-generation.md](references/image-generation.md)
- **Function calling and tool use**: See [function-calling.md](references/function-calling.md)
- **Real-time audio/video streaming**: See [live-api.md](references/live-api.md)
- **Text embeddings for search/RAG**: See [embeddings.md](references/embeddings.md)
- **Endpoints, auth, request/response structures**: See [api-reference.md](references/api-reference.md)
- **Preços por modelo, imagem, áudio e ferramentas**: See [pricing.md](references/pricing.md)

## Key Configuration Options

### Thinking Mode

Enable reasoning for complex tasks:

```python
from google.genai import types

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Solve this step by step...",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="low")  # off, low, medium, high
    ),
)
```

### System Instructions

```python
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful assistant specialized in Python."),
    contents="How do I use asyncio?"
)
```

### Multimodal Input

```python
from PIL import Image

image = Image.open("/path/to/image.png")
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[image, "Describe this image"]
)
```

### Streaming

```python
response = client.models.generate_content_stream(
    model="gemini-3-flash-preview",
    contents="Write a story..."
)
for chunk in response:
    print(chunk.text, end="")
```

### Image Generation

```python
response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents="A futuristic city at sunset"
)
for part in response.parts:
    if part.inline_data is not None:
        part.as_image().save("output.png")
```

## Base URL

```
https://generativelanguage.googleapis.com/v1beta/
```

All endpoints follow the pattern: `models/{MODEL_ID}:{METHOD}`

| Method | Description |
|--------|-------------|
| `generateContent` | Standard content generation |
| `streamGenerateContent` | Streaming content generation |
| `embedContent` | Text embeddings |
| `batchGenerateContent` | Batch processing |
