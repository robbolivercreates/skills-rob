# Minimax speech-02-hd API Constraints

Quick reference for valid values. Use when extending the engine or debugging.

## Emotions (voice_setting.emotion)

Exactly one per API call. Cannot combine.

```
happy | sad | angry | fearful | disgusted | surprised | neutral
```

## Interjections (inline in text)

Only these 8 work. Anything else is spoken as literal text.

```
(laughs)  (sighs)  (coughs)  (clears throat)
(gasps)   (sniffs)  (groans)  (yawns)
```

Placement: before or after a sentence, never mid-word.
```
Good:  "(laughs) That's hilarious."
Good:  "That's hilarious. (laughs)"
Bad:   "That's (laughs) hilarious."
```

## Pause Markers (inline in text)

Format: `<#SECONDS#>` where SECONDS is 0.01–99.99.

```
Good:  "First sentence. <#0.5#> Second sentence."
Bad:   "First sentence. <#0.5> Second sentence."  (missing closing #)
Bad:   "First sentence. <#100#> Second."           (exceeds 99.99)
```

## Voice Modify (voice_modify object)

All values: integer, -100 to 100.

```typescript
{ pitch: number, intensity: number, timbre: number }
```

| Param | Effect at -100 | Effect at 0 | Effect at +100 |
|-------|----------------|-------------|----------------|
| pitch | Very deep | Natural | Very high |
| intensity | Very soft/breathy | Natural | Very strong/projected |
| timbre | Dark/muffled | Natural | Bright/crisp |

## Speed (voice_setting.speed)

Float, 0.5 to 2.0. Default 1.0.

## Audio Settings

```typescript
audio_setting: {
  sample_rate: "44100",  // or "16000", "22050", "32000"
  bitrate: "128000",     // or "64000", "96000", "192000", "256000", "320000"
  format: "mp3",         // or "wav", "ogg", "flac", "aac"
}
```

## Full API Call Shape

```typescript
const result = await fal.subscribe("fal-ai/minimax/speech-02-hd", {
  input: {
    text: "Tagged script with (interjections) and <#0.5#> pauses.",
    voice_setting: {
      voice_id: "voice-id-string",
      speed: 1.0,
      emotion: "happy",
    },
    voice_modify: { pitch: 10, intensity: 20, timbre: 0 },
    audio_setting: {
      sample_rate: "44100",
      bitrate: "128000",
      format: "mp3",
    },
    language_boost: "English",
    output_format: "url",
  },
});
```
