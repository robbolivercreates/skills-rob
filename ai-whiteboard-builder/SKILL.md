---
name: ai-whiteboard-builder
description: Build AI-powered whiteboard/diagramming SaaS products based on Excalidraw (open-source) with Gemini 3.1 Flash-Lite integration. Covers full product lifecycle — forking Excalidraw, embedding as React library, integrating AI features (text-to-diagram, mind maps, auto-layout, image-to-diagram, wireframe-to-code), freemium monetization strategy with AI credits, BYOK support, and real-time collaboration. Use when building an AI whiteboard product, forking Excalidraw for a SaaS, adding AI to a canvas/diagramming tool, implementing text-to-diagram features, designing freemium pricing for AI tools, or asking about Excalidraw architecture and APIs. Triggers on "AI whiteboard", "Excalidraw fork", "text-to-diagram", "AI canvas", "whiteboard SaaS", "AI mind map builder", "diagramming AI", "Excalidraw AI", "whiteboard monetization", "canvas AI features".
---

# AI Whiteboard Builder

Build a freemium AI-powered whiteboard SaaS on top of Excalidraw with Gemini 3.1 Flash-Lite as the AI engine.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Canvas** | Excalidraw (`@excalidraw/excalidraw` npm) |
| **Framework** | Next.js 14+ (App Router, `"use client"`, dynamic import with `ssr: false`) |
| **AI Engine** | Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite-preview`) |
| **Auth** | Supabase Auth or Clerk |
| **Database** | Supabase (Postgres) for projects, credits, users |
| **Storage** | Supabase Storage or S3 for scene files |
| **Collaboration** | Socket.IO (WebSocket) — Excalidraw's built-in pattern |
| **Payments** | Stripe (subscriptions + credit packs) |
| **Deploy** | Vercel (frontend) + Railway/Fly.io (WebSocket server) |

## Project Scaffold

```
my-ai-whiteboard/
├── app/
│   ├── (auth)/login/page.tsx
│   ├── (auth)/signup/page.tsx
│   ├── (dashboard)/
│   │   ├── page.tsx              # Project list
│   │   └── [projectId]/page.tsx  # Whiteboard editor
│   ├── api/
│   │   ├── ai/generate/route.ts  # AI proxy (hides API key)
│   │   ├── ai/summarize/route.ts
│   │   ├── credits/route.ts      # Credit check/deduct
│   │   └── projects/route.ts     # CRUD projects
│   └── layout.tsx
├── components/
│   ├── WhiteboardEditor.tsx       # Excalidraw wrapper
│   ├── AIToolbar.tsx              # AI feature buttons
│   ├── CreditBadge.tsx            # Remaining credits
│   └── UpgradeModal.tsx           # Paywall
├── lib/
│   ├── ai/gemini.ts              # Gemini client + prompts
│   ├── ai/schemas.ts             # JSON schemas for structured output
│   ├── ai/layout.ts              # Layout algorithms (mindmap, tree)
│   ├── excalidraw/helpers.ts     # Element creation utilities
│   ├── credits.ts                # Credit management
│   └── supabase.ts               # DB client
└── package.json
```

## Core Workflow

### 1. Embed Excalidraw

```tsx
// components/WhiteboardEditor.tsx
"use client";
import dynamic from "next/dynamic";
import { useState } from "react";

const Excalidraw = dynamic(
  () => import("@excalidraw/excalidraw").then((m) => m.Excalidraw),
  { ssr: false }
);

export function WhiteboardEditor({ initialData, onSave }) {
  const [api, setApi] = useState(null);

  return (
    <div style={{ width: "100vw", height: "100vh" }}>
      <Excalidraw
        excalidrawAPI={setApi}
        initialData={initialData}
        onChange={(elements, appState, files) => {
          onSave({ elements, appState, files });
        }}
      />
      {api && <AIToolbar excalidrawAPI={api} />}
    </div>
  );
}
```

### 2. AI Proxy Route (Protect API Key)

```typescript
// app/api/ai/generate/route.ts
import { GoogleGenerativeAI } from "@google/generative-ai";
import { checkCredits, deductCredit } from "@/lib/credits";

const genAI = new GoogleGenerativeAI(process.env.GEMINI_API_KEY!);

export async function POST(req: Request) {
  const { userId, prompt, feature } = await req.json();

  // Check credits
  const hasCredits = await checkCredits(userId, feature);
  if (!hasCredits) {
    return Response.json({ error: "NO_CREDITS" }, { status: 402 });
  }

  const model = genAI.getGenerativeModel({
    model: "gemini-3.1-flash-lite-preview",
    generationConfig: {
      responseMimeType: "application/json",
      temperature: 0.2, // Low for diagrams, adjust per feature
    },
  });

  const result = await model.generateContent(prompt);
  await deductCredit(userId, feature);

  return Response.json({ elements: JSON.parse(result.response.text()) });
}
```

### 3. Inject AI Elements into Canvas

```typescript
// After receiving AI-generated elements:
const aiElements = await generateDiagram(userPrompt);
const excalidrawElements = mapToExcalidraw(aiElements);

