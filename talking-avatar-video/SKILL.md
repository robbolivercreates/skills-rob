---
name: talking-avatar-video
description: >
  Specialist skill for creating natural talking-head avatar videos using Grok
  Imagine Video (xAI) via fal.ai. Handles prompt architecture for lip-sync,
  voice characterization, audio environment design, and expression tracking
  so the avatar speaks naturally with synchronized mouth movement, emotional
  tone, and scene-appropriate ambient sound. Trigger when user says "make a
  talking video", "avatar speaking", "lip sync video", "talking head",
  "make them say…", "speaking avatar", or wants a character photo turned into
  a natural speech video.
---

# Talking Avatar Video — Grok Imagine Specialist

> **Purpose:** Transform a static character portrait into a natural-looking
> video where the avatar speaks with synchronized lip movement, expressive
> facial gestures, emotionally matched voice, and scene-appropriate ambient
> audio — all driven entirely by prompt engineering against the Grok Imagine
> Video model via fal.ai.

---

## Architecture Overview

```
INPUT: Character photo + speech content + voice profile
     │
     ▼
[Phase 1] CHARACTER PROFILE CONSTRUCTION
     │  Visual description from photo
     │  Voice signature definition
     ▼
[Phase 2] AUDIO ENVIRONMENT DESIGN
     │  Acoustic space + ambient sound
     │  Microphone proximity simulation
     ▼
[Phase 3] SPEECH PROMPT ASSEMBLY
     │  Spoken line + delivery direction
     │  Facial expression choreography
     │  Body language cues
     ▼
[Phase 4] VIDEO GENERATION
     │  Grok Imagine Video via fal.ai
     │  xai/grok-imagine-video/image-to-video
     ▼
[Phase 5] QUALITY REVIEW
     │  Lip-sync, expression, audio checks
     ▼
OUTPUT: Natural talking-head video (.mp4)
```

---

## How Grok Imagine Video Works

### Key Strengths
- **Voice generation**: Natural, paced, emotionally aligned speech
- **Facial expression tracking**: Expressions follow emotional context of words
- **Lip synchronization**: Mouth shapes track spoken phonemes
- **Camera awareness**: Maintains visual balance and natural framing
- **Prompt adherence**: Spoken content closely follows written scripts

### Technical Constraints
- **No separate audio parameters** — all audio/voice behavior is controlled
  entirely through the text prompt
- **Max prompt**: 4096 characters
- **Duration**: 1–15 seconds (sweet spot: 5–10s for talking heads)
- **Resolution**: 480p (faster, cheaper) or 720p (higher quality)
- **Aspect ratios**: 9:16, 16:9, 1:1, 4:3, 3:4, 3:2, 2:3
- **No explicit TTS engine** — the model generates voice from prompt description

### What This Means for Prompting
Since there are no audio API parameters, the prompt must encode EVERYTHING:
- What the person looks like (anchored by the input photo)
- What they say (exact dialogue in quotes)
- How they say it (tone, pace, accent, emotion)
- What their body does while speaking (gestures, expressions)
- What the audio environment sounds like (room tone, ambient sound)

---

## Phase 1 — Character Profile Construction

Build a structured character profile before writing any generation prompt.
This ensures consistency across multiple video generations.

### Profile Schema

```json
{
  "character_profile": {
    "visual_description": "[Match the input photo — describe what's visible: gender presentation, approximate age, hair, clothing, accessories, expression baseline]",
    "voice_signature": {
      "age": "[decade, e.g. '30s']",
      "gender": "[male | female | neutral]",
      "timbre": "[warm | bright | deep | raspy | smooth | husky | melodic]",
      "accent": "[specific accent if desired, e.g. 'British Cockney', 'Brazilian Portuguese', 'Southern US', 'neutral American']",
      "pace": "[slow and deliberate | conversational | quick and energetic | rapid-fire]",
      "energy": "[calm | warm | energetic | intense | laid-back | authoritative]"
    },
    "physical_mannerisms": {
      "gestures": "[e.g. 'talks with hands', 'touches hair when thinking', 'nods frequently']",
      "expression_range": "[e.g. 'wide smiles, raised eyebrows', 'subtle, controlled expressions']",
      "eye_contact": "[direct to camera | occasionally glances away | looking at someone off-screen]"
    }
  }
}
```

### Visual Description Rules

1. **Describe what the photo shows**, not what you imagine
2. **Include**: apparent age range, hair (style/length), clothing visible,
   accessories, skin tone (broad), facial hair if present
