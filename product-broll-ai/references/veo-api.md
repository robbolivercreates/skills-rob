# Veo 3.1 fal.ai API Reference

## Endpoints

| Mode | Standard | Fast (cheaper) |
|------|----------|----------------|
| Text to Video | `fal-ai/veo3.1` | `fal-ai/veo3.1/fast` |
| Image to Video | `fal-ai/veo3.1/image-to-video` | `fal-ai/veo3.1/fast/image-to-video` |
| First/Last Frame | `fal-ai/veo3.1/first-last-frame-to-video` | `fal-ai/veo3.1/fast/first-last-frame-to-video` |
| Reference to Video | `fal-ai/veo3.1/reference-to-video` | -- |
| Extend Video | `fal-ai/veo3.1/extend-video` | `fal-ai/veo3.1/fast/extend-video` |

## Input Parameters (Text to Video)

| Parameter | Type | Default | Options |
|-----------|------|---------|---------|
| `prompt` | string | *required* | Text description |
| `aspect_ratio` | string | `"16:9"` | `"16:9"`, `"9:16"` |
| `duration` | string | `"8s"` | `"5s"` to `"8s"` |
| `resolution` | string | `"720p"` | `"720p"`, `"1080p"`, `"4K"` |
| `generate_audio` | boolean | `true` | Audio sync (dialogue, SFX, ambient) |
| `auto_fix` | boolean | `true` | Auto-rewrite prompts that fail policy |
| `safety_tolerance` | string | `"4"` | `"1"` (strict) to `"6"` (lenient) |

## Response

```json
{ "video": { "url": "https://storage.googleapis.com/..." } }
```

## TypeScript Integration

```typescript
import { fal } from "@fal-ai/client";

// Subscribe (waits for result)
const result = await fal.subscribe("fal-ai/veo3.1", {
  input: {
    prompt: "...",
    resolution: "1080p",
    aspect_ratio: "16:9",
    duration: "8s",
    generate_audio: true,
  },
  logs: true,
  onQueueUpdate: (update) => {
    if (update.status === "IN_PROGRESS") {
      update.logs.map((log) => log.message).forEach(console.log);
    }
  },
});

const videoUrl = result.data.video.url;

// Queue-based (submit + poll)
const { request_id } = await fal.queue.submit("fal-ai/veo3.1", {
  input: { prompt: "..." },
});
const output = await fal.queue.result("fal-ai/veo3.1", { requestId: request_id });
```

## Image to Video

Accepts `image_url` (jpg, jpeg, png, webp, gif, avif) plus `prompt` for motion direction.
The prompt should describe **what changes** — camera movement, light shifts, temporal evolution.
The image already provides the visual information.

```typescript
const result = await fal.subscribe("fal-ai/veo3.1/image-to-video", {
  input: {
    image_url: "https://...",
    prompt: "Camera slowly orbits around the product, revealing the back panel...",
    resolution: "1080p",
    generate_audio: false,
  },
});
```

## Pricing

| Tier | Resolution | No Audio | With Audio |
|------|-----------|----------|------------|
| Standard | 720p/1080p | $0.20/sec | $0.40/sec |
| Standard | 4K | $0.40/sec | $0.60/sec |
| Fast | 720p/1080p | $0.10/sec | $0.15/sec |
| Fast | 4K | $0.30/sec | $0.35/sec |

8s 1080p with audio (standard): **$3.20**
8s 1080p with audio (fast): **$1.20**

## Key Differences from LTX

- No `negative_prompt` — use `auto_fix` instead
- No `seed`, `num_inference_steps`, or `guidance_scale`
- Built-in audio generation (dialogue, SFX, ambient)
- Aspect ratio limited to 16:9 and 9:16
- Duration 5-8 seconds (shorter than LTX)
