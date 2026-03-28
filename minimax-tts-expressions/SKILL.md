---
name: minimax-tts-expressions
description: >
  Emotion, interjection, and pacing engine for Minimax speech-02-hd TTS via fal.ai.
  Prepares avatar scripts with dynamic mood detection, inline (interjection) tags, and
  pause markers. Includes 20 character personality profiles with extensible schema.
  Use when building or modifying TTS script preparation, adding new avatar characters,
  tuning voice_modify parameters, integrating Minimax emotion API, inserting interjections
  or pauses into scripts, or debugging TTS output quality. Triggers on "Minimax TTS",
  "speech-02-hd", "voice expression", "interjection", "avatar voice", "script tagging",
  "emotion detection", "voice_modify", "fal.ai TTS", "prepare script", "character profile",
  "pacing", "pause markers", "add new character".
---

# Minimax TTS Expressions

Prepare scripts for Minimax speech-02-hd with emotion, interjections, and pacing.
The engine analyzes script content to dynamically set mood, insert natural-sounding
interjections, and add breathing pauses — all tuned per character personality.

## Quick Start

Copy `scripts/prepare-script.ts` into your project. Use it like this:

```typescript
import { prepareScript } from "./prepare-script";

const { text, emotion, voiceModify, speed } = prepareScript(
  "Check out this amazing new feature! It's going to change everything.",
  "Tyler",
);

// text:        "(laughs) Check out this amazing new feature! <#0.3#> It's going to change everything."
// emotion:     "happy"  (detected from "amazing")
// voiceModify: { pitch: 5, intensity: 60, timbre: 10 }
// speed:       1.1

const result = await fal.subscribe("fal-ai/minimax/speech-02-hd", {
  input: {
    text,
    voice_setting: { voice_id: characterVoiceId, speed, emotion },
    voice_modify: voiceModify,
    audio_setting: { sample_rate: "44100", bitrate: "128000", format: "mp3" },
    language_boost: "English",
    output_format: "url",
  },
});
```

## Three Expression Layers

| Layer | Mechanism | Controlled By |
|-------|-----------|---------------|
| **Emotion** | `voice_setting.emotion` API param | Script keyword analysis → one of 7 enums |
| **Interjections** | Inline `(laughs)` etc. in text | Character personality + content keyword triggers |
| **Pacing** | `<#0.5#>` pause markers between sentences | Character profile `pauseDuration` |

## How Emotion Detection Works

1. Script is scanned for keywords mapped to each of the 7 emotions
2. Emotion with the most keyword hits wins
3. If no keywords match, falls back to the character's `defaultEmotion`
4. Override anytime: `prepareScript(script, "Tyler", "sad")`

## How Interjections Are Inserted

1. Each sentence is checked against keyword triggers (e.g., "haha" → `(laughs)`)
2. Only interjections the character "prefers" are used (or strong first-match)
3. Max insertions capped by character frequency: low=1, medium=2, high=3
4. Interjections are placed before the triggering sentence

## Adding a New Character

Two options:

**Option A — Static (in code):** Add to the `CHARACTERS` map in `prepare-script.ts`:
```typescript
newcharacter: {
  name: "NewCharacter",
  defaultEmotion: "happy",
  interjectionStyle: { preferred: ["(laughs)"], frequency: "medium" },
  pacing: { pauseDuration: 0.5, speed: 1.0 },
  voiceModify: { pitch: 0, intensity: 0, timbre: 0 },
},
```

**Option B — Runtime (from conversation agent):**
```typescript
import { registerCharacter } from "./prepare-script";

registerCharacter({
  name: "NewCharacter",
  defaultEmotion: "happy",
  interjectionStyle: { preferred: ["(laughs)"], frequency: "medium" },
  pacing: { pauseDuration: 0.5, speed: 1.0 },
  voiceModify: { pitch: 0, intensity: 0, timbre: 0 },
});
```

For tuning guidelines, see [characters.md](references/characters.md#voice-modify-guidelines).

## API Constraints

Only these values work with Minimax — using anything else causes silent failures:

- **Emotions:** `happy | sad | angry | fearful | disgusted | surprised | neutral`
- **Interjections:** `(laughs) (sighs) (coughs) (clears throat) (gasps) (sniffs) (groans) (yawns)`
- **Pauses:** `<#0.01#>` to `<#99.99#>`
- **voice_modify:** each param -100 to 100

Full API reference: [api-constraints.md](references/api-constraints.md)

## Available Functions

| Function | Purpose |
|----------|---------|
| `prepareScript(script, name, emotionOverride?)` | Main entry — returns tagged text + emotion + voiceModify + speed |
| `getCharacter(name)` | Inspect a character's full profile |
| `listCharacters()` | Get all registered character names |
| `registerCharacter(profile)` | Add a character at runtime |

## Character Profiles

20 pre-built characters organized by personality type (energetic, warm, calm, professional, balanced). Full table: [characters.md](references/characters.md)
