# Cards & Quick Reply Pills

## Quick Reply Pills

Pills are tappable chips shown below agent messages. The UI auto-detects specific agent phrases
and injects the corresponding pills.

**Design rule:** Pills are suppressed when an interactive card is already visible. Only one
decision surface at a time.

### Pill Trigger Table

| Agent Phrase Contains | Pills |
|-----------------------|-------|
| "What's the video for?" | Promote something / Explain a topic / Just for fun / Something else |
| "What should [name] talk about?" | Promote a product / Share an idea / Explain something / I have a script |
| "Do you have a script, a link, or want me to help write one?" | I have a script / I have a link / Help me write one |
| "What kind of person are you imagining?" | Young & trendy / Professional / Friendly & warm / I'll describe them |
| "What vibe should [name] go for?" | Casual & fun / Professional / Energetic / Calm & warm |
| "Anything specific to highlight?" | Let AI decide / Main feature / Price / offer / Something else |
| "Single video or a short series?" | Single video / 2 scenes / 3 scenes / 4 scenes |
| "Keep the same topic or switch it up?" | Keep same topic / Switch it up |
| "Ready to create the video?" | Let's go! / Review first / Go back |
| "What format" / "aspect ratio" | 9:16 Portrait / 16:9 Landscape / 1:1 Square / 4:3 Classic |
| "suggest the best spots" or "do it yourself" | Smart B-roll / I'll do it myself / Not now |
| "send me a photo of your product" | Upload photo / Skip — AI generates |
| Error / timeout messages | Try again / Start over |

### Entry Pills (first message only)

Shown once on chat open, below the greeting:

| Pill | Sends |
|------|-------|
| Make a video | "I want to make a video" |
| Build a character | "I want to build a character from scratch" |
| Promote an app | "I want to promote an app using a mockup" |

---

## Interactive Cards

Rich UI components that appear inline in the chat for media interactions.

| Card Type | When | Key Actions |
|-----------|------|-------------|
| `image-result` | After AI generates/selects character image | Make Avatar / Regenerate / Pick Pose |
| `avatar-picker` | Agent suggests characters or shows poses | Continue with [name] / See other looks |
| `script` | After AI writes the script | Confirm / Rewrite (persuasive) / Regenerate / Go Back |
| `voice` | After script confirmed | Select voice / Go back / Retry |
| `video-result` | After video generated | Retry |
| `mockup-gallery` | App promo: show character mockups | Select mockup |
| `mockup-screenshot-prompt` | App promo: request screenshot | Upload screenshot |
| `mockup-result` | After screenshot merged | Approve / Try again |
| `broll-offer` | After video, if physical product detected | Start B-roll / Decline |
| `broll-suggestion` | Smart B-roll: AI-identified moments | Select moments + format / Confirm / Skip |
| `broll-upload` | Manual B-roll: upload product photo | Upload photo |
| `broll-photo-review` | After product photo uploaded | Approve / Enhance |
| `broll-style-picker` | User wants to enhance product photo | 6 styles: In Action / Studio Float / Bold Color / Outdoor / Ultra Clean / Custom |
| `broll-enhanced-result` | After photo AI-enhanced | Approve / Retry / Different style |
| `broll-motion` | Pick camera motion for clips | Zoom In / Zoom Out / Pan / Custom |
| `broll-count` | Manual flow: how many clips | 1 / 2 / 3 / 4 |
| `broll-result` | Each generated product clip | Retry |
| `broll-plan-review` | Smart flow: plan before generating | Generate all / Edit / Start over |
| `timeline-player` | Smart flow: final video + overlays | Approve / Start over |

---

## Loading States

Contextual loading messages with animated icons:

| Context | Icon | Message |
|---------|------|---------|
| General | Spinning circle | "Thinking..." |
| Script | Pulsing document | "Writing your script..." |
| Image | Pulsing image | "Generating image..." |
| Voice | Pulsing mic | "Generating voice preview..." |
| Video | Pulsing video | "Generating your video..." |
| Web fetch | Spinning globe | "Reading the page..." |

For videos, add secondary hint:
> "Feel free to browse around — your video will be ready when you come back."
