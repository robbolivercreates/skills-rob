# Canva Apps SDK API Reference

Full docs: https://www.canva.dev/docs/apps/

## Table of Contents
- [SDK Packages & Imports](#sdk-packages--imports)
- [Design APIs](#design-apis)
- [Asset APIs](#asset-apis)
- [Auth APIs](#auth-apis)
- [Platform APIs](#platform-apis)
- [User APIs](#user-apis)
- [Error Handling](#error-handling)

## SDK Packages & Imports

```tsx
import { addElementAtPoint, addElementAtCursor, createRichtextRange, getCurrentPageContext, getDefaultPageDimensions, requestExport, selection } from "@canva/design";
import { upload } from "@canva/asset";
import { auth } from "@canva/user";
import { requestOpenExternalUrl } from "@canva/platform";
```

## Design APIs

### Add Elements

```tsx
// Add plaintext
await addElementAtPoint({ type: "text", children: ["Hello world"] });

// Add richtext
const range = createRichtextRange();
range.appendText("Hello world");
range.formatText({ start: 0, end: 5 }, { fontWeight: "bold", color: "#ff0000" });
await addElementAtPoint({ type: "richtext", range });

// Add image (must upload first)
const result = await upload({ type: "image", mimeType: "image/png", url: "https://example.com/image.png", thumbnailUrl: "https://example.com/thumb.png" });
await addElementAtPoint({ type: "image", ref: result.ref, altText: { text: "Description", decorative: false } });

// Add video
const videoResult = await upload({ type: "video", mimeType: "video/mp4", url: "https://example.com/video.mp4", thumbnailImageUrl: "https://example.com/thumb.png" });
await addElementAtPoint({ type: "video", ref: videoResult.ref });

// Add embed
await addElementAtPoint({ type: "embed", url: "https://www.youtube.com/watch?v=dQw4w9WgXcQ" });

// Add shape
await addElementAtPoint({ type: "shape", paths: [{ d: "M 0 0 H 100 V 100 H 0 L 0 0", fill: { dropTarget: true, color: "#ff0000" } }], viewBox: { top: 0, left: 0, height: 100, width: 100 } });
```

### Page Context

```tsx
const context = await getCurrentPageContext();
// context.dimensions -> { width, height }
const defaults = await getDefaultPageDimensions();
```

### Export

```tsx
const result = await requestExport({ acceptedFileTypes: ["png", "jpg", "pdf"] });
// result.exportBlobs -> File[]
```

### Selection

```tsx
const disposer = selection.registerOnChange({ scope: "plaintext", onChange: (event) => { /* event.read() */ } });
```

## Asset APIs

### Upload

```tsx
import { upload, getTemporaryUrl } from "@canva/asset";

// Upload image
const { ref } = await upload({ type: "image", mimeType: "image/png", url: "https://...", thumbnailUrl: "https://..." });

// Upload video
const { ref } = await upload({ type: "video", mimeType: "video/mp4", url: "https://...", thumbnailImageUrl: "https://..." });

// Upload audio
const { ref } = await upload({ type: "audio", title: "My Audio", durationMs: 5000, url: "https://..." });

// Get temporary URL for asset
const { url } = await getTemporaryUrl({ type: "image", ref: someRef });
```

**Supported image formats**: PNG, JPEG, SVG, HEIC, TIFF, WebP (max 50MB). GIFs are treated as video.

**Important**: Upload URLs must be publicly accessible. Localhost URLs will NOT work.

## Auth APIs

```tsx
import { auth } from "@canva/user";

// Get Canva user token (for backend verification)
const token = await auth.getCanvaUserToken();

// Request third-party authentication (OAuth)
await auth.requestAuthentication({ url: "https://your-backend.com/auth/start" });
```

## Platform APIs

```tsx
import { requestOpenExternalUrl } from "@canva/platform";

// Open URL in new tab (requires user gesture)
await requestOpenExternalUrl({ url: "https://example.com" });
```

## User APIs

```tsx
import { getUserInfo } from "@canva/user";
const userInfo = await getUserInfo();
```

## Error Handling

```tsx
import { CanvaError } from "@canva/error";

try {
  await addElementAtPoint({ type: "text", children: ["Hello"] });
} catch (e) {
  if (e instanceof CanvaError) {
    console.error(e.code, e.message);
  }
}
```

## Required Scopes

Enable scopes in the Developer Portal for each API:
- `canva:design:content:write` - Add elements
- `canva:design:content:read` - Read/export designs
- `canva:asset:private:write` - Upload assets
- `canva:asset:private:read` - Read assets
- `canva:brandtemplate:content:read` - Brand templates
- `canva:profile:read` - User info