excalidrawAPI.updateScene({
  elements: [...excalidrawAPI.getSceneElements(), ...excalidrawElements],
  commitToHistory: true, // Enable undo
});

excalidrawAPI.scrollToContent(excalidrawElements);
```

### 4. Credit System

```sql
-- Supabase schema
create table credits (
  user_id uuid references auth.users primary key,
  plan text default 'free',
  credits_remaining int default 0,
  credits_reset_at timestamptz,
  byok_key text -- encrypted, for BYOK users
);

create table credit_usage (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users,
  feature text, -- 'text-to-diagram', 'mindmap', etc.
  tokens_used int,
  created_at timestamptz default now()
);
```

## AI Features — Implementation Priority

### Phase 1 (MVP) — Ship in 2-3 weeks
1. **Text-to-diagram**: User types description, AI returns flowchart elements
2. **Natural language to mind map**: Single topic expands into hierarchical tree
3. **AI summarization**: Summarize everything on the board into text

### Phase 2 — Weeks 4-6
4. **Smart auto-layout**: Reorganize messy canvases into clean layouts
5. **Image/sketch to diagram**: Upload photo, get editable diagram
6. **AI brainstorming**: Expand a sticky note into related ideas

### Phase 3 — Weeks 7-10
7. **Wireframe-to-code**: Draw UI, get HTML/React code
8. **Diagram-to-documentation**: Export board as structured doc
9. **Public API**: Let developers integrate via REST

For detailed implementation of each feature, see [references/ai-features.md](references/ai-features.md).

## Monetization — Freemium Model

| Tier | Price | AI Credits | What's Included |
|------|-------|------------|-----------------|
| **Free** | $0 | 0 | Full whiteboard, export, local save, unlimited canvas |
| **Starter** | $8/mo | 200/mo | AI features, cloud storage, 5 projects |
| **Pro** | $16/mo | 1,000/mo | All AI, real-time collab, unlimited projects, API |
| **Team** | $24/user/mo | 3,000/mo | Workspace, admin, SSO, priority support |
| **BYOK** | +$3/mo | Unlimited | Bring your own Gemini/OpenAI key |

For competitive analysis and pricing rationale, see [references/monetization.md](references/monetization.md).

## Key Architecture Decisions

### Why Gemini 3.1 Flash-Lite
- **Speed**: 232-363 tokens/sec output (2.5x faster than Flash 2.5)
- **Cost**: $0.25 input / $1.50 output per 1M tokens (1/8th of Pro)
- **Multimodal**: Accept images, PDFs, video as input (image-to-diagram)
- **Structured output**: ~97% JSON compliance (critical for element schemas)
- **Context caching**: Drop input cost to $0.025/1M (10x cheaper)
- **Session cost**: ~$0.40 per user session with caching

For full API patterns and cost calculations, see [references/gemini-integration.md](references/gemini-integration.md).

### TTFT Latency Mitigation
Flash-Lite TTFT is 6.7-8.4s (high). Mitigate with:
1. Streaming — render tokens as they arrive
2. Context caching — cache whiteboard state
3. Thinking mode OFF for simple operations
4. Optimistic UI — show "generating..." immediately
5. Keep active context under 128K tokens

### Why Excalidraw (Not tldraw or Custom)
- MIT licensed, free to fork commercially
- Production-ready npm package with full API
- JSON data format — easy to serialize, version, cache
- Built-in collaboration via Socket.IO
- Two-layer Canvas architecture handles large scenes
- Active ecosystem: Obsidian, Notion, VSCode integrations
- Excalidraw+ proves the freemium model works at $6/user/mo

For Excalidraw API reference, see [references/excalidraw-architecture.md](references/excalidraw-architecture.md).

## Growth Strategy

1. **Viral AI demo**: Launch with a compelling "text-to-diagram" demo page (like tldraw's Make Real)
2. **Free whiteboard**: Compete with Excalidraw on the free tier — full-featured, no limits
3. **AI paywall**: Free users see AI buttons but hit credit wall after trial
4. **Developer community**: Open-source the whiteboard core, monetize AI + collab
5. **Content marketing**: "AI-generated flowcharts" SEO, YouTube demos, Product Hunt launch
6. **BYOK for developers**: Capture technical users who want unlimited AI with their own keys

## References

- **[Excalidraw Architecture](references/excalidraw-architecture.md)** — Tech stack, embedding, API, data format, collaboration
- **[Gemini Integration](references/gemini-integration.md)** — Model capabilities, pricing, API patterns, caching, cost estimation
- **[Monetization](references/monetization.md)** — Competitive landscape, pricing models, market analysis
- **[AI Features](references/ai-features.md)** — Implementation details for each AI feature with code examples
