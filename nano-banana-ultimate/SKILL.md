---
name: nano-banana-ultimate
description: Ultimate guide for Nano Banana Pro (Gemini 3 Pro Image) and Nano Banana 2 (Gemini 3.1 Flash Image). Covers prompt engineering, API integration, multi-image composition (up to 14 refs), text rendering, inpainting, storyboarding, character consistency, infographics, Google Search grounding, dimensional translation, cost optimization, JSON structured editing (analyze-then-edit for surgical photo edits), and cinematic filmmaking workflows (historical reconstruction, element swapping, scene localization, progressive set building, full coverage from master shots). Use when generating or editing images with Nano Banana/Gemini models, writing image prompts, building Gemini image apps, product photography, character sheets, JSON photo editing, cinematic scenes, or historical reconstruction. Supersedes the basic "render" skill.
---

# Nano Banana Ultimate

## Model Selection

| Community Name | Official Model ID | Best For |
|---|---|---|
| **Nano Banana Pro** | `gemini-3-pro-image-preview` | Quality, reasoning, complex scenes, text rendering |
| **Nano Banana 2** | `gemini-3.1-flash-image-preview` | Speed, high-volume, pattern-matching |
| **Nano Banana** | `gemini-2.5-flash-image` | Legacy, basic tasks |

**Default to Pro** unless speed/cost is the priority.

## Golden Rules of Prompting

### 1. Act Like a Creative Director, Not a Tag Machine

```
BAD:  dog, park, sunset, 4k, realistic, cinematic
GOOD: A golden retriever bounding through a sun-dappled park at golden
      hour, shot from a low angle with shallow depth of field
```

### 2. Edit, Don't Re-roll
If an image is 80% correct, use conversational editing — don't regenerate from scratch. The model adjusts lighting, reflections, and physics automatically.

### 3. Be Specific About All 5 Elements

| Element | Example |
|---------|---------|
| **Subject** | "a stoic robot barista with glowing blue optics" |
| **Composition** | "extreme close-up, low angle" |
| **Action** | "brewing a cup of coffee" |
| **Location** | "a futuristic cafe on Mars" |
| **Style** | "3D animation, cinematic lighting" |

### 4. Prompt Template

```
[Style/medium] of [specific subject with details] in [setting],
[action or pose], [lighting description], [mood/atmosphere],
[camera angle/composition], [additional details].
[Purpose context if relevant.]
```

### 5. No Traditional Negative Prompts
Frame exclusions as **positive instructions**:
```
BAD:  "Don't include people on the road"
GOOD: "An empty road with no traffic and a clear sidewalk"
```

## Resolution & Aspect Ratios

### Always Choose 2K Over 1K (Same Cost, 4x Pixels)

| Size | Cost/image | Notes |
|------|-----------|-------|
| 1K | $0.134 | Default — avoid |
| **2K** | **$0.134** | **Always prefer** |
| 4K | $0.240 | Use for final delivery only |

### Supported Aspect Ratios (All Models)
`1:1` `2:3` `3:2` `3:4` `4:3` `4:5` `5:4` `9:16` `16:9` `21:9`

3.1 Flash also supports: `1:4` `4:1` `1:8` `8:1`

## API Quick Start

### Setup
```bash
pip install -U "google-genai>=1.52.0" Pillow
```

### Text-to-Image
```python
from google import genai
from google.genai import types

client = genai.Client(api_key="YOUR_API_KEY")

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents="A serene mountain landscape at golden hour, photorealistic,
              cinematic composition with leading lines toward the peak",
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],  # MUST include both
        image_config=types.ImageConfig(
            aspect_ratio="16:9",
            image_size="2K"
        )
    )
)

for part in response.parts:
    if image := part.as_image():
        image.save("output.png")
    elif part.text:
        print(part.text)
```

**CRITICAL:** `response_modalities` MUST be `["TEXT", "IMAGE"]` — using `["IMAGE"]` alone will fail.

### Multi-Turn Editing (Chat)
```python
chat = client.chats.create(
    model="gemini-3-pro-image-preview",
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(image_size="2K")
    )
)

# Generate
response = chat.send_message("A blue ceramic vase on a wooden table,
    soft natural lighting from the left, minimalist composition")

# Edit conversationally
response = chat.send_message("Change the background to a dark marble
    wall. Keep the vase and table exactly the same.")

# Edit again
response = chat.send_message("Add steam rising from the vase as if
    it contains hot tea. Maintain all other elements.")
```

