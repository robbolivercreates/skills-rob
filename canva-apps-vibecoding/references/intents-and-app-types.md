# Canva App Intents & App Types

Full docs: https://www.canva.dev/docs/apps/intents/

## Table of Contents
- [What Are Intents](#what-are-intents)
- [Design Editor Intent](#design-editor-intent)
- [Content Publisher Intent](#content-publisher-intent)
- [Data Connector Intent](#data-connector-intent)
- [URL Expander Intent](#url-expander-intent)
- [Multi-Intent Apps](#multi-intent-apps)

## What Are Intents

Intents are contracts that enable app discovery throughout Canva. Instead of only appearing in a side panel, intent-based apps surface contextually wherever their functionality is relevant.

**Rules:**
- All new apps must implement at least one intent
- Intents must be registered immediately and synchronously when the app loads
- Apps cannot immediately render UI or create global state before registering intents

## Design Editor Intent

The most common intent. Adds custom tools and features to the Canva editor side panel.

**Use cases:** AI tools, image filters, text generators, template browsers, stock content, custom element creators.

**Entry point:** `src/intents/design_editor/app.tsx`

```tsx
// index.tsx
import { prepareDesignEditor } from "./intents/design_editor";
prepareDesignEditor();

// intents/design_editor/app.tsx
import { FC } from "react";
import { Rows, Button, Text } from "@canva/app-ui-kit";
import { addElementAtPoint } from "@canva/design";

export const App: FC = () => {
  const handleClick = async () => {
    await addElementAtPoint({ type: "text", children: ["Hello from my app!"] });
  };
  return (
    <Rows spacing="2u">
      <Text>My Design Editor App</Text>
      <Button variant="primary" onClick={handleClick}>Add Text</Button>
    </Rows>
  );
};
```

## Content Publisher Intent

Integrate with third-party publishing platforms. Canva handles export, page selection, media delivery.

**Use cases:** Publish to social media, CMS, DAM, or any external platform.

**Requirements:**
- `canva:design:content:read` scope
- Backend for third-party auth
- App UI Kit components

**Availability:** Premium Canva plans only (Pro, Business, Enterprise, Education, Nonprofits).

```tsx
import { prepareContentPublisher } from "./intents/content_publisher";
prepareContentPublisher();
```

## Data Connector Intent

Import external data into Canva designs. Canva handles table rendering, refresh, and error handling.

**Use cases:** Connect to databases, spreadsheets, APIs, CRM data.

**Requirements:**
- Design read/write scopes
- Backend for data fetching

**Availability:** Business, Enterprise, Education, Nonprofit plans.

**API:** `prepareDataConnector`

## URL Expander Intent

Process and expand URLs into rich previews within Canva.

**Use cases:** Rich link previews, embed enhancements.

## Multi-Intent Apps

Apps can implement multiple intents simultaneously. Each operates independently while sharing authentication and settings.

**Project structure:**
```
src/
├── index.tsx              # Root - registers all intents
├── intents/
│   ├── design_editor/
│   │   └── app.tsx
│   ├── content_publisher/
│   │   └── app.tsx
│   └── data_connector/
│       └── app.tsx
└── shared/                # Shared utilities, auth, state
```
