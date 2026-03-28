# LTX 2.3 API Reference

## Table of Contents
- [Authentication](#authentication)
- [Endpoints Overview](#endpoints-overview)
- [Text-to-Video](#text-to-video)
- [Image-to-Video](#image-to-video)
- [Audio-to-Video](#audio-to-video)
- [Extend-Video](#extend-video)
- [Retake-Video](#retake-video)
- [Output Schema](#output-schema)
- [Pricing](#pricing)

---

## Authentication

```bash
export FAL_KEY="YOUR_API_KEY"
```

```python
import fal_client
# Reads FAL_KEY from environment automatically
```

```javascript
import { fal } from "@fal-ai/client";
fal.config({ credentials: process.env.FAL_KEY });
```

## Endpoints Overview

| # | Endpoint | ID | Best For |
|---|----------|----|----------|
| 1 | Text-to-Video Pro | `fal-ai/ltx-2.3/text-to-video` | High-quality generation |
| 2 | Text-to-Video Fast | `fal-ai/ltx-2.3/text-to-video/fast` | Speed + long videos (up to 20s) |
| 3 | Image-to-Video Pro | `fal-ai/ltx-2.3/image-to-video` | Animate still images |
| 4 | Image-to-Video Fast | `fal-ai/ltx-2.3/image-to-video/fast` | Fast animation + long (up to 20s) |
| 5 | Audio-to-Video | `fal-ai/ltx-2.3/audio-to-video` | Audio-driven video |
| 6 | Extend-Video | `fal-ai/ltx-2.3/extend-video` | Extend existing video |
| 7 | Retake-Video | `fal-ai/ltx-2.3/retake-video` | Replace segments |

---

## Text-to-Video

### Pro: `fal-ai/ltx-2.3/text-to-video`

| Parameter | Type | Required | Default | Values |
|-----------|------|----------|---------|--------|
| `prompt` | string | YES | — | 1-5000 chars |
| `duration` | int | no | 6 | 6, 8, 10 |
| `resolution` | string | no | "1080p" | "1080p", "1440p", "2160p" |
| `aspect_ratio` | string | no | "16:9" | "16:9", "9:16" |
| `fps` | int | no | 25 | 24, 25, 48, 50 |
| `generate_audio` | bool | no | true | true/false |

### Fast: `fal-ai/ltx-2.3/text-to-video/fast`

Same parameters but `duration` supports: **6, 8, 10, 12, 14, 16, 18, 20** (>10s requires 25fps + 1080p).

### Python Example
```python
import fal_client

result = fal_client.subscribe("fal-ai/ltx-2.3/text-to-video", arguments={
    "prompt": "A slow tracking shot through a misty forest at dawn. Golden sunlight filters through pine trees, illuminating dust particles. A deer stands in a clearing, ears perked, then bounds into the shadows. The camera follows with a gentle pan, soft rustle of leaves and birdsong fill the air.",
    "duration": 8,
    "resolution": "1080p",
    "aspect_ratio": "16:9",
    "fps": 25,
    "generate_audio": True
})
print(result["video"]["url"])
```

### JavaScript Example
```javascript
const result = await fal.subscribe("fal-ai/ltx-2.3/text-to-video", {
  input: {
    prompt: "Your detailed prompt here",
    duration: 8,
    resolution: "1080p",
    aspect_ratio: "16:9",
    fps: 25,
    generate_audio: true
  },
  logs: true,
  onQueueUpdate: (update) => {
    if (update.status === "IN_PROGRESS") {
      update.logs.forEach(log => console.log(log.message));
    }
  }
});
```

### cURL Example
```bash
curl -X POST "https://fal.run/fal-ai/ltx-2.3/text-to-video" \
  -H "Authorization: Key $FAL_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Your prompt here",
    "duration": 6,
    "resolution": "1080p",
    "fps": 25,
    "generate_audio": true
  }'
```

---

## Image-to-Video

### Pro: `fal-ai/ltx-2.3/image-to-video`

| Parameter | Type | Required | Default | Values |
|-----------|------|----------|---------|--------|
| `image_url` | string | YES | — | URL (PNG/JPEG/WebP/AVIF/HEIF) |
| `prompt` | string | YES | — | 1-5000 chars (describe motion) |
| `end_image_url` | string | no | — | URL (for transition videos) |
| `duration` | int | no | 6 | 6, 8, 10 |
| `resolution` | string | no | "1080p" | "1080p", "1440p", "2160p" |
| `aspect_ratio` | string | no | "auto" | "auto", "16:9", "9:16" |
| `fps` | int | no | 25 | 24, 25, 48, 50 |
| `generate_audio` | bool | no | true | true/false |

### Fast: `fal-ai/ltx-2.3/image-to-video/fast`

Same but `duration` supports up to 20s (>10s requires 25fps + 1080p).

### Python Example
```python
result = fal_client.subscribe("fal-ai/ltx-2.3/image-to-video", arguments={
    "image_url": "https://example.com/photo.jpg",
    "prompt": "Subtle parallax movement, gentle handheld sway. Wind rustles through leaves.",
    "duration": 6,
    "resolution": "1080p",
    "generate_audio": True
})
```

### Start + End Frame (Transition)
```python
result = fal_client.subscribe("fal-ai/ltx-2.3/image-to-video", arguments={
    "image_url": "https://example.com/start.jpg",
    "end_image_url": "https://example.com/end.jpg",
    "prompt": "Smooth morph transition between scenes with cinematic lighting shift.",
    "duration": 6
})
```

---

## Audio-to-Video

### `fal-ai/ltx-2.3/audio-to-video`

| Parameter | Type | Required | Default | Values |
|-----------|------|----------|---------|--------|
| `audio_url` | string | YES | — | URL (MP3, etc. 2-20s duration) |
| `image_url` | string | no | — | URL (first frame image) |
| `prompt` | string | conditional | — | Required if no image_url |
| `guidance_scale` | float | no | 5 (text) / 9 (image) | 1-50 |

**Note**: Audio shapes energy and pacing, NOT frame-accurate lip-sync.

### Python Example
```python
result = fal_client.subscribe("fal-ai/ltx-2.3/audio-to-video", arguments={
    "audio_url": "https://example.com/audio.mp3",
    "prompt": "A woman speaking into a vintage microphone in a dimly lit recording studio.",
    "guidance_scale": 5
})
```

### With First Frame
```python
result = fal_client.subscribe("fal-ai/ltx-2.3/audio-to-video", arguments={
    "audio_url": "https://example.com/speech.mp3",
    "image_url": "https://example.com/speaker.jpg",
    "guidance_scale": 9
})
```

---

## Extend-Video

### `fal-ai/ltx-2.3/extend-video`

| Parameter | Type | Required | Default | Values |
|-----------|------|----------|---------|--------|
| `video_url` | string | YES | — | URL of video to extend |
| `prompt` | string | no | — | Description of extension |
| `duration` | float | no | 5 | 1-20 seconds |
| `mode` | enum | no | "end" | "start", "end" |
| `context` | float | no | — | 1-20s of input used as context |

### Python Example
```python
result = fal_client.subscribe("fal-ai/ltx-2.3/extend-video", arguments={
    "video_url": "https://example.com/original.mp4",
    "prompt": "The character turns and walks toward the horizon as the sun sets.",
    "duration": 5,
    "mode": "end"
})
```

---

## Retake-Video

### `fal-ai/ltx-2.3/retake-video`

| Parameter | Type | Required | Default | Values |
|-----------|------|----------|---------|--------|
| `video_url` | string | YES | — | URL of video |
| `prompt` | string | YES | — | 1-5000 chars |
| `start_time` | float | no | 0 | 0-20 seconds |
| `duration` | float | no | 5 | 2-20 seconds |
| `retake_mode` | enum | no | "replace_audio_and_video" | "replace_audio", "replace_video", "replace_audio_and_video" |

### Python Example
```python
result = fal_client.subscribe("fal-ai/ltx-2.3/retake-video", arguments={
    "video_url": "https://example.com/video.mp4",
    "prompt": "Replace with a brighter, more energetic scene. Upbeat music plays.",
    "start_time": 2.0,
    "duration": 4.0,
    "retake_mode": "replace_audio_and_video"
})
```

---

## Output Schema

All endpoints return:
```json
{
  "video": {
    "url": "string",
    "file_name": "string",
    "content_type": "video/mp4",
    "file_size": 0,
    "width": 1920,
    "height": 1080,
    "fps": 25.0,
    "duration": 6.0,
    "num_frames": 150
  }
}
```

---

## Pricing

### Text-to-Video / Image-to-Video

| Variant | 1080p | 1440p | 2160p (4K) |
|---------|-------|-------|------------|
| Fast | $0.06/sec | $0.12/sec | $0.24/sec |
| Pro | $0.08/sec | $0.16/sec | $0.32/sec |

### Audio-to-Video / Extend / Retake

All at **$0.10/sec** (1080p).

### Quick Cost Table

| Scenario | Cost |
|----------|------|
| 6s 1080p (fast) | $0.36 |
| 6s 1080p (pro) | $0.48 |
| 10s 1080p (fast) | $0.60 |
| 10s 4K (pro) | $3.20 |
| 20s 1080p (fast) | $1.20 |
| 5s extend | $0.50 |

### Queue-Based (Async)

```python
# Submit to queue
handler = fal_client.submit("fal-ai/ltx-2.3/text-to-video", arguments={...})
request_id = handler.request_id

# Check status later
status = fal_client.status("fal-ai/ltx-2.3/text-to-video", request_id)

# Get result when done
result = fal_client.result("fal-ai/ltx-2.3/text-to-video", request_id)
```

```javascript
// Submit to queue
const { request_id } = await fal.queue.submit("fal-ai/ltx-2.3/text-to-video", {
  input: { prompt: "..." },
  webhookUrl: "https://your-webhook.com/callback"
});

// Check status
const status = await fal.queue.status("fal-ai/ltx-2.3/text-to-video", { requestId: request_id });

// Get result
const result = await fal.queue.result("fal-ai/ltx-2.3/text-to-video", { requestId: request_id });
```