### With Google Search Grounding
```python
config = types.GenerateContentConfig(
    response_modalities=["TEXT", "IMAGE"],
    image_config=types.ImageConfig(image_size="2K"),
    tools=[{"google_search": {}}]
)
```

### With Thinking (Reasoning)
```python
config = types.GenerateContentConfig(
    response_modalities=["TEXT", "IMAGE"],
    image_config=types.ImageConfig(image_size="2K"),
    thinking_config=types.ThinkingConfig(
        thinking_level="high",       # "minimal" or "high"
        include_thoughts=True
    )
)
```

### JSON GenerationConfig (REST API)
```json
{
  "contents": [{"role": "user", "parts": [{"text": "prompt here"}]}],
  "generationConfig": {
    "responseModalities": ["TEXT", "IMAGE"],
    "imageConfig": {
      "aspectRatio": "16:9",
      "imageSize": "2K"
    }
  },
  "tools": [{"google_search": {}}]
}
```

**REST endpoint:**
```
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image-preview:generateContent
Header: x-goog-api-key: YOUR_API_KEY
```

### Multi-Image Input
```python
from PIL import Image

img1 = Image.open("face.jpg")
img2 = Image.open("background.jpg")

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=[img1, img2,
        "Create a portrait of the person from image 1 in the "
        "environment from image 2. Match lighting and perspective. "
        "Maintain exact facial features from image 1."],
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(image_size="2K")
    )
)
```

## Style & Lighting Vocabulary

### Photographic Styles
`editorial` `portrait` `product photography` `street photography` `film noir` `documentary` `fashion editorial` `stock photo` `cinematic` `1990s product photography`

### Art Styles
`3D render` `watercolor painting` `anime-style` `oil painting` `pencil sketch` `digital illustration` `low-poly` `pixel art` `isometric` `comic book`

### Lighting
`golden hour` `cinematic lighting from the left` `soft natural lighting` `harsh directional spotlight` `neon glow` `backlit silhouette` `overcast diffused` `studio three-point lighting` `Rembrandt lighting`

### Materials/Textures
`matte` `brushed steel` `velvet` `crumpled paper` `glossy ceramic` `worn leather` `frosted glass` `concrete`

### Composition
`extreme close-up` `wide shot` `low angle` `Dutch angle` `over-the-shoulder` `bird's eye view` `rule of thirds` `centered symmetry` `leading lines`

## Cost Optimization

- **Always 2K over 1K** — same cost, 4x pixels
- Each reference image adds ~$0.001 — effectively free
- **Batch API** reduces costs by 50% (up to 24h processing)
- **Two-stage workflow:** Generate at 2K → approve → regenerate at 4K (saves 40-50%)
- **Sweet spot:** 8-10 carefully selected references, not all 14

## Advanced Features

For detailed guides on these topics, read the corresponding reference file:

- **Multi-image composition** (up to 14 refs, slot allocation, identity preservation, templates): see [references/multi-image-composition.md](references/multi-image-composition.md)
- **JSON structured editing** (analyze image to JSON, edit/remove/replace specific attributes with surgical precision): see [references/advanced-techniques.md](references/advanced-techniques.md#json-structured-editing)
- **Cinematic filmmaking workflows** (coordinate-based historical reconstruction, element swapping, global-to-local adaptation, progressive set building, full cinematic coverage from master shot): see [references/advanced-techniques.md](references/advanced-techniques.md#cinematic-filmmaking-workflows)
- **Text rendering, inpainting, grounding, storyboarding, infographics, sprites, dimensional translation**: see [references/advanced-techniques.md](references/advanced-techniques.md)

## Anti-Patterns to Avoid

1. **Tag soup** — disconnected keywords instead of natural language
2. **Vague subjects** — "a nice picture" vs. specific descriptions
3. **Missing lighting/mood** — always specify atmosphere
4. **No purpose context** — mention if it's for web, print, social
5. **`["IMAGE"]` only** — MUST include `["TEXT", "IMAGE"]` in responseModalities
6. **Re-rolling instead of editing** — use conversational edits for 80%+ correct images
7. **Contradictory styles** — don't mix "watercolor" with "photorealistic"
8. **Swapping reference photos** between calls — breaks consistency

## Notes

- All generated images include **SynthID watermark**
- Response `inline_data` includes encrypted `thought_signature` — preserve when sending conversation history
- Supported input formats: JPEG, PNG, WebP, HEIC (under 20MB)
- SDK support: Python, JavaScript/Node.js, Go, Java + LangChain, CrewAI, LlamaIndex, Vercel AI SDK
