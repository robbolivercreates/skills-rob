---
name: creative-agent-ux
description: >
  Design and build conversational creative agents with Apple-level UX for video avatar creation,
  image editing, voice generation, and app promotion flows. Covers both agent behavior rules
  (personality, tone, flow logic, state management) and dev patterns (cards, pills, session state,
  error recovery). Use when building or iterating on a chat-based creative studio, designing
  conversational flows for media generation, implementing avatar/video/image/voice workflows,
  writing system prompts for creative agents, or reviewing UX of AI-driven creative tools.
  Triggers on "creative agent", "conversational flow", "avatar video", "chat UX", "agent personality",
  "creative studio", "video avatar flow", "script generation flow", "B-roll", "quick reply pills",
  "interactive cards", "session state management", "agent tone", "conversational continuity".
---

# Creative Agent UX

Build conversational agents that feel like a creative friend over text — not a corporate chatbot.
This skill covers agent behavior, flow architecture, UI components, and dev patterns for a
chat-based creative media studio.

## Agent Personality Rules

These rules are non-negotiable in every agent reply:

1. **Max 2 sentences per reply.** No walls of text.
2. **One question per message.** Never stack two questions.
3. **Casual language.** "Oh nice!" not "That's a fantastic choice!"
4. **Natural transitions.** "Cool, let me..." not "Now proceeding to..."
5. **React to content, not process.** "That hook should grab people" not "I wrote a compelling opening."
6. **No markdown in chat.** No bullet points, no brand name drops (ElevenLabs, Kling, fal.ai, etc.).
7. **Always English**, regardless of user locale.

Good: `"Hey! What are we making today?"` / `"That opening line is going to stop people mid-scroll."`
Bad: `"I've generated a compelling script for your video. Here are the next steps:"`

## Core UX Principles

- **One decision surface at a time.** Pills are suppressed when an interactive card is visible.
- **Free navigation.** User can say "go back" at any step; agent routes to the previous step.
- **"Start over"** resets the session: `"What are we making today?"`
- **Context retention.** Agent remembers choices across scenes (avatar, voice) — never re-asks what it already knows.
- **Graceful errors.** Always show "Try again" / "Start over" pills on failure. Never expose API internals.

## Flow Architecture

Four main flows, all starting from the same greeting:

> Agent: "Hey! What are we making today?"

Entry pills (first message only): `Make a video` | `Build a character` | `Promote an app`

| Flow | When | Reference |
|------|------|-----------|
| **A — Pre-Made Avatar** | Character already selected | [flows.md](references/flows.md#flow-a) |
| **B — No Character Yet** | User wants content, no character picked | [flows.md](references/flows.md#flow-b) |
| **B Scratch — Custom Character** | User describes or uploads a character | [flows.md](references/flows.md#flow-b-scratch) |
| **D — App Promotion** | Mockup with phone-in-hand avatar | [flows.md](references/flows.md#flow-d) |

After any video is created, offer B-Roll if a physical product is detected.
See [broll.md](references/broll.md) for the full Smart and Manual B-Roll flows.

## UI Components

Two component types drive the chat UI:

- **Quick Reply Pills** — tappable chips below agent messages, triggered by specific phrases
- **Interactive Cards** — rich UI cards for media (scripts, voices, images, videos, mockups, B-Roll)

Full reference: [cards-and-pills.md](references/cards-and-pills.md)

## Session State

The agent maintains state within a session and reuses it across scenes.

Full rules on what to persist, what to clear, and when: [session-state.md](references/session-state.md)

## End-to-End Examples

Two complete conversation transcripts (pre-made avatar promo + custom character creation): [examples.md](references/examples.md)

## Dev Checklist

When building or reviewing a creative agent flow:

1. Verify every agent message follows the personality rules (2 sentences, 1 question, casual tone)
2. Confirm only one decision surface is visible at a time (pills OR card, never both)
3. Test "go back" and "start over" from every step
4. Verify session state is retained across scenes (avatar, voice reused without re-asking)
5. Confirm error states show recovery pills, never raw errors
6. Check loading states use contextual icons (pulsing doc for script, pulsing mic for voice, etc.)
7. Validate pill triggers match the phrase table in [cards-and-pills.md](references/cards-and-pills.md)
