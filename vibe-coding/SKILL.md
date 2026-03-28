---
name: vibe-coding
description: Best practices and fast workflows for vibe coding — building apps across platforms (Web, macOS, iOS, Windows) using AI-assisted development. Optimized for UX designers and non-coders who use prompt engineering to generate code. Use when the user asks to build an app, create a project, scaffold a new application, wants vibe coding tips, asks about best practices for AI-assisted development, needs help choosing a tech stack, or wants to go from idea to working app fast. Triggers on "build me an app", "create a project", "vibe code", "scaffold", "new app", "best practices", "what stack should I use", "help me build", "quick prototype", "MVP".
---

# Vibe Coding

Fast workflow for building apps across platforms using AI-assisted development.

## Core Workflow: Idea → Ship

### Phase 1: Define (15-30 min)

1. **Write a mini-PRD** — 2 paragraphs minimum:
   - What the app does, who it's for, core features (3-5 max)
   - Platform target and any constraints

2. **Choose stack** — See [references/platforms.md](references/platforms.md) for platform-specific recommendations and decision matrix

3. **Sketch the UI** — Use Figma, paper, or describe screens in words. Include:
   - Screen names and navigation flow
   - Key components per screen
   - Primary user action per screen

### Phase 2: Scaffold (20 min)

1. **Generate project structure** — One prompt, include:
   - Platform + framework + version
   - Auth method
   - Data persistence
   - Folder structure pattern
   - See [references/prompting-patterns.md](references/prompting-patterns.md) → Scaffold Prompts

2. **Verify basics work** — Run the app, confirm:
   - App launches without errors
   - Navigation works
   - Auth flow works (if included)

3. **Set up Git immediately**:
   ```bash
   git init && git add . && git commit -m "init: scaffold"
   ```

### Phase 3: Build (iterative)

Build one feature at a time using **vertical slices** (data → logic → UI):

1. **One feature per prompt** — Never ask for the whole app at once
2. **Commit after every working feature** — `git commit -m "feat: feature-name"`
3. **Test each feature before moving to next**
4. **Reset context every 5-10 prompts** — Summarize completed work and current state

See [references/prompting-patterns.md](references/prompting-patterns.md) → Feature Prompts and UI/UX Prompts

### Phase 4: Polish & Debug

1. **Fix errors** with full context — paste complete error + stack trace
2. **If AI gets stuck after 3 attempts** — go back to last working commit, try different approach
3. See [references/troubleshooting.md](references/troubleshooting.md) for platform-specific errors and recovery

### Phase 5: Ship

- **Web**: Vercel (`npx vercel`) or Netlify
- **iOS**: TestFlight → App Store
- **macOS**: Developer ID signing or Mac App Store
- **Windows**: MSIX packaging or direct distribution

---

## Non-Negotiable Rules

1. **Spec first** — Write what you want before prompting
2. **One feature per prompt** — Small, focused requests
3. **Commit after every working change** — Your safety net
4. **Never accept code you can't explain** at a high level
5. **API keys in `.env`** — Never hardcode secrets
6. **Review auth, data, and payment code** — Even if you "Accept All" elsewhere
7. **Context reset every 5-10 prompts** — Prevents AI drift

---

## Quick Reference

| Need | Reference |
|------|-----------|
| Choose stack for platform | [references/platforms.md](references/platforms.md) |
| Write effective prompts | [references/prompting-patterns.md](references/prompting-patterns.md) |
| Fix errors / debug | [references/troubleshooting.md](references/troubleshooting.md) |
