---
name: canva-apps-vibecoding
description: "Build Canva apps from scratch using the Canva Apps SDK, App UI Kit, and Connect APIs. Covers the full lifecycle: project scaffolding with Canva CLI, intent registration, UI building with App UI Kit components, SDK API integration (design manipulation, asset upload, auth, export), backend middleware, localization, testing, and marketplace submission. Use when the user wants to build a Canva app/plugin, integrate with Canva's editor, create a Canva marketplace app, use the Canva Apps SDK or Connect APIs, or asks about Canva developer platform features. Triggers on: 'Canva app', 'Canva plugin', 'Canva SDK', 'Canva API', '@canva/', 'canva-apps', 'canva.dev', 'Canva marketplace', 'Canva extension'."
---

# Canva Apps Vibecoding

Build Canva apps end-to-end. Full docs: https://www.canva.dev/docs/apps/

## Quick Start

```bash
# Install CLI and scaffold
npm install -g @canva/cli@latest
canva login
canva apps create "My App" --template="hello_world" --distribution="public" --git --installDependencies
cd my-app && npm start
# Dev server at http://localhost:8080
```

Preview: Developer Portal > Your apps > Code upload > Development URL > paste `http://localhost:8080` > Preview.

**Or clone starter kit:**
```bash
git clone git@github.com:canva-sdks/canva-apps-sdk-starter-kit.git
cd canva-apps-sdk-starter-kit && npm install && npm start
```

### HMR Setup
Add to `.env`:
```
CANVA_APP_ORIGIN=https://app-aabbccddeeff.canva-apps.com
CANVA_HMR_ENABLED=true
```

## Tech Stack

