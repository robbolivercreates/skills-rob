# Character Profiles Reference

Quick lookup of all character settings. Source of truth is `scripts/prepare-script.ts`.

## Profile Schema

To add a new character, define these fields:

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Display name |
| `defaultEmotion` | Emotion | Fallback when script has no strong keywords |
| `interjectionStyle.preferred` | Interjection[] | Which interjections this character uses |
| `interjectionStyle.frequency` | "low" \| "medium" \| "high" | Max insertions: low=1, medium=2, high=3 |
| `pacing.pauseDuration` | number | Seconds between sentences (0.01–99.99) |
| `pacing.speed` | number | Speech speed (0.5–2.0) |
| `voiceModify.pitch` | number | -100 to 100 |
| `voiceModify.intensity` | number | -100 to 100 |
| `voiceModify.timbre` | number | -100 to 100 |

## All Characters

### Energetic / Upbeat

| Name | Emotion | Interjections | Freq | Pause | Speed | Pitch | Intensity | Timbre |
|------|---------|---------------|------|-------|-------|-------|-----------|--------|
| Tyler | happy | (laughs) | high | 0.3 | 1.1 | 5 | 60 | 10 |
| Emily | happy | (laughs), (gasps) | high | 0.2 | 1.2 | 20 | 45 | 10 |
| Ethan | happy | (laughs), (gasps) | high | 0.3 | 1.15 | 10 | 50 | 15 |
| Lily | happy | (laughs), (gasps) | high | 0.3 | 1.1 | 25 | 35 | 15 |

### Warm / Friendly

| Name | Emotion | Interjections | Freq | Pause | Speed | Pitch | Intensity | Timbre |
|------|---------|---------------|------|-------|-------|-------|-----------|--------|
| Maya | happy | (laughs), (gasps) | medium | 0.5 | 1.0 | 10 | 20 | 0 |
| Emma | happy | (laughs), (sighs) | medium | 0.4 | 1.05 | 15 | 25 | 10 |
| Tom | happy | (laughs), (clears throat) | medium | 0.4 | 1.05 | -5 | 20 | -10 |
| Olivia | happy | (laughs), (sighs) | medium | 0.5 | 1.0 | 15 | 20 | 10 |
| Jack | happy | (laughs) | medium | 0.4 | 1.1 | -10 | 40 | -5 |

### Calm / Measured

| Name | Emotion | Interjections | Freq | Pause | Speed | Pitch | Intensity | Timbre |
|------|---------|---------------|------|-------|-------|-------|-----------|--------|
| Charlotte | neutral | (sighs), (clears throat) | low | 0.8 | 0.9 | -10 | -30 | -5 |
| Fatima | neutral | (sighs), (clears throat) | low | 0.7 | 0.9 | 5 | -15 | 0 |
| Grace | neutral | (sighs), (clears throat) | low | 0.7 | 0.9 | 5 | -20 | 5 |
| Sophie | neutral | (sighs), (sniffs) | medium | 0.6 | 0.95 | 10 | -10 | 5 |

### Professional / Authoritative

| Name | Emotion | Interjections | Freq | Pause | Speed | Pitch | Intensity | Timbre |
|------|---------|---------------|------|-------|-------|-------|-----------|--------|
| Marcus | neutral | (clears throat) | low | 0.6 | 0.95 | -20 | 30 | -15 |
| James | neutral | (clears throat) | low | 0.5 | 1.0 | -15 | 0 | -10 |
| William | neutral | (clears throat) | low | 0.6 | 0.9 | -25 | 10 | -15 |
| Anna | neutral | (clears throat), (sighs) | low | 0.5 | 1.0 | 0 | 5 | 0 |

### Balanced / Versatile

| Name | Emotion | Interjections | Freq | Pause | Speed | Pitch | Intensity | Timbre |
|------|---------|---------------|------|-------|-------|-------|-----------|--------|
| Jordan | neutral | (clears throat) | low | 0.5 | 1.0 | 0 | 0 | 0 |
| Amir | neutral | (clears throat), (sighs) | low | 0.6 | 0.95 | -5 | 10 | -10 |
| Connor | neutral | (clears throat), (groans) | low | 0.4 | 1.05 | -10 | 15 | -5 |

## Adding a New Character

1. Define the profile in `scripts/prepare-script.ts` in the `CHARACTERS` map
2. Or call `registerCharacter()` at runtime from your backend
3. Choose values that create contrast with existing characters

### Voice Modify Guidelines

| Effect | Pitch | Intensity | Timbre |
|--------|-------|-----------|--------|
| Deep & authoritative | -15 to -25 | 10 to 30 | -10 to -15 |
| Bright & energetic | 10 to 25 | 35 to 60 | 10 to 15 |
| Warm & calm | -10 to 10 | -30 to -10 | -5 to 5 |
| Neutral baseline | 0 | 0 | 0 |
