---
name: product-broll-ai
description: >
  Generate professional product B-roll videos using Veo 3.1 and LTX 2 via fal.ai.
  Provides prompt engineering templates, camera/lighting vocabulary, negative prompts,
  and API integration patterns for studio float, in-action, cinematic, hero shot,
  macro, and lifestyle product video styles. Use when generating product B-roll clips,
  writing video prompts for products, integrating fal.ai video generation, optimizing
  prompt quality for Veo or LTX, choosing camera movements for product showcases, or
  debugging video generation output. Triggers on "product B-roll", "product video",
  "Veo 3.1", "LTX", "video prompt", "fal-ai video", "product showcase video",
  "studio float", "hero shot", "product clip", "B-roll generation", "cinematic product".
---

# Product B-Roll AI

Generate professional product B-roll videos using Veo 3.1 and LTX 2 via fal.ai.

## Prompt Formula

Every product B-roll prompt follows this structure:

```
[Camera/Shot Type] + [Subject/Product] + [Action/Motion] + [Setting/Background] + [Lighting] + [Style/Mood] + [Audio (Veo only)]
```

**Lead with camera** — both models prioritize the first instruction.

Example:
```
Slow orbiting medium shot of a premium wireless speaker on a dark walnut desk.
Soft warm studio lighting with subtle rim highlights on brushed aluminum edges.
Shallow depth of field. Subtle ambient electronic tone in the background.
```

## Prompt Rules

| Rule | Why |
|------|-----|
| Lead with camera movement/shot type | Models weight early instructions most |
| One product per shot | Avoids confusion and morphing |
| Use present tense verbs | "rotates", "reveals", "slides into frame" |
| 100-150 words (3-6 sentences) | Sweet spot for quality vs control |
| Concrete nouns and verbs | "opens the lid" not "interacts with the product" |
| Never ask AI to render text | Overlay text in post-production |
| Specify surface/background material | "matte black surface", "marble countertop", "white cyclorama" |

## Camera Vocabulary

| Movement | Use For |
|----------|---------|
| `Slow dolly forward` | Approaching reveal, building anticipation |
| `Smooth orbit` / `360-degree rotation` | Showcasing all angles |
| `Crane shot descending` | Grand reveal from above |
| `Macro close-up` | Texture, material detail |
| `Tabletop overhead tracking` | Flat-lay, lifestyle arrangement |
| `Gentle pan left/right` | Scanning features |
| `Pull back / dolly out` | Context reveal after detail |
| `Static with shallow DOF` | Hero shot, premium feel |
| `Handheld tracking` | In-action, lifestyle |

## Lighting Vocabulary

| Style | Prompt Language |
|-------|----------------|
| Studio clean | `soft diffused studio lighting, clean white environment` |
| Dramatic rim | `rim lighting from behind, dark background, product edges glowing` |
| Three-point | `key light 45° camera-left, subtle fill, warm rim light from behind` |
| Golden hour | `warm golden hour sunlight streaming from the side` |
| Volumetric | `volumetric light through haze, dramatic atmospheric lighting` |
| Neon accent | `neon accent lighting, blue/magenta rim glow, dark studio` |

## B-Roll Styles

Six production styles with prompt templates for each: [prompt-templates.md](references/prompt-templates.md)

| Style | When to Use |
|-------|-------------|
| **Studio Float** | Product rotating/floating on clean background |
| **Hero Shot** | Dramatic reveal, pedestal, premium feel |
| **In Action** | Product being used in real-world context |
| **Macro** | Extreme close-up of textures, materials, details |
| **Cinematic** | Dramatic lighting, slow motion, emotional |
| **Lifestyle** | Natural setting, everyday use, relatable |

## Negative Prompts (LTX only)

LTX supports `negative_prompt`. Always include:
```
low quality, worst quality, deformed, distorted, disfigured, motion smear,
motion artifacts, fused fingers, bad anatomy, ugly, text, watermark, logo,
blurry, morphing objects, flickering, shaky camera
```

For product-specific: add `dents, scratches, fingerprints, dust, reflections of camera`

## API Integration

Both models use `@fal-ai/client`. Full API reference with all parameters:
- Veo 3.1: [veo-api.md](references/veo-api.md)
- LTX 2: [ltx-api.md](references/ltx-api.md)

### Quick Example (Veo 3.1)

```typescript
import { fal } from "@fal-ai/client";

const result = await fal.subscribe("fal-ai/veo3.1", {
  input: {
    prompt: "Slow orbiting macro shot of wireless earbuds on matte black surface...",
    resolution: "1080p",
    aspect_ratio: "16:9",
    duration: "8s",
    generate_audio: true,
  },
});
// result.data.video.url
```

### Quick Example (LTX 2)

```typescript
const result = await fal.subscribe("fal-ai/ltx-2/text-to-video", {
  input: {
    prompt: "Close-up product shot of a stainless steel water bottle...",
    negative_prompt: "low quality, worst quality, deformed, distorted...",
    duration: "6",
    resolution: "1080p",
    num_inference_steps: 40,
    guidance_scale: 5,
  },
});
// result.data.video.url
```

## Cost Optimization

- **Test at 720p, 4-5 seconds** — iterate cheaply before scaling
- Veo fast tier (`fal-ai/veo3.1/fast`): $0.10/sec without audio (vs $0.20 standard)
- LTX: lower `num_inference_steps` (20-30) for speed, higher (40+) for quality
- Higher `guidance_scale` (5-7) for prompt accuracy, lower (3-5) for creative freedom