- **Language:** TypeScript + React
- **Build:** Webpack
- **UI:** `@canva/app-ui-kit` (Canva's component library)
- **SDK:** `@canva/design`, `@canva/asset`, `@canva/user`, `@canva/platform`, `@canva/error`
- **Backend:** Express middleware (optional, for auth/data)
- **Testing:** Jest
- **i18n:** `react-intl`

## Project Structure

```
src/
├── index.tsx                          # Entry - register intents synchronously
├── intents/
│   ├── design_editor/
│   │   └── app.tsx                    # Main app UI (most common)
│   ├── content_publisher/
│   │   └── app.tsx                    # Publish flow
│   └── data_connector/
│       └── app.tsx                    # Data import flow
├── shared/                            # Shared utils, hooks, auth
styles/
├── components.css                     # CSS modules
```

## Core Workflow

### 1. Register Intents (synchronous, immediate)

Every app must register at least one intent on load. See [references/intents-and-app-types.md](references/intents-and-app-types.md) for all 4 intent types.

```tsx
// index.tsx - MUST be synchronous
import { prepareDesignEditor } from "./intents/design_editor";
prepareDesignEditor();
```

### 2. Build UI with App UI Kit

Always use `@canva/app-ui-kit` components. See [references/ui-kit.md](references/ui-kit.md) for all 50+ components.

```tsx
import { Rows, Button, Text, FormField, TextInput, Title } from "@canva/app-ui-kit";

export const App = () => (
  <Rows spacing="2u">
    <Title size="small">My App</Title>
    <FormField label="Input">
      <TextInput value={val} onChange={setVal} />
    </FormField>
    <Button variant="primary" onClick={handle}>Go</Button>
  </Rows>
);
```

### 3. Use SDK APIs

See [references/sdk-api.md](references/sdk-api.md) for complete API reference.

```tsx
import { addElementAtPoint } from "@canva/design";
import { upload } from "@canva/asset";

// Add text
await addElementAtPoint({ type: "text", children: ["Hello!"] });

// Upload + add image
const { ref } = await upload({ type: "image", mimeType: "image/png", url: "https://..." });
await addElementAtPoint({ type: "image", ref, altText: { text: "Desc", decorative: false } });
```

### 4. Enable Required Scopes

In Developer Portal, enable scopes for each API used:
- `canva:design:content:write` - Add/modify elements
- `canva:design:content:read` - Read/export designs
- `canva:asset:private:write` - Upload assets
- `canva:asset:private:read` - Read assets
- `canva:profile:read` - User info

## Backend Integration

For apps needing server-side logic (OAuth, API proxying, data processing):

```bash
# Backend auto-starts on port 3001
# Copy .env from Developer Portal
CANVA_APP_ID=your_app_id
CANVA_APP_ORIGIN=https://app-xxx.canva-apps.com
CANVA_BACKEND_HOST=http://localhost:3001
```

Backend uses Express. Verify JWT tokens from `auth.getCanvaUserToken()`:
```tsx
// Frontend
const token = await auth.getCanvaUserToken();
const res = await fetch(`${BACKEND_HOST}/api/data`, {
  headers: { Authorization: `Bearer ${token}` }
});
```

## Authentication Patterns

Three approaches (prefer frictionless):

1. **Frictionless** (recommended) - Auto-remembered, no login screen
2. **OAuth** - For third-party platform access (Google Drive, etc.)
3. **Manual** - Direct login (may affect marketplace positioning)

```tsx
import { auth } from "@canva/user";
const token = await auth.getCanvaUserToken();
await auth.requestAuthentication({ url: "https://your-backend/auth/start" });
```

## Localization

Use `react-intl` with `FormattedMessage`. Canva provides free translations for 17 locales after app approval.

```tsx
import { FormattedMessage } from "react-intl";
<Text><FormattedMessage defaultMessage="Hello world" description="Greeting shown on load" /></Text>
```

Backend strings: use status codes, let UI display `FormattedMessage`.

## Common Patterns

### Image Gallery App
```tsx
const images = [...]; // from API
<Grid columns={2} spacing="1u">
  {images.map(img => (
    <ImageCard key={img.id} thumbnailUrl={img.thumb} alt={img.alt}
      onClick={async () => {
        const { ref } = await upload({ type: "image", mimeType: "image/png", url: img.url });
        await addElementAtPoint({ type: "image", ref, altText: { text: img.alt, decorative: false } });
      }} />
  ))}
</Grid>
```

### AI Text Generator
```tsx
const [prompt, setPrompt] = useState("");
const [loading, setLoading] = useState(false);

const generate = async () => {
  setLoading(true);
  const res = await fetch(`${BACKEND}/api/generate`, { method: "POST", body: JSON.stringify({ prompt }) });
  const { text } = await res.json();
  await addElementAtPoint({ type: "text", children: [text] });
  setLoading(false);
};

<Rows spacing="2u">
  <FormField label="Prompt"><MultilineInput value={prompt} onChange={setPrompt} /></FormField>
  <Button variant="primary" onClick={generate} loading={loading}>Generate</Button>
</Rows>
```

## Key Constraints

- Apps run inside an iframe in the Canva editor object panel
- Upload URLs must be publicly accessible (no localhost)
- GIFs are treated as video, not image
- Image max size: 50MB
- Cannot set line-height or create vertical text
- Intents must register synchronously on load
- All UI must use App UI Kit (custom HTML discouraged)
- Social scheduling apps (Content Publisher) require premium Canva plans

## Deployment & Submission

1. Bundle: `npm run build`
2. Upload bundle in Developer Portal > Code upload
3. Complete app listing (icon, description, screenshots)
4. Submit for review
5. Canva reviews for compliance, UX, security
6. After approval, localization strings provided for 17 locales

**Submission checklist:**
- App uses App UI Kit components
- Required scopes are minimal
- Error states handled gracefully
- Loading states shown
- Accessibility: alt text on images, keyboard navigation
- No hardcoded English strings (use `react-intl`)

## Running Starter Kit Examples

```bash
npm start examples          # List all available examples
npm start <example_name>    # Run specific example
```

Examples cover: elements, assets, image editing, drag-and-drop, authentication, and more.