3. **Reference the photo**: Always include "as seen in the input image" or
   "visually matching the provided photo"
4. **Do NOT over-describe features** the model can see in the image —
   the photo is the primary visual anchor, the text is supplementary

### Voice Signature Guidelines

The voice signature is the single most important element for natural speech.
Be specific — vague descriptions produce generic voices.

| Quality | Weak (avoid) | Strong (use) |
|---------|-------------|--------------|
| Timbre | "nice voice" | "warm, slightly raspy baritone with chest resonance" |
| Accent | "has an accent" | "distinct British Cockney accent, drops h's" |
| Pace | "talks normally" | "quick, lively pace with natural pauses between thoughts" |
| Energy | "sounds good" | "cheerful and energetic, like greeting a friend" |

---

## Phase 2 — Audio Environment Design

The audio environment is critical for realism. A talking head with
studio-silent audio in a coffee shop scene sounds immediately fake.

### Audio Environment Schema

```json
{
  "audio_environment": {
    "acoustic_space": "[e.g. 'small room with soft surfaces', 'open outdoor park', 'busy cafe', 'car interior', 'professional studio']",
    "ambient_sound": "[e.g. 'faint traffic', 'coffee machine and murmur', 'birds chirping', 'air conditioning hum', 'silence with slight room tone']",
    "microphone_proximity": "[close-mic (podcast/vlog feel) | mid-distance (conversation) | far (environmental)]",
    "audio_quality": "[clean and crisp | slightly compressed (phone recording) | warm with room reverb | lo-fi with background noise]"
  }
}
```

### Environment-to-Audio Mapping

| Visual Scene | Acoustic Space | Ambient Sound | Mic Proximity |
|-------------|---------------|---------------|---------------|
| Plain wall / studio | Treated room, minimal reverb | Near silence, slight room tone | Close-mic |
| Living room | Medium room, soft surfaces | Faint household sounds | Mid-distance |
| Coffee shop | Open space, hard surfaces | Chatter, coffee machine, cups | Mid-distance |
| Outdoor park | Open air, no walls | Birds, wind, distant traffic | Close-mic (vlog) |
| Car interior | Small enclosed space | Engine hum, road noise | Close-mic |
| Office | Medium room, mixed surfaces | Keyboard clicks, AC hum | Mid-distance |
| Bedroom | Small room, soft surfaces | Very quiet, slight fabric rustle | Close-mic |

### Prompt Integration

Weave the audio environment INTO the generation prompt naturally:

**Bad** (disconnected):
```
A woman talks. The room has echo. There is traffic noise.
```

**Good** (integrated):
```
...speaking in a warm, conversational tone, her voice carrying the slight
natural reverb of a small living room, with faint sounds of household
activity in the background...
```

---

## Phase 3 — Speech Prompt Assembly

This is the core skill. The generation prompt must fuse visual, vocal,
and behavioral elements into a single cohesive scene description.

### The Master Prompt Formula

```
[VISUAL ANCHOR] + [VOICE DELIVERY] + [EXACT DIALOGUE] + [EMOTIONAL TONE] +
[PHYSICAL BEHAVIOR] + [AUDIO ENVIRONMENT] + [CAMERA DIRECTION]
```

### Identity Rule (Critical)

**NEVER describe the person's appearance in the prompt.** No age, gender,
ethnicity, hair, clothing, body type — none of it. The model SEES the
input photo. The photo IS the identity anchor. Describing the person is
redundant at best and creates conflicts at worst (e.g., prompt says "woman"
but photo shows a man).

Always open with: `The person in the provided image`

This follows the same principle as Scene DNA Library: identity comes
exclusively from the image, never from prompt text.

### Master Prompt Template

```
The person in the provided image [says | speaks | announces | whispers]
'[EXACT DIALOGUE IN SINGLE QUOTES]' in a [tone adjective], [energy adjective]
[accent description] voice, speaking at a [pace description].

[Facial expression direction]: [e.g. "eyes bright and engaged, breaking
into a smile at the end of the sentence, eyebrows lifting for emphasis"].

[Body language direction]: [e.g. "subtle hand gesture on the key point,
slight forward lean showing engagement, natural head movement while speaking"].

[Audio environment]: [e.g. "voice carries the natural warmth of a small
room, with faint ambient sounds of a quiet home environment"].

[Camera direction]: [e.g. "Camera holds steady at eye level, medium
close-up framing, maintaining direct eye contact with the viewer"].
```

### Example — Full Generation Prompt

