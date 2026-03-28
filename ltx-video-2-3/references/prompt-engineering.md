# LTX 2.3 Prompt Engineering Guide

## Table of Contents
- [Core Principles](#core-principles)
- [Six Essential Elements](#six-essential-elements)
- [Camera Vocabulary](#camera-vocabulary)
- [Lighting Vocabulary](#lighting-vocabulary)
- [Style Keywords](#style-keywords)
- [Prompt Templates by Use Case](#prompt-templates-by-use-case)
- [Mode-Specific Tips](#mode-specific-tips)
- [Negative Prompts](#negative-prompts)
- [What to Avoid](#what-to-avoid)
- [Temperature Settings](#temperature-settings)

---

## Core Principles

1. Write as a **single flowing paragraph** in **present tense**
2. Use **4-8 descriptive sentences** — longer, detailed prompts outperform short ones
3. Match detail level to shot scale (close-up = more specificity)
4. Describe characters by **physical traits**, not internal emotions
5. Include audio description when `generate_audio: true`
6. Start simple, add complexity gradually

## Six Essential Elements

### 1. Shot Establishment
Open with cinematography terminology:
- "A slow tracking shot reveals..."
- "Close-up of..."
- "Bird's eye view of..."
- "A wide establishing shot captures..."

### 2. Scene Setting
Describe lighting, color palette, textures, atmosphere:
- "Warm golden hour light bathes the scene..."
- "Neon signs cast blue reflections on wet asphalt..."
- "Soft overcast light diffuses through frosted glass..."

### 3. Action Description
Natural sequence from beginning to end:
- "She turns slowly, then breaks into a run..."
- "The camera pushes in as he lifts the cup..."
- "Leaves scatter across the frame as the wind picks up..."

### 4. Character Definition
Physical traits, NOT abstract emotions:
- YES: "A woman in her 30s with auburn hair, wearing a weathered leather jacket, eyes narrowing"
- NO: "A sad woman feeling nostalgic"

### 5. Camera Movement
Specify how and when:
- "The camera slowly pushes in as..."
- "Handheld follows close behind..."
- "Static frame, subject moves toward camera..."

### 6. Audio Description
Ambient sound, music, dialogue:
- "Distant thunder mixes with light rain on cobblestones."
- 'She whispers, "We need to go now."'
- "Upbeat electronic music pulses in the background."

## Camera Vocabulary

### Movement
follows, tracks, pans left/right, circles, tilts up/down, pushes in, pulls back, dollies, cranes up, handheld, steadicam, whip pan, rack focus

### Angles
eye-level, low angle, high angle, bird's eye, Dutch angle, over-the-shoulder, POV, worm's eye

### Shot Types
extreme close-up, close-up, medium close-up, medium shot, medium wide, wide shot, extreme wide, establishing shot

### Speed
slow tracking, fast zoom, gentle drift, rapid pan, static hold, time-lapse, slow motion

## Lighting Vocabulary

| Style | Keywords |
|-------|----------|
| Natural | golden hour, blue hour, overcast diffuse, dappled sunlight, moonlit |
| Studio | three-point lighting, softbox, ring light, key light, fill light, backlit |
| Dramatic | chiaroscuro, rim light, silhouette, volumetric rays, spotlight |
| Mood | warm amber glow, cool blue tones, neon accent, candlelit, firelight |
| Cinematic | anamorphic flares, haze, fog diffusion, god rays, lens bokeh |

## Style Keywords

| Category | Keywords |
|----------|----------|
| Film | cinematic, film grain, 35mm, anamorphic, IMAX, documentary |
| Digital | clean digital, HDR, hyper-realistic, photorealistic, raw footage |
| Artistic | painterly, impressionistic, noir, retro VHS, stop-motion, anime |
| Color | desaturated, vibrant, monochrome, teal and orange, pastel |
| Texture | grainy, smooth, crisp, soft focus, shallow depth of field |

## Prompt Templates by Use Case

### Cinematic Scene
```
A [camera movement] through [location] during [time of day]. [Lighting description] creates [mood]. [Character description] [action in present tense]. The camera [movement] as [secondary action]. [Audio: ambient sounds and/or music].
```

**Example:**
"A slow steadicam shot glides through an abandoned library at dusk. Shafts of dusty golden light stream through broken windows, illuminating floating particles. A young man in a worn tweed jacket runs his fingers along cracked leather spines, pulling one book free. The camera pushes in on his face as his eyes widen with recognition. Creaking wood and distant wind echo through the empty halls."

### Product B-Roll
```
[Shot type] of [product] [action/movement] on [surface/setting]. [Lighting style] highlights [specific detail]. [Camera movement]. [Background elements]. [Audio description].
```

**Example:**
"A macro close-up of a matte black wireless earbuds case slowly rotating on a dark slate surface. Soft studio rim lighting traces the metallic edges, catching subtle reflections. The camera pulls back to reveal the full case as the lid opens smoothly. Minimal, clean background with soft bokeh. A quiet mechanical click sounds as the case opens."

### Talking Head / Dialogue
```
[Shot type] of [character description] [speaking action] in [setting]. [Lighting]. [Character says: "dialogue"]. [Emotional cues through physical actions]. [Background audio].
```

**Example:**
"A medium close-up of a woman in her 40s with silver-streaked dark hair, wearing a navy blazer. She looks directly into the camera in a warmly lit home office. Three-point lighting with soft key. She says, 'The most important thing is to start before you feel ready.' She nods slightly and a hint of a smile crosses her face. Quiet ambient room tone."

### Nature / Landscape
```
[Establishing shot] of [landscape]. [Time of day and weather]. [Natural movement: wind, water, animals]. [Camera movement]. [Full audio scene].
```

### Social Media (9:16 Portrait)
```
[Vertical framing shot] of [subject centered in frame]. [Action optimized for vertical viewing]. [Bold lighting]. [Short, punchy movement]. [Trending audio style].
```

## Mode-Specific Tips

### Text-to-Video
- Emphasize ALL visual detail — everything is generated from scratch
- Include lighting, color, texture, atmosphere
- Longer prompts = better results for longer videos
- A 10-word prompt for a 10-second video leaves the model without direction

### Image-to-Video
- Focus on **motion and action** only
- Do NOT re-describe visual elements already in the image
- Simple motion prompts work best: "subtle parallax, slight handheld sway"
- Use `end_image_url` for controlled transitions

### Audio-to-Video
- Audio shapes **energy and pacing**, NOT lip-sync
- Describe the visual interpretation of the soundtrack
- Break dialogue into short phrases with acting directions between lines
- `guidance_scale: 5` for text-driven, `9` for image-driven

### Extend-Video
- Describe what happens **next** (or before, if mode: "start")
- Keep visual style consistent with the original video
- Use lower durations (3-5s) for more coherent extensions

### Retake-Video
- Be specific about what changes in the retaken segment
- `retake_mode: "replace_audio"` — keep visuals, change sound
- `retake_mode: "replace_video"` — keep sound, change visuals
- `retake_mode: "replace_audio_and_video"` — full replacement

## Negative Prompts

For local/self-hosted inference (NOT available on fal.ai managed endpoints):

### Default
```
shaky, glitchy, low quality, worst quality, deformed, distorted, disfigured, motion smear, motion artifacts, fused fingers, bad anatomy, weird hand, ugly
```

### Product Videos
```
shaky, glitchy, low quality, worst quality, deformed, distorted, blurry brand, unreadable text, warped product, unrealistic reflections, overexposed, underexposed
```

### Cinematic
```
shaky, amateur, handheld shake, lens dirt, compression artifacts, banding, posterization, flickering, strobing, jump cut, jarring transition
```

## What to Avoid

| Don't | Do Instead |
|-------|------------|
| "A sad woman" | "A woman with downcast eyes, shoulders slumped" |
| "Beautiful sunset" | "Deep orange and pink clouds streaked across a darkening sky" |
| Text/logos in scene | Add in post-production |
| Complex physics (water sim, crowds) | Keep physics interactions simple |
| Contradictory lighting | Be consistent with light source direction |
| Short prompts for long videos | Scale prompt detail with duration |
| Overloaded scenes | Focus on 1-2 subjects max |

## Temperature Settings

| Use Case | guidance_scale | Why |
|----------|---------------|-----|
| Faithful to prompt | 7-9 | Strict adherence |
| Creative exploration | 3-5 | More model freedom |
| Image-to-video | 9 | Preserve input image |
| Audio-driven | 5 | Balance audio + text |
| Product shots | 7-8 | Precise but natural |
