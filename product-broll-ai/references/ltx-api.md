# LTX 2 fal.ai API Reference

## Endpoints

| Mode | Pro | Fast | Open Source (2.3) |
|------|-----|------|-------------------|
| Text to Video | `fal-ai/ltx-2/text-to-video` | `fal-ai/ltx-2/text-to-video/fast` | `fal-ai/ltx-2.3/text-to-video` |
| Image to Video | `fal-ai/ltx-2/image-to-video` | -- | `fal-ai/ltx-2.3/image-to-video` |
| Extend Video | -- | -- | `fal-ai/ltx-2.3/extend-video` |

## Input Parameters (Text to Video)

| Parameter | Type | Default | Options / Range |
|-----------|------|---------|-----------------|
| `prompt` | string | *required* | Text description (single flowing paragraph) |
| `negative_prompt` | string | see below | What to avoid |
| `duration` | string | `"6"` | `"6"`, `"8"`, `"10"` seconds |
| `resolution` | string | `"1080p"` | `"1080p"`, `"1440p"`, `"2160p"` |
| `aspect_ratio` | string | `"auto"` | Auto-detected or explicit |
| `fps` | number | `25` | `25` or `50` |
| `generate_audio` | boolean | `false` | Ambient audio sync |
| `num_inference_steps` | number | `30` | 20-50 (more = higher quality, slower) |
| `guidance_scale` | number | `3` | 3-7 (higher = more prompt-faithful) |
| `seed` | number | random | For reproducibility |

### Default Negative Prompt
```
low quality, worst quality, deformed, distorted, disfigured, motion smear,
motion artifacts, fused fingers, bad anatomy, weird hand, ugly
```

### Product-Specific Negative Prompt
```
low quality, worst quality, deformed, distorted, disfigured, motion smear,
motion artifacts, ugly, text, watermark, logo, blurry, morphing objects,
flickering, shaky camera, dents, scratches, fingerprints, dust,
reflections of camera
```

## Response

```json
{ "video": { "url": "https://..." } }
```

## TypeScript Integration

```typescript
import { fal } from "@fal-ai/client";

const result = await fal.subscribe("fal-ai/ltx-2/text-to-video", {
  input: {
    prompt: "Close-up product shot of a stainless steel water bottle on a minimalist white surface with soft diffused lighting from the left. Slow 360-degree rotating camera movement. Clean modern aesthetic, high-end commercial photography style.",
    negative_prompt: "low quality, worst quality, deformed, distorted, text, watermark, blurry, morphing, flickering, scratches, dust",
    duration: "8",
    resolution: "1080p",
    num_inference_steps: 40,
    guidance_scale: 5,
  },
  logs: true,
  onQueueUpdate: (update) => {
    if (update.status === "IN_PROGRESS") {
      update.logs.map((log) => log.message).forEach(console.log);
    }
  },
});

const videoUrl = result.data.video.url;
```

## Image to Video

The prompt describes **what changes** — motion, camera, temporal evolution.
The image already provides the visual information.

```typescript
const result = await fal.subscribe("fal-ai/ltx-2/image-to-video", {
  input: {
    image_url: "https://...",
    prompt: "The camera slowly orbits 180 degrees around the product. Studio lights create evolving highlights and reflections across the surface. Subtle depth-of-field effect keeps the product sharp while the background blurs.",
    negative_prompt: "...",
    duration: "8",
    resolution: "1080p",
    num_inference_steps: 40,
    guidance_scale: 5,
  },
});
```

## Tuning Guide

| Goal | `num_inference_steps` | `guidance_scale` |
|------|----------------------|------------------|
| Quick preview | 20-25 | 3 |
| Balanced | 30-35 | 4-5 |
| Maximum quality | 40-50 | 5-7 |
| Creative/loose | 25-30 | 2-3 |
| Strict prompt following | 35-40 | 6-7 |

## Prompting Tips (LTX-Specific)

1. **Single flowing paragraph** — no line breaks, lists, or bullet points
2. **Present tense** — "rotates", "reveals", "glides"
3. **Describe motion explicitly** — LTX needs clear motion instructions
4. **4-8 descriptive sentences** for optimal results
5. **Camera presets work well** — "dolly in", "zoom in", "crane up", "orbit"
6. **85% success rate with presets** vs 72% when manually prompted

## Key Differences from Veo

- Supports `negative_prompt` — critical for product quality
- `seed` for reproducible results
- `num_inference_steps` + `guidance_scale` for fine control
- Longer clips (up to 10s vs 8s for Veo)
- Higher resolution options (up to 2160p/4K)
- No built-in dialogue generation (ambient audio only)
- Duration up to 20s with fast model (25 FPS, 1080p)