```
The person in the provided image speaks directly to camera with a warm,
expressive British Cockney accent, says 'Right then, quick check-in.
Keepin' it simple today, love. Just show up, smash out a proper sesh,
and crack on with the day.' in a cheerful, energetic tone, speaking at
a quick, lively pace.

Face animated and engaging — eyebrows lifting on emphasis words, a bright
smile forming on 'smash out a proper sesh', direct eye contact with the
camera throughout.

Subtle natural gestures: slight head tilt when saying 'love', small
forward lean on 'crack on with the day' for emphasis.

Voice carries naturally in a small room with soft acoustics, clean
close-mic audio quality like a casual vlog recording.

Camera holds steady, medium close-up at eye level, natural framing
with slight headroom.
```

### Dialogue Writing Rules

1. **Always put exact speech in single quotes** within the prompt
2. **Write phonetically for accents**: "Keepin' it" not "Keeping it"
   (reinforces accent for the model)
3. **Keep dialogue under 30 words for 5s videos, under 60 for 10s**
   — cramming too much speech into short duration creates unnatural rush
4. **Include natural speech patterns**: contractions, filler pauses,
   emphasis words — nobody speaks in perfect grammar
5. **Match vocabulary to character**: A Cockney accent uses "love", "proper",
   "crack on" — not "furthermore" and "subsequently"

### Duration-to-Dialogue Guidelines

| Duration | Max Words | Best For |
|----------|----------|----------|
| 3–5s | 15–25 words | Single sentence, reaction, greeting |
| 6–8s | 30–45 words | Short statement, 2-3 sentences |
| 10–12s | 50–70 words | Full thought, mini-monologue |
| 13–15s | 70–90 words | Extended speech, storytelling beat |

### Emotional Tone Vocabulary

Use specific emotional descriptors that Grok tracks well:

| Category | Strong Descriptors |
|----------|-------------------|
| Happy | cheerful, beaming, elated, warmly amused, grinning |
| Serious | earnest, grave, measured, solemn, focused |
| Casual | relaxed, laid-back, easy-going, nonchalant, breezy |
| Excited | animated, buzzing, enthusiastic, electric, fired-up |
| Tender | gentle, soft-spoken, intimate, caring, heartfelt |
| Confident | assured, bold, commanding, unwavering, self-possessed |
| Frustrated | exasperated, tense, clipped speech, strained patience |

---

## Phase 4 — Video Generation

### API Configuration (via fal.ai)

The existing Persona Nano project uses this endpoint through `geminiService.ts`:

```typescript
// Endpoint: xai/grok-imagine-video/image-to-video
// Via fal.subscribe() for queue-based reliability

const input = {
  prompt: assembledPrompt,      // The full prompt from Phase 3
  image_url: cdnImageUrl,       // Uploaded via fal.storage.upload()
  duration: selectedDuration,   // 1-15 seconds
  aspect_ratio: selectedRatio,  // '9:16' for portrait, '16:9' for landscape
  resolution: '720p',           // Always 720p for talking heads
};
```

### Recommended Settings for Talking Heads

| Parameter | Recommended | Reasoning |
|-----------|------------|-----------|
| Duration | 5–10s | Sweet spot for natural speech pacing |
| Aspect Ratio | 9:16 (portrait) | Natural for selfie/vlog talking heads |
| Resolution | 720p | Higher detail on face/lips for sync quality |
| Prompt length | 600–1500 chars | Enough detail without hitting limits |

### Aspect Ratio Selection for Talking Heads

| Content Type | Aspect Ratio | Use Case |
|-------------|-------------|----------|
| Social media story / reel | 9:16 | Instagram, TikTok, YouTube Shorts |
| YouTube / presentation | 16:9 | Landscape talking head |
| Profile / thumbnail | 1:1 | Square format |
| Testimonial overlay | 4:3 | Traditional video feel |

### Cost Awareness

| Resolution | Cost/Second | 10s Video Cost |
|-----------|------------|---------------|
| 480p | ~$0.06 | ~$0.60 |
| 720p | ~$0.08 | ~$0.80 |

Always use 720p for talking heads — the small cost difference is worth the
lip-sync fidelity improvement.

---

## Phase 5 — Quality Review Checklist

After generation, evaluate the video against these criteria before delivery:

### Lip Sync Quality
- [ ] Mouth movements match the pace of spoken words
- [ ] Lips close naturally between phrases (not perpetually open)
- [ ] Jaw movement is proportional to vowel sounds
- [ ] No "fish mouth" — lips flapping without correlation to speech

