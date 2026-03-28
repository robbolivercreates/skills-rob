---
name: ltx-video-2-3
description: Generate AI videos using LTX Video 2.3 (Lightricks) via fal.ai API. Supports 7 endpoints — text-to-video, image-to-video, audio-to-video, extend-video, and retake-video — with native audio generation, up to 4K resolution, 50fps, and 20-second duration. Includes a CLI script for quick generation and comprehensive prompt engineering guide. Use when generating AI videos with LTX, creating text-to-video content, animating images, extending or retaking video segments, writing video prompts for fal.ai, or integrating LTX 2.3 into applications. Triggers on "LTX video", "LTX 2.3", "fal.ai video", "text-to-video", "image-to-video", "audio-to-video", "extend video", "retake video", "AI video generation", "generate video with LTX", "Lightricks video", "video from text", "animate image", "video with audio".
---

# LTX Video 2.3

Generate AI videos via fal.ai using Lightricks' LTX-2.3 — 22B parameter DiT model with native audio, up to 4K, 50fps, 20s.

## Quick Start — CLI Script

Requires `FAL_KEY` environment variable. Run `scripts/ltx_video.py`:

```bash
# Text-to-video (6s, 1080p, with audio)
python scripts/ltx_video.py text "A slow tracking shot through a misty forest at dawn. Golden sunlight filters through pine trees. A deer stands in a clearing, then bounds into shadows." -o video.mp4

# Image-to-video
python scripts/ltx_video.py image "Gentle parallax, wind rustles leaves" --image https://example.com/photo.jpg -o animated.mp4

# Audio-to-video
python scripts/ltx_video.py audio --audio https://example.com/speech.mp3 --prompt "A woman speaking into a microphone in a recording studio"

# Long video (20s, fast mode)
python scripts/ltx_video.py text "Your prompt" -d 20 --fast -o long.mp4

# 4K cinematic
python scripts/ltx_video.py text "Your prompt" -r 2160p --fps 24 -o cinematic.mp4

# Portrait (9:16 for Reels/TikTok)
python scripts/ltx_video.py text "Your prompt" -a 9:16 -o reel.mp4

# Extend existing video
python scripts/ltx_video.py extend --video https://example.com/clip.mp4 --prompt "Character walks toward horizon" -d 5

# Retake segment (replace audio only)
python scripts/ltx_video.py retake "New dialogue and music" --video https://example.com/clip.mp4 --start 2.0 -d 4.0 --retake-mode replace_audio
```

## Endpoint Selection

| Need | Endpoint | Duration |
|------|----------|----------|
| Best quality | Pro (`text-to-video` / `image-to-video`) | 6-10s |
| Speed + long videos | Fast (`text-to-video/fast` / `image-to-video/fast`) | 6-20s |
| Audio-driven visuals | `audio-to-video` | 2-20s (matches audio) |
| Continue a clip | `extend-video` | 1-20s extension |
| Fix a segment | `retake-video` | 2-20s segment |

## Prompt Rules

Write as a **single flowing paragraph**, present tense, 4-8 sentences covering:

1. **Shot** — camera type and movement
2. **Scene** — lighting, color, atmosphere
3. **Action** — what happens sequentially
4. **Character** — physical traits (NOT emotions)
5. **Camera** — movement timing
6. **Audio** — ambient sound, music, dialogue in quotes

**Key tips:**
- Longer prompts = better results (especially for longer videos)
- Image-to-video: describe only MOTION, not what's already in the image
- Audio-to-video: audio drives energy/pacing, NOT lip-sync
- Use `guidance_scale: 7-9` for faithful prompts, `3-5` for creative freedom

For full prompt templates and vocabulary, see [references/prompt-engineering.md](references/prompt-engineering.md).

## Pricing Quick Reference

| Type | 1080p | 1440p | 4K |
|------|-------|-------|-----|
| Fast | $0.06/s | $0.12/s | $0.24/s |
| Pro | $0.08/s | $0.16/s | $0.32/s |
| Audio/Extend/Retake | $0.10/s | — | — |

6s 1080p fast = **$0.36** | 10s 1080p pro = **$0.80** | 20s 1080p fast = **$1.20**

## Key Specs

- **Resolution**: 1080p, 1440p, 2160p (4K)
- **Aspect ratio**: 16:9 (landscape), 9:16 (native portrait)
- **FPS**: 24, 25, 48, 50
- **Duration**: Pro 6-10s, Fast 6-20s (>10s needs 25fps + 1080p)
- **Audio**: Native synchronized generation (toggle with `generate_audio`)
- **Output**: MP4
- **License**: Apache 2.0 (open source, commercial use)

## Limitations

- No reliable text/logo rendering in-scene — add in post
- Audio-to-video is pacing-driven, NOT lip-sync
- Complex physics (water sim, crowds) can be inconsistent
- Pro endpoints max at 10s — use Fast for 11-20s
- >10s videos require 25fps + 1080p resolution

## References

- **[API Reference](references/api-reference.md)** — All 7 endpoints, parameters, code examples (Python/JS/cURL), pricing, output schema
- **[Prompt Engineering](references/prompt-engineering.md)** — Camera/lighting vocabulary, templates by use case, mode-specific tips, negative prompts
