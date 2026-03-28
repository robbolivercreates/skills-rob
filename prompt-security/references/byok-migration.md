# BYOK to Server-Managed Key Migration Guide

## Current State: BYOK (Bring Your Own Key)

The user provides their own API key via the Settings modal. The key is stored in localStorage (Zustand persist) and sent in every API request body:

```typescript
// Client sends key in every request
fetch("/api/chat", {
  body: JSON.stringify({ apiKey: geminiApiKey, messages, ... })
});

// Server uses it directly
const { apiKey } = await req.json();
const ai = new GoogleGenAI({ apiKey });
```

### BYOK Risks
- API key travels over the network on every request (HTTPS protects it in transit)
- Key is visible in Chrome DevTools Network tab (request payload)
- Key is stored in browser localStorage (accessible via console)
- If user shares their browser session, key is exposed

## Migration Plan: Server-Managed Keys

### Phase 1: Environment Variable Fallback
Add `process.env.GEMINI_API_KEY` as fallback when no user key is provided:

```typescript
// In every API route
const effectiveKey = apiKey || process.env.GEMINI_API_KEY;
```

Set in Vercel: `vercel env add GEMINI_API_KEY`

### Phase 2: Authentication Layer
Add user authentication so the server knows WHO is making requests:

1. Add auth provider (NextAuth.js, Clerk, or Supabase Auth)
2. Create user sessions with JWT tokens
3. Store API keys server-side per user (encrypted in database)
4. Client sends auth token, server retrieves the key

```typescript
// Client: sends auth token only
fetch("/api/chat", {
  headers: { Authorization: `Bearer ${session.token}` },
  body: JSON.stringify({ messages })  // No apiKey!
});

// Server: retrieves key from database
const user = await verifyToken(req.headers.authorization);
const apiKey = await db.getApiKey(user.id);
```

### Phase 3: Credit System (Optional)
Like PicElevate's model:
- Server owns the API key
- Users purchase credits
- Each generation deducts credits
- BYOK users bypass credits

### Files to Modify During Migration

All API route files that receive `apiKey` from request body:
- `app/api/chat/route.ts`
- `app/api/carousel/script/route.ts`
- `app/api/carousel/images/route.ts`
- `app/api/carousel/edit-region/route.ts`
- `app/api/carousel/caption/route.ts`
- `app/api/thumbnail/concepts/route.ts`
- `app/api/thumbnail/director/route.ts`
- `app/api/thumbnail/generate/route.ts`
- `app/api/portrait/generate/route.ts`
- `app/api/product/generate/route.ts`
- `app/api/product/analyze/route.ts`
- `app/api/ad/generate/route.ts`
- `app/api/motion/generate/route.ts`
- `app/api/analyze-image/route.ts`

Client files that send apiKey:
- `app/page.tsx` (sendMessage, handleApproveScript, handleRegenSlide, handleEditSlide)
- `app/lib/toolHandlers/*.ts` (all handlers that make fetch calls)
- `app/store/useSettingsStore.ts` (remove geminiApiKey storage)
- `app/components/Sidebar.tsx` (remove API key settings modal)