### Facial Expression
- [ ] Expression matches the emotional tone of the words
- [ ] Eyes are engaged and natural (not dead/staring)
- [ ] Eyebrow movement correlates with emphasis points
- [ ] Micro-expressions present (slight squints, brow furrows)

### Voice Quality
- [ ] Voice matches the described timbre and accent
- [ ] Pace feels natural, not rushed or artificially slow
- [ ] Emotional tone is consistent with the delivery direction
- [ ] No robotic artifacts or unnatural pitch shifts

### Audio Environment
- [ ] Room tone / ambient sound matches the visual scene
- [ ] Voice doesn't sound disconnected from the space
- [ ] No jarring silence that contradicts a busy scene
- [ ] Microphone proximity feels natural for the framing

### Physical Naturalness
- [ ] Head moves naturally while speaking (not frozen)
- [ ] Breathing is visible/implied (chest movement, pauses)
- [ ] Hands/body move naturally if visible in frame
- [ ] No uncanny valley stillness in non-speaking moments

---

## Common Failure Modes & Fixes

| Problem | Cause | Prompt Fix |
|---------|-------|-----------|
| Lips don't sync | Prompt doesn't include explicit speech | Always use `says '[exact words]'` in quotes |
| Voice sounds robotic | Vague voice description | Add specific timbre, accent, pace, and emotional descriptors |
| Dead eyes / staring | No expression direction | Add: "eyes bright and engaged, natural blink rate" |
| Frozen body | Only described speech, not movement | Add body language: "subtle gestures, natural head movement" |
| Audio doesn't match scene | No environment description | Add acoustic space + ambient sound description |
| Speech too fast/slow | Word count vs duration mismatch | Follow duration-to-dialogue table strictly |
| Accent disappears | Only mentioned once | Reinforce in voice description AND in dialogue spelling |
| Unnatural pause | Too few words for duration | Either add more dialogue or specify "contemplative pause" |
| Face morphs/warps | Low quality + complex movement | Use 720p, reduce gesture complexity, keep framing tight |
| Multiple faces appear | Ambiguous prompt subject | Start prompt with singular clear subject description |

---

## Advanced Techniques

### Technique 1: Emotional Arc Within a Single Video

For longer clips (10–15s), choreograph emotional shifts:

```
...says 'I wasn't sure at first...' with a slightly uncertain expression
and measured pace, then brightens noticeably as she continues '...but
honestly? It changed everything.' — voice lifting with genuine enthusiasm,
eyes widening, breaking into a warm smile.
```

### Technique 2: Reaction Shots (No Dialogue)

Not every talking head needs speech. Reaction videos are powerful:

```
A [person matching the image] listens intently to something off-screen,
initially with a neutral expression. Slowly, a knowing smile forms —
eyes narrowing slightly with amusement. A brief exhale of laughter,
barely audible. The quiet hum of an office environment in the background.
```

### Technique 3: Multi-Video Continuity

When generating a series of clips for the same character:

1. **Lock the voice signature** — use identical voice description across all
2. **Lock the audio environment** — same room/space across the series
3. **Vary the emotional tone** per clip to create narrative progression
4. **Use the same input photo** for visual consistency
5. **Keep framing consistent** — same aspect ratio and camera distance

### Technique 4: Whisper / ASMR / Quiet Speech

```
...speaks in a soft, intimate near-whisper, barely above breath volume,
with careful articulation of each word. Close-mic recording quality,
every subtle mouth sound audible. The room is completely silent except
for her voice.
```

### Technique 5: Energetic / High-Affect Delivery

```
...practically bursting with excitement, voice rising on 'can you BELIEVE
it?!' — animated hand gestures, eyebrows shooting up, leaning into the
camera. Fast-paced delivery with natural breath catches between rapid
sentences.
```

---

## Integration with Persona Nano

### Existing Infrastructure

The Persona Nano project already has:
- **VideoGenerator.tsx**: Full UI with model selection, motion templates,
  duration/ratio/quality controls, history
- **geminiService.ts**: `generateVideo()` function with Grok support at
  `xai/grok-imagine-video/image-to-video`
- **fal.ai SDK**: Image upload to CDN, queue-based subscribe, abort support
- **Motion template "Talking"**: Basic prompt already exists

### Where This Skill Adds Value

This skill upgrades the basic "Talking" motion template into a full
prompt engineering system. Instead of:

```
Speaking naturally, lips moving, expressive face, subtle gestures
```

The skill produces rich, structured prompts like the master template in
Phase 3 — with voice signature, audio environment, expression choreography,
and dialogue-aware delivery direction.

### Implementation Path

To integrate this skill's prompt architecture into the app:

