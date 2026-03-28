# API Reference

## Table of Contents

- [Base URL](#base-url)
- [Authentication](#authentication)
- [Endpoints](#endpoints)
- [Request Structure](#request-structure)
- [Response Structure](#response-structure)
- [Request Examples](#request-examples)

---

## Base URL

```
https://generativelanguage.googleapis.com/v1beta/
```

All endpoints: `models/{MODEL_ID}:{METHOD}`

---

## Authentication

Include API key in the `x-goog-api-key` header:

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{"contents": [{"parts": [{"text": "Hello"}]}]}'
```

**SDK authentication**: Set `GEMINI_API_KEY` environment variable — SDKs read it automatically.

Get a key: [Google AI Studio](https://aistudio.google.com/app/apikey)

---

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `generateContent` | POST | Standard content generation (full response) |
| `streamGenerateContent` | POST (SSE) | Streaming content generation (chunked) |
| `BidiGenerateContent` | WebSocket | Live API — bi-directional real-time streaming |
| `batchGenerateContent` | POST | Batch processing (up to 24h turnaround) |
| `embedContent` | POST | Generate text embeddings |
| `predict` | POST | Imagen image generation |
| `predictLongRunning` | POST | Veo video generation |
| `countTokens` | POST | Count tokens in content |

### Streaming Endpoint

Add `?alt=sse` for Server-Sent Events:

```
models/{MODEL}:streamGenerateContent?alt=sse
```

---

## Request Structure

### Core Objects

| Object | Description |
|--------|-------------|
| `Content` | A single turn in a conversation |
| `Part` | A piece of data within a Content turn (text, image, etc.) |
| `Blob` (`inline_data`) | Raw media bytes + MIME type |

### Request Body

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        { "text": "Your prompt here" }
      ]
    }
  ],
  "systemInstruction": {
    "parts": [{ "text": "System prompt" }]
  },
  "generationConfig": {
    "temperature": 0.7,
    "topP": 0.95,
    "topK": 40,
    "maxOutputTokens": 8192,
    "thinkingConfig": {
      "thinkingLevel": "low"
    }
  },
  "tools": [
    {
      "functionDeclarations": [...]
    }
  ]
}
```

### Multimodal Part (Image)

```json
{
  "inline_data": {
    "mime_type": "image/jpeg",
    "data": "<base64-encoded-image>"
  }
}
```

### Multi-turn Conversation

Alternate `role` between `"user"` and `"model"`:

```json
{
  "contents": [
    { "role": "user", "parts": [{ "text": "Hello" }] },
    { "role": "model", "parts": [{ "text": "Hi! How can I help?" }] },
    { "role": "user", "parts": [{ "text": "Tell me a joke" }] }
  ]
}
```

---

## Response Structure

### Standard Response

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          { "text": "The response text..." }
        ],
        "role": "model"
      },
      "finishReason": "STOP",
      "index": 0
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 10,
    "candidatesTokenCount": 50,
    "totalTokenCount": 60
  },
  "modelVersion": "gemini-3-flash-preview"
}
```

### Streaming Response

Each chunk contains the same structure with a shared `responseId`:

```json
{
  "candidates": [
    {
      "content": {
        "parts": [{ "text": "partial response..." }],
        "role": "model"
      },
      "index": 0
    }
  ],
  "responseId": "unique-response-id"
}
```

### Image Response (Nano Banana)

Parts may contain `inline_data` with base64-encoded images:

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          { "text": "Here is your image:" },
          {
            "inlineData": {
              "mimeType": "image/png",
              "data": "<base64-encoded-image>"
            }
          }
        ],
        "role": "model"
      }
    }
  ]
}
```

### Function Call Response

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "functionCall": {
              "name": "get_weather",
              "args": { "city": "Tokyo" }
            }
          }
        ],
        "role": "model"
      }
    }
  ]
}
```

### Finish Reasons

| Reason | Description |
|--------|-------------|
| `STOP` | Normal completion |
| `MAX_TOKENS` | Hit output token limit |
| `SAFETY` | Blocked by safety filters |
| `RECITATION` | Blocked for recitation |
| `OTHER` | Other reason |
