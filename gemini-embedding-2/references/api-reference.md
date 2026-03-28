# Gemini Embedding 2 — API Reference

## Authentication

### Python
```python
from google import genai
client = genai.Client(api_key="YOUR_GEMINI_API_KEY")
```

### TypeScript
```typescript
import { GoogleGenAI } from "@google/genai";
const ai = new GoogleGenAI({ apiKey: "YOUR_GEMINI_API_KEY" });
```

### REST API
```
POST https://generativelanguage.googleapis.com/v1beta/models/{model}:embedContent
Headers:
  Content-Type: application/json
  x-goog-api-key: YOUR_GEMINI_API_KEY
```

## Text Embedding

### Python
```python
from google.genai import types

# Single text
result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents="Your text here",
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",
        output_dimensionality=768,
    ),
)
values = result.embeddings[0].values  # list[float]

# Batch text (multiple strings)
result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=["Text one", "Text two", "Text three"],
    config=types.EmbedContentConfig(
        task_type="SEMANTIC_SIMILARITY",
        output_dimensionality=768,
    ),
)
# result.embeddings[0].values, result.embeddings[1].values, ...
```

### TypeScript
```typescript
// Single text
const response = await ai.models.embedContent({
  model: "gemini-embedding-2-preview",
  contents: "Your text here",
  taskType: "RETRIEVAL_DOCUMENT",
  outputDimensionality: 768,
});
const values = response.embeddings[0].values;

// Batch text
const batchResponse = await ai.models.embedContent({
  model: "gemini-embedding-2-preview",
  contents: ["Text one", "Text two", "Text three"],
  taskType: "SEMANTIC_SIMILARITY",
  outputDimensionality: 768,
});
```

### REST
```json
{
  "model": "models/gemini-embedding-2-preview",
  "content": {
    "parts": [{"text": "Your text here"}]
  },
  "taskType": "RETRIEVAL_DOCUMENT",
  "output_dimensionality": 768
}
```

## Image Embedding

### Python
```python
from google.genai import types

# From file
with open("product.png", "rb") as f:
    image_bytes = f.read()

result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=[
        types.Part.from_bytes(data=image_bytes, mime_type="image/png")
    ],
)

# From PIL
import PIL.Image
image = PIL.Image.open("product.jpg")
result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=image,
)
```

### TypeScript
```typescript
import fs from "fs";

const imgBase64 = fs.readFileSync("product.png", { encoding: "base64" });

const response = await ai.models.embedContent({
  model: "gemini-embedding-2-preview",
  contents: [{
    inlineData: {
      mimeType: "image/png",
      data: imgBase64,
    },
  }],
});
```

## Video Embedding

### Python
```python
# Upload first, then embed
video_file = client.files.upload(path="demo.mp4")

# Wait for processing
import time
while video_file.state == "PROCESSING":
    time.sleep(2)
    video_file = client.files.get(name=video_file.name)

result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=video_file,
)
```

Max 128 seconds. For longer videos, chunk into overlapping segments.

## Audio Embedding

### Python
```python
audio_file = client.files.upload(path="podcast.mp3")

# Wait for processing
import time
while audio_file.state == "PROCESSING":
    time.sleep(2)
    audio_file = client.files.get(name=audio_file.name)

result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=audio_file,
)
```

Max 80 seconds. Supported: MP3, WAV.

## PDF Embedding

### Python
```python
pdf_file = client.files.upload(path="document.pdf")

result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=pdf_file,
)
```

Max 6 pages per request.

## Interleaved Multimodal

Combine modalities in a single request for one aggregated embedding:

### Python
```python
result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=[
        "A red sports car on a mountain road",
        types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
    ],
)
# Returns ONE embedding capturing both text and image semantics
```

## Response Format

```json
{
  "embeddings": [
    {
      "values": [0.123, -0.456, 0.789, ...]
    }
  ]
}
```

## Parameters Reference

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | `gemini-embedding-2-preview` or `gemini-embedding-001` |
| `contents` | string / array | Yes | Text, Part objects, or uploaded files |
| `task_type` (Python: `config.task_type`) | string | No | One of 8 task types |
| `output_dimensionality` | number | No | 128–3,072 (default: 3,072) |

## Error Handling

### Python
```python
from google.api_core import exceptions

try:
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents="text",
    )
except exceptions.InvalidArgument:
    # Bad input: check content length, format, or modality limits
    pass
except exceptions.ResourceExhausted:
    # Rate limit (60 req/min free tier) — implement exponential backoff
    pass
except exceptions.DeadlineExceeded:
    # Timeout — retry with backoff
    pass
```

### TypeScript
```typescript
try {
  const response = await ai.models.embedContent({
    model: "gemini-embedding-2-preview",
    contents: "text",
  });
} catch (error) {
  if (error.status === 400) {
    // Invalid input
  } else if (error.status === 429) {
    // Rate limited — backoff and retry
  } else if (error.status === 504) {
    // Timeout — retry
  }
}
```

## Rate Limits

| Tier | Limit |
|------|-------|
| Free | 60 requests/minute |
| Batch API | 50% cost reduction, higher throughput |

## SDK Installation

```bash
# Python
pip install google-genai

# TypeScript/JavaScript
npm install @google/genai
```
