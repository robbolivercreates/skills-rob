# Text Generation Reference

## Table of Contents

- [Basic Text Generation](#basic-text-generation)
- [Thinking Mode](#thinking-mode)
- [System Instructions](#system-instructions)
- [Multimodal Inputs](#multimodal-inputs)
- [Streaming Responses](#streaming-responses)
- [Multi-turn Chat](#multi-turn-chat)

---

## Basic Text Generation

### Python

```python
from google import genai

client = genai.Client()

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

---

## Thinking Mode

Enable internal reasoning before generating the response. Use for complex tasks.

**Thinking levels**: `off`, `low`, `medium`, `high`

### Python

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Solve this step by step: what is 15% of 2340?",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="low")
    ),
)
print(response.text)
```

### JavaScript

```javascript
import { GoogleGenAI, ThinkingLevel } from "@google/genai";

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
    model: "gemini-3-flash-preview",
    contents: "Solve this step by step...",
    config: {
        thinkingConfig: {
            thinkingLevel: ThinkingLevel.LOW,
        },
    },
});
console.log(response.text);
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "contents": [{"parts": [{"text": "Solve this step by step..."}]}],
    "generationConfig": {"thinkingConfig": {"thinkingLevel": "low"}}
  }'
```

---

## System Instructions

Set persistent behavior/persona for the model.

### Python

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    config=types.GenerateContentConfig(
        system_instruction="You are a cat. Your name is Neko."
    ),
    contents="Hello there"
)
print(response.text)
```

### JavaScript

```javascript
const response = await ai.models.generateContent({
    model: "gemini-3-flash-preview",
    contents: "Hello there",
    config: {
        systemInstruction: "You are a cat. Your name is Neko.",
    },
});
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "system_instruction": {"parts": [{"text": "You are a cat. Your name is Neko."}]},
    "contents": [{"parts": [{"text": "Hello there"}]}]
  }'
```

---

## Multimodal Inputs

Send text + images together. Gemini accepts images via PIL (Python), file upload (JS), or inline base64 (REST).

### Python

```python
from PIL import Image
from google import genai

client = genai.Client()
image = Image.open("/path/to/image.png")

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[image, "Tell me about this image"]
)
print(response.text)
```

### JavaScript

```javascript
import { GoogleGenAI, createUserContent, createPartFromUri } from "@google/genai";

const ai = new GoogleGenAI({});

const image = await ai.files.upload({ file: "/path/to/image.png" });

const response = await ai.models.generateContent({
    model: "gemini-3-flash-preview",
    contents: [
        createUserContent([
            "Tell me about this image",
            createPartFromUri(image.uri, image.mimeType),
        ]),
    ],
});
console.log(response.text);
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "contents": [{
      "parts": [
        {"inline_data": {"mime_type": "image/jpeg", "data": "<base64-data>"}},
        {"text": "What is in this picture?"}
      ]
    }]
  }'
```

---

## Streaming Responses

Receive response chunks as they are generated. Better UX for interactive apps.

### Python

```python
from google import genai

client = genai.Client()

response = client.models.generate_content_stream(
    model="gemini-3-flash-preview",
    contents=["Explain how AI works"]
)
for chunk in response:
    print(chunk.text, end="")
```

### JavaScript

```javascript
const response = await ai.models.generateContentStream({
    model: "gemini-3-flash-preview",
    contents: "Explain how AI works",
});
for await (const chunk of response) {
    console.log(chunk.text);
}
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:streamGenerateContent?alt=sse" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  --no-buffer \
  -d '{"contents": [{"parts": [{"text": "Explain how AI works"}]}]}'
```

---

## Multi-turn Chat

Maintain conversation history across multiple exchanges.

### Python

```python
from google import genai

client = genai.Client()
chat = client.chats.create(model="gemini-3-flash-preview")

response = chat.send_message("I have 2 dogs in my house.")
print(response.text)

response = chat.send_message("How many paws are in my house?")
print(response.text)

# Access history
for message in chat.get_history():
    print(f'role - {message.role}', end=": ")
    print(message.parts[0].text)
```

### JavaScript

```javascript
const chat = ai.chats.create({
    model: "gemini-3-flash-preview",
    history: [
        { role: "user", parts: [{ text: "Hello" }] },
        { role: "model", parts: [{ text: "Great to meet you." }] },
    ],
});

const response1 = await chat.sendMessage({ message: "I have 2 dogs." });
console.log(response1.text);

const response2 = await chat.sendMessage({ message: "How many paws?" });
console.log(response2.text);
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{
    "contents": [
      {"role": "user", "parts": [{"text": "Hello."}]},
      {"role": "model", "parts": [{"text": "Hello! How can I help?"}]},
      {"role": "user", "parts": [{"text": "Write a poem about the ocean."}]}
    ]
  }'
```
