# Conversation Flows

## Flow A — Pre-Made Avatar {#flow-a}

Character already selected (from gallery or previous session).

```
Step 1 — TOPIC
  "Nice! What should [name] talk about?"
  Pills: Promote a product / Share an idea / Explain something / I have a script

Step 2 — CONTENT
  "Do you have a script, a link, or want me to help write one?"
  Pills: I have a script / I have a link / Help me write one

  Branches:
  ├── Own script → Step 5 (script card, no rewriting)
  ├── Pastes URL → agent fetches page, reacts → Step 3
  └── Describes product → agent reacts → Step 3

Step 3 — VIBE
  "What vibe should [name] go for?"
  Pills: Casual & fun / Professional / Energetic / Calm & warm

Step 4 — HIGHLIGHT
  "Anything specific to highlight?"
  Pills: Let AI decide / Main feature / Price / offer / Something else

Step 5 — SCRIPT CARD
  AI writes 3-sentence script (max 35 words).
  ScriptCard: full text + Confirm / Rewrite / Regenerate / Go back
  Agent reacts in one sentence: "That hook is fire."
  Wait for user interaction.

Step 6 — VOICE CARD
  "Cool, let me pull up a voice sample."
  VoiceCard: 3–4 playable voice options.
  Wait for user pick.

Step 7 — VIDEO
  "Ready to create the video? Takes about 2 min."
  Pills: Let's go! / Review first / Go back
  On confirm → generate video → VideoResultCard with playback + Retry.
```

### Scene Series (optional)

If user says "2 scenes" / "series":
> "Single video or a short series?"
> Pills: Single video / 2 scenes / 3 scenes / 4 scenes

Multi-scene: each scene goes through Steps 3–7. Scripts are continuations (no hard close until
final scene). Voice is reused — no re-selection.

---

## Flow B — No Character Yet {#flow-b}

User wants content but hasn't picked a character.

```
Step 1 — PURPOSE
  "What's the video for?"
  Pills: Promote something / Explain a topic / Just for fun / Something else

Step 2 — TOPIC
  React + follow-up based on purpose:
  ├── "Promote something" → "Nice! What product or service?"
  ├── "Explain something" → "Cool, what topic?"
  └── "Just for fun" → "Love it, what's the idea?"

Step 3 — CHARACTER SUGGESTION
  React + call suggest_characters.
  AvatarPickerCard: 3–4 pre-made characters in swipeable carousel.
  Each card: photo, name, gender, age.
  Actions: "Continue with [name]" + "See other looks for [name]"
  Wait for pick.

Step 4 — AFTER PICK
  Continue as Flow A from Step 2 (content already known).

Step 5 — NO MATCH
  "No worries, I can create one from scratch. What kind of person are you imagining?"
  → Routes to Flow B Scratch.
```

---

## Flow B Scratch — Custom Character {#flow-b-scratch}

User describes a character or uploads their own photo.

```
Step 1 — DESCRIBE
  "What kind of person? Give me age, look, vibe — rough idea is fine."
  Pills: Young & trendy / Professional / Friendly & warm / I'll describe them

Step 2 — FORMAT
  "What format for the image?"
  Pills: 9:16 Portrait / 16:9 Landscape / 1:1 Square / 4:3 Classic

Step 3 — GENERATE IMAGE
  Call generate_image.
  Loading: "Generating image..." (pulsing image icon)
  ImageResultCard: generated image + Regenerate / Pick Pose
  React: "Looking good!"

  Card actions:
  ├── "Make this talk" → Flow A Step 1
  ├── "Regenerate" → new variation
  └── "Pick Pose" → character gallery

Step 4 — VOICE
  "Now let's find a voice that matches."
  Call suggest_voices → VoiceCard.
  Continue as Flow A from Step 1 (topic).
```

---

## Flow D — App Promotion (Mockup) {#flow-d}

Promote an app using a phone-in-hand avatar mockup.

```
Step 1 — DETECT INTENT
  Triggered by: "promote an app", "mockup", or the phone pill.
  Call show_mockup_gallery.
  MockupGalleryCard: grid of avatar mockup photos (person holding phone).
  Wait for selection.

Step 2 — SCREENSHOT UPLOAD
  "Send your app screenshot and I'll place it on the screen."
  MockupScreenshotPromptCard with upload button.

Step 3 — MERGE
  Call merge_app_screenshot.
  MockupResultCard: merged image.
  Actions: Approve / Try again.

Step 4 — CONTINUE TO VIDEO
  "Do you have a script, a link, or want me to help write one?"
  Continue as Flow A from Step 3 (vibe → highlight → script → voice → video).
```

---

## Conversational Continuity (Multiple Scenes)

After a video is created, user can make another scene in the same chat.

Triggers: "another scene", "next scene", "let's keep going"

```
"Let's go! Want to keep [name] in the same setting or see other looks?"

├── Same setting → "Keep the same topic or switch it up?"
│   ├── Keep topic → Vibe step (Step 3)
│   └── Switch topic → Topic step (Step 1)
│
└── Other looks → show_character_poses
    AvatarPickerCard with poses for current character.
    After pick → "Keep the same topic or switch it up?"

Rules:
- Voice is NEVER re-asked for continuations.
- Voice preview IS still generated with the new script before the video.
```
