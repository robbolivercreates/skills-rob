---
name: prompt-security
description: Enforce prompt protection and API key security in Next.js AI applications. Use when creating new AI tool endpoints, adding prompt templates, reviewing code for prompt exposure, auditing API key handling, or planning migration from BYOK to server-managed keys. Triggers on "add new tool", "create endpoint", "prompt security", "API key security", "BYOK migration", "protect prompts", "audit security", or when any new file is created in app/api/ or app/lib/toolHandlers/.
---

# Prompt Security for Next.js AI Apps

## Architecture Rule

All AI prompts, templates, and system instructions MUST remain server-side only. Never expose prompt text to the browser.

## Secure File Placement

```
app/api/          ← SERVER-SIDE ONLY (prompts go here)
├── tool-name/
│   ├── templates.ts   ← prompt builders
│   └── route.ts       ← endpoint (uses templates)
app/lib/
├── systemPrompt.ts    ← system instruction (imported ONLY by api/chat/route.ts)
├── toolRouter.ts      ← marker detection (server-side)
└── toolHandlers/      ← handlers that call /api/ endpoints
app/components/        ← CLIENT-SIDE (never import templates here)
app/page.tsx           ← CLIENT-SIDE (never import templates here)
```

## Checklist for New Tools

When adding a new AI tool or endpoint:

1. Create `app/api/{tool}/templates.ts` for all prompt logic
2. Create `app/api/{tool}/route.ts` that imports templates and calls the AI model
3. Create `app/lib/toolHandlers/{tool}Handler.ts` that calls the endpoint via `fetch()`
4. Verify: `templates.ts` is NEVER imported by any file outside `app/api/`
5. Verify: API response returns only generated content, never the prompt used
6. Verify: request body contains only parameters (style, tone, content), never assembled prompts

## Prohibited Patterns

```typescript
// NEVER: Import templates in client code
import { buildPrompt } from "../api/tool/templates"; // in a component

// NEVER: Send assembled prompts from client
fetch("/api/tool", { body: JSON.stringify({ prompt: fullPromptText }) });

// NEVER: Return prompts in API response
return NextResponse.json({ result, promptUsed: prompt }); // leaks prompt

// NEVER: Log prompts to client-visible output
console.log("Prompt:", prompt); // visible in Vercel function logs
```

## Allowed Patterns

```typescript
// OK: Client sends parameters only
fetch("/api/carousel/script", {
  body: JSON.stringify({ apiKey, style: "Cinematic", tone: "Super Viral", numSlides: 5 })
});

// OK: Server builds prompt internally
const prompt = buildScriptBasePrompt({ numSlides, style, tone, language });
const response = await ai.models.generateContent({ model, contents: prompt });

// OK: Server returns only the result
return NextResponse.json({ success: true, script: parsedScript, visualTheme });
```

## API Key Security

Current model: BYOK (user provides key, stored in localStorage, sent in request body).

Future migration plan: server-managed keys with authentication. See [references/byok-migration.md](references/byok-migration.md) for the full migration guide covering:
- Phase 1: Environment variable fallback
- Phase 2: Auth layer (session-based key retrieval)
- Phase 3: Credit system
- Complete list of files to modify

## Quick Audit

Run this mental checklist on any PR or new code:

1. Does any file in `app/components/` or `app/page.tsx` import from `app/api/`? **Block it.**
2. Does any `fetch()` call in client code send a `prompt` field? **Block it.**
3. Does any API route return prompt text in its response? **Block it.**
4. Does a new `templates.ts` file exist outside `app/api/`? **Move it.**
5. Are API keys hardcoded in any file? **Use env vars or BYOK pattern.**