1. **Talking Head Mode**: Add a dedicated "Talking Head" section in
   VideoGenerator.tsx (beyond the simple motion template)
2. **Voice Profile Builder**: UI for selecting voice characteristics
   (timbre, accent, pace, energy)
3. **Dialogue Input**: Dedicated text area for the exact speech content
4. **Scene Audio Preset**: Dropdown matching audio environment to the
   character's scene context
5. **Smart Prompt Assembly**: `buildTalkingHeadPrompt()` function that
   assembles all elements into the master template

### Proposed Service Function

```typescript
interface TalkingHeadConfig {
  dialogue: string;
  voiceTimbre: string;
  voiceAccent: string;
  voicePace: 'slow' | 'conversational' | 'energetic' | 'rapid';
  voiceEnergy: string;
  emotionalTone: string;
  audioEnvironment: 'studio' | 'living-room' | 'cafe' | 'outdoor' | 'car' | 'office' | 'bedroom';
  cameraFraming: 'close-up' | 'medium-close-up' | 'medium-shot';
  characterAge?: string;
  characterGender?: string;
}

function buildTalkingHeadPrompt(config: TalkingHeadConfig): string {
  // Assemble using the master template from Phase 3
  // Returns a prompt string ready for generateVideo()
}
```

---

## Quick Reference Card

```
USER SAYS "MAKE A TALKING VIDEO" / "AVATAR SPEAKING"
  → Phase 1: Build character profile (visual + voice)
  → Phase 2: Design audio environment
  → Phase 3: Assemble speech prompt (master template)
  → Phase 4: Generate via Grok Imagine (720p, 9:16)
  → Phase 5: Quality review (lip sync, expression, audio)

PROMPT FORMULA:
  [Visual anchor] + says '[dialogue]' + [voice delivery] +
  [expression direction] + [body language] + [audio environment] +
  [camera direction]

ALWAYS:
  • Exact dialogue in single quotes
  • Specific voice signature (timbre + accent + pace + energy)
  • Audio environment matching the visual scene
  • Expression choreography tied to speech content
  • 720p resolution for lip-sync fidelity
  • Word count matched to duration

NEVER:
  • Vague voice descriptions ("nice voice", "talks normally")
  • Dialogue without delivery direction
  • Speech without facial expression cues
  • Audio silence in a visually noisy scene
  • More than 90 words for 15 seconds
  • Less than 15 words for 5 seconds
```

---

## Full Prompt Example (Copy-Paste Ready)

### Input Photo: Woman, 30s, colorful blazer, afro hair, geometric earrings

```
A smiling Black woman in her 30s with natural afro hair, wearing a colorful
patterned blazer and large geometric earrings, visually matching the provided
image, says 'Right then, quick check-in. Keepin' it simple today, love.
Just show up, smash out a proper sesh, and crack on with the day.' in a
cheerful, energetic tone with a distinct warm British Cockney accent,
speaking at a quick, lively pace.

Her face is animated and engaging throughout — eyebrows lifting on 'proper
sesh', a bright genuine smile widening on 'crack on with the day', eyes
maintaining warm direct contact with the camera. Natural blink rate, subtle
micro-expressions between phrases.

Subtle hand gesture when saying 'simple today', slight forward lean on
'smash out', relaxed shoulders with natural breathing movement visible.

Voice carries cleanly with close-mic vlog quality, the slight natural
acoustic of a small well-lit room, minimal ambient noise — just a hint
of soft room tone in the background.

Camera holds steady at eye level, medium close-up framing with comfortable
headroom, natural depth of field with softly blurred background.
```

### Generation Settings
- **Model**: Grok Imagine (`xai/grok-imagine-video/image-to-video`)
- **Duration**: 8 seconds
- **Aspect Ratio**: 9:16 (portrait/reel)
- **Resolution**: 720p

---

## Prompt Construction Checklist (Before Generating)

Use this checklist every time before sending a generation request:

- [ ] Visual description references the input photo explicitly
- [ ] Dialogue is in single quotes with exact wording
- [ ] Voice signature has timbre + accent + pace + energy (all four)
- [ ] Emotional tone uses specific descriptors (not generic)
- [ ] Facial expressions are choreographed to dialogue beats
- [ ] Body language is described (even if minimal)
- [ ] Audio environment matches the visual scene
- [ ] Camera direction is specified (framing + angle + stability)
- [ ] Word count matches selected duration (see table)
- [ ] Prompt is under 4096 characters total
- [ ] Resolution is set to 720p
- [ ] No conflicting instructions in the prompt
