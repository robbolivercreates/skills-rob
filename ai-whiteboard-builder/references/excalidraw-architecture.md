# Excalidraw Architecture & API Reference

## Table of Contents
- [Tech Stack](#tech-stack)
- [Package Structure](#package-structure)
- [Embedding the Library](#embedding-the-library)
- [Imperative API](#imperative-api)
- [Data Format](#data-format)
- [Collaboration Architecture](#collaboration-architecture)
- [Extension Points](#extension-points)

---

## Tech Stack

- **Language**: TypeScript (94%)
- **UI**: React 18+ with Canvas API
- **Rendering**: HTML5 Canvas + RoughJS (hand-drawn aesthetic)
- **Canvas Architecture**: Two-layer system
  - Static Canvas: actual elements with viewport culling
  - Interactive Canvas: selection handles, cursors, snap lines
- **Build**: esbuild (ESM only, no CommonJS)
- **Monorepo**: Yarn workspaces
- **Node**: 18.0.0+, Yarn 1.22.22+

## Package Structure

Dependency hierarchy (strict, no circular deps):
```
@excalidraw/common → @excalidraw/math → @excalidraw/element → @excalidraw/excalidraw
```

## Embedding the Library

### Install
```bash
npm install react react-dom @excalidraw/excalidraw
```

### Basic Usage
```tsx
import { Excalidraw } from "@excalidraw/excalidraw";

function App() {
  return <Excalidraw />;
}
```

### Next.js (SSR disabled)
```tsx
"use client";
import dynamic from "next/dynamic";

const Excalidraw = dynamic(
  () => import("@excalidraw/excalidraw").then((mod) => mod.Excalidraw),
  { ssr: false }
);
```

### Key Props
| Prop | Type | Purpose |
|------|------|---------|
| `initialData` | `Object/null/Promise` | Pre-load scene |
| `excalidrawAPI` | `(api) => void` | Access imperative API |
| `onChange` | `(elements, appState, files) => void` | State change callback |
| `onPointerDown` | `(activeTool, pointerState) => void` | Pointer events |
| `theme` | `"light" \| "dark"` | Theme |
| `viewModeEnabled` | `boolean` | Read-only mode |
| `langCode` | `string` | Localization |

### Font Self-Hosting
Copy fonts from `node_modules/@excalidraw/excalidraw/dist/prod/fonts` to your assets directory.

## Imperative API

Access via `excalidrawAPI` callback prop:

```tsx
const [api, setApi] = useState(null);
<Excalidraw excalidrawAPI={(api) => setApi(api)} />
```

### Methods
| Method | Purpose |
|--------|---------|
| `getAppState()` | Current UI/view state |
| `getSceneElements()` | All active (non-deleted) elements |
| `getSceneElementsIncludingDeleted()` | Includes deleted |
| `updateScene(sceneData)` | Modify elements, appState, collaborators |
| `setActiveTool(tool)` | Switch drawing tool programmatically |
| `updateLibrary(libraryItems)` | Manage element libraries |
| `scrollToContent(target?)` | Navigate viewport |
| `onChange(callback)` | Subscribe to changes |

### updateScene Capture Modes
- `IMMEDIATELY`: Instant undo/redo capture
- `EVENTUALLY`: Deferred (async multi-step)
- `NEVER`: Skip history (remote/init updates)

## Data Format

### `.excalidraw` File Structure
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [...],
  "appState": { "gridSize": null, "viewBackgroundColor": "#ffffff" },
  "files": { "[fileId]": { "mimeType": "...", "dataURL": "..." } }
}
```

### Element Properties
```json
{
  "id": "unique-id",
  "type": "rectangle|ellipse|diamond|arrow|line|freedraw|text|image|frame",
  "x": 0, "y": 0,
  "width": 100, "height": 50,
  "fillStyle": "hachure|solid|cross-hatch",
  "strokeWidth": 1,
  "strokeColor": "#000000",
  "strokeStyle": "solid|dashed|dotted",
  "roughness": 0,
  "opacity": 100,
  "label": { "text": "..." }
}
```

### Key Utilities
- `restoreElements()` — ensure proper element defaults
- `serializeAsJSON()` — scene to JSON string
- `loadSceneOrLibraryFromBlob()` — load from file/blob
- `ExcalidrawElementSkeleton` — create elements programmatically

## Collaboration Architecture

- **Transport**: WebSockets via Socket.IO
- **Encryption**: End-to-end, room-specific keys
- **Storage**: Firebase (hosted version)
- **Pattern**: Collab class implements CollabAPI
- **Features**: Auto-reconnection, binary ArrayBuffer messages, P2P rooms
- **PWA**: Offline support with sync on reconnect

## Extension Points

1. **Custom UI**: Render children components (footers, menus, MainMenu replacement)
2. **Custom Elements**: Specialized non-WYSIWYG element subtypes
3. **Libraries System**: Personal + public reusable shape libraries
4. **Component Props**: v0.17+ custom rendering via children
5. **MCP Integration**: AI agent integration (alpha in Excalidraw+)
6. **Obsidian Plugin Reference**: ExcalidrawAutomate API, Script Engine, 50+ scripts, hooks (onDrop, onLinkClick)
