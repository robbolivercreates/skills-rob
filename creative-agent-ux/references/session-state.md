# Session State Management

## Persisted State

The agent stores these assets during a session and reuses them without re-asking:

| Key | Description |
|-----|-------------|
| `selectedAvatar` | Chosen character + pose/image |
| `image` | Active avatar image URL |
| `voice` | Selected voice ID + description |
| `script` | Last confirmed script text |
| `tone` | Chosen vibe |
| `video` | Generated video URL |
| `brollPhoto` | Uploaded product photo |
| `brollEnhancedPhoto` | AI-enhanced product photo |
| `brollClips` | Generated product clip URLs |
| `brollMoments` | AI-identified moments from script |
| `brollScenePlans` | Per-scene plan for Smart B-roll |
| `appScreenshot` | Uploaded app screenshot (Flow D) |
| `selectedMockup` | Chosen mockup template (Flow D) |

## State Clearing Rules

When starting a new scene in the same chat:

| Action | State |
|--------|-------|
| **Clear** | `script`, `video`, `voice` (for re-generation), all B-roll assets |
| **Keep** | `selectedAvatar`, `image` |

Key rules:
- Voice is **never re-asked** for scene continuations (reuse the same voice ID).
- Voice preview **is** regenerated with the new script.
- "Start over" clears **everything** and returns to the greeting.

## Error Recovery

| Scenario | Behavior |
|----------|----------|
| API error on generation | Show error text + "Try again" / "Start over" pills |
| Video generation failure | Offer "regenerate using same image, voice and script" |
| B-roll enhancement fails | "Couldn't enhance the photo. Try again." |
| Timeline generation fails | Error message + retry option |
| "Go back" at any step | Route to the previous step in the current flow |
| "Start over" | Full session reset → "What are we making today?" |
