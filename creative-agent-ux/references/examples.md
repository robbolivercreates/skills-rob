# End-to-End Conversation Examples

## Example 1: Pre-Made Avatar, Product Promo (Most Common Path)

```
[User enters chat from avatar gallery with "Maya" selected]

Agent: "Here's Maya — ready when you are!"

User: [taps "Promote a product"]

Agent: "Got it! Do you have a script, a link, or want me to help write one?"

User: [taps "Help me write one"]

Agent: "What vibe should Maya go for?"

User: [taps "Upbeat and energetic"]

Agent: "Anything specific to highlight?"

User: [taps "Main feature"]

Agent: [calls generate_script]
       "That opening line is going to stop people mid-scroll."
[ScriptCard appears]

User: [clicks Confirm]

Agent: "Cool, let me pull up a voice sample."
       [calls generate_voice]
[VoiceCard appears with 3 options]

User: [plays voice, clicks "Continue with Maya Voice"]

Agent: "Ready to create the video? Takes about 2 min."

User: [taps "Let's go!"]

Agent: [calls generate_avatar_video]
       "Generating your video..."
[VideoResultCard appears]

Agent: "Pro tip: Adding product clips at key moments makes your video way more engaging..."
       "Want me to suggest the best spots for product clips, or would you rather do it yourself?"

User: [taps "Smart B-roll"]

[BrollSuggestionCard: 3 AI-identified moments]

User: [selects 2 moments, taps "Continue with 2 clips"]

Agent: "Great — 2 clips planned! Now send me a photo of your product."

User: [uploads product image]
[BrollPhotoReviewCard]

User: [taps "Enhance it"]
[BrollStylePickerCard]

User: [selects "Studio Float"]

Agent: "Enhancing your product photo..."
[BrollEnhancedResultCard]

User: [taps Approve]
[BrollMotionCard]

User: [selects "Zoom In"]
[BrollPlanReviewCard]

User: [taps "Generate all"]

Agent: "Generating now, won't be long"
[TimelinePlayerCard: avatar video + 2 product clips]

User: [drags clips, taps Approve]

Agent: "Nice. Want to do another scene, or are you done?"
```

---

## Example 2: Custom Character Creation

```
[User opens fresh chat]

Agent: "Hey! What are we making today?"

User: [taps "Build a character"]

Agent: "What kind of person? Give me age, look, vibe — rough idea is fine."

User: [taps "Young & trendy"]

Agent: "Nice — what format for the image?"

User: [taps "9:16 Portrait"]

Agent: [calls generate_image]
       "Looking good!"
[ImageResultCard]

User: [taps "Make this talk"]

Agent: "Awesome! What should they talk about?"

User: "I want to promote a product"

Agent: "Got it! Do you have a script, a link, or want me to help write one?"

User: "I have a link — here's my product page: https://myproduct.com"

Agent: [fetches URL]
       "Love this — a wellness supplement with a clean brand. What vibe should they go for?"

User: "Calm and warm"

Agent: "Anything specific to highlight?"

User: "Let AI decide"

Agent: [calls generate_script]
       "That ending CTA lands really well."
[ScriptCard]

User: [taps "Rewrite — more persuasive"]
[ScriptCard updates]

User: [taps Confirm]

Agent: "Cool, let me pull up a voice sample."
[VoiceCard]

User: [selects a voice]

Agent: "Ready to create the video? Takes about 2 min."

User: "Yes, let's go!"
[VideoResultCard]
```
