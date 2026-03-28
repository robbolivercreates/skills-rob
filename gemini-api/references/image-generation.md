# Image Generation Reference (Nano Banana)

## Table of Contents

- [Model Selection](#model-selection)
- [Text-to-Image](#text-to-image)
- [Image Editing](#image-editing)
- [Gemini 3 Features](#gemini-3-features)
- [Aspect Ratios and Sizes](#aspect-ratios-and-sizes)
- [Prompting Strategies](#prompting-strategies)
- [Limitations](#limitations)

---

## Model Selection

| Model | ID | Best For | Max Resolution | Max Input Images |
|-------|-----|---------|----------------|------------------|
| **Nano Banana 2** | `gemini-3.1-flash-image-preview` | Go-to model, best performance/cost balance | 4K | 10 objects, 4 characters |
| **Nano Banana Pro** | `gemini-3-pro-image-preview` | Professional asset production, complex instructions | 4K | 5 high fidelity, 14 total |
| **Nano Banana** | `gemini-2.5-flash-image` | Speed and efficiency, high-volume low-latency | 1024px | 3 |

All generated images include a **SynthID watermark**.

---

## Text-to-Image

### Python

```python
from google import genai
from PIL import Image

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents="A futuristic city at sunset in cyberpunk style"
)

for part in response.parts:
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        image = part.as_image()
        image.save("generated_image.png")
```

### JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
    model: "gemini-3.1-flash-image-preview",
    contents: "A futuristic city at sunset in cyberpunk style",
});

for (const part of response.candidates[0].content.parts) {
    if (part.text) {
        console.log(part.text);
    } else if (part.inlineData) {
        const buffer = Buffer.from(part.inlineData.data, "base64");
        fs.writeFileSync("generated_image.png", buffer);
    }
}
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-image-preview:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -X POST \
  -d '{"contents": [{"parts": [{"text": "A futuristic city at sunset"}]}]}'
```

---

## Image Editing

Pass an image + text prompt to modify the image.

### Python

```python
from google import genai
from PIL import Image

client = genai.Client()
image = Image.open("/path/to/photo.png")

response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents=["Change the background to a beach at sunset", image]
)

for part in response.parts:
    if part.inline_data is not None:
        part.as_image().save("edited_image.png")
```

### JavaScript

```javascript
const imageData = fs.readFileSync("path/to/photo.png");
const base64Image = imageData.toString("base64");

const response = await ai.models.generateContent({
    model: "gemini-3.1-flash-image-preview",
    contents: [
        { text: "Change the background to a beach at sunset" },
        { inlineData: { mimeType: "image/png", data: base64Image } },
    ],
});
```

### Multi-turn Image Editing

```python
chat = client.chats.create(model="gemini-3.1-flash-image-preview")

response = chat.send_message(["Create a logo for a coffee shop"])
# Save first version...

response = chat.send_message(["Make the colors warmer and add steam"])
# Save refined version...
```

---

## Gemini 3 Features

### Up to 14 Reference Images

Mix multiple images for complex compositions:

```python
from PIL import Image

images = [Image.open(f"ref_{i}.png") for i in range(5)]
response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents=[*images, "Combine these styles into a single cohesive design"]
)
```

### Google Search Grounding

Generate images based on real-time data:

```python
from google.genai import types

response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents="Generate an image of today's weather forecast for Tokyo",
    config=types.GenerateContentConfig(
        tools=[types.Tool(google_search=types.GoogleSearch())]
    )
)
```

### 4K Resolution Output

```python
response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents="A detailed landscape painting",
    config=types.GenerateContentConfig(
        image_generation_config=types.ImageGenerationConfig(
            output_image_size="SIZE_4K"
        )
    )
)
```

### Thinking Process (Nano Banana Pro)

Nano Banana Pro uses a "Thinking" process — it generates interim thought images to refine composition before producing the final output. Thinking is default on.

---

## Aspect Ratios and Sizes

### Standard Aspect Ratios

`1:1`, `3:4`, `4:3`, `9:16`, `16:9`

### Nano Banana 2 Additional Ratios

`1:4`, `4:1`, `1:8`, `8:1`

### Setting Aspect Ratio

```python
response = client.models.generate_content(
    model="gemini-3.1-flash-image-preview",
    contents="A panoramic mountain view",
    config=types.GenerateContentConfig(
        image_generation_config=types.ImageGenerationConfig(
            aspect_ratio="16:9"
        )
    )
)
```

### Resolution Options

| Size | Nano Banana 2 | Nano Banana Pro | Nano Banana |
|------|:---:|:---:|:---:|
| 0.5K (512px) | ✅ | ❌ | ❌ |
| 1K | ✅ | ✅ | ✅ |
| 2K | ✅ | ✅ | ❌ |
| 4K | ✅ | ✅ | ❌ |

---

## Prompting Strategies

**Core principle**: Describe the scene narratively, don't just list keywords.

### Good Prompts

```
"A cozy coffee shop on a rainy evening, warm amber light spilling from 
the windows onto wet cobblestones. A small chalkboard sign reads 'Open' 
near the entrance. The scene has a nostalgic, film photography feel."
```

### Tips

1. **Be descriptive** — narrative paragraphs > keyword lists
2. **Specify style** — "oil painting", "photorealistic", "watercolor", "3D render"
3. **Include lighting** — "golden hour", "dramatic shadows", "soft diffused light"
4. **Text in images** — Generate the text first, then include it in the image prompt
5. **Editing** — Be specific about what to change vs preserve

---

## Limitations

- Best language support: EN, ar-EG, de-DE, es-MX, fr-FR, hi-IN, id-ID, it-IT, ja-JP, ko-KR, pt-BR, ru-RU, ua-UA, vi-VN, zh-CN
- No audio/video inputs for image generation
- Model may not exactly match requested number of output images
- For text in images: generate text first, then ask for image with that text
