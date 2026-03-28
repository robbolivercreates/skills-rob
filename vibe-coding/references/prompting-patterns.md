# Prompting Patterns for Vibe Coding

Advanced prompting patterns for generating code across platforms. Read this when crafting prompts for scaffolding, features, or debugging.

## Table of Contents

- [Golden Rules](#golden-rules)
- [Scaffold Prompts](#scaffold-prompts)
- [Feature Prompts](#feature-prompts)
- [UI/UX Prompts](#uiux-prompts)
- [Debug Prompts](#debug-prompts)
- [Refactor Prompts](#refactor-prompts)
- [Context Management](#context-management)

---

## Golden Rules

1. **One feature per prompt** — never ask for the whole app at once
2. **Be specific about behavior** — "when user clicks X, Y happens, then Z updates"
3. **Include constraints** — target OS, framework version, styling library
4. **Reference existing files** — "in src/components/Header.tsx, add..."
5. **State expected outcome** — "the result should show a list of 5 items with..."

---

## Scaffold Prompts

### Pattern: Project Init

```
Create a [platform] app using [stack] targeting [version].
Include:
1. [Architecture pattern] (e.g., MVVM, App Router, MVC)
2. [Auth method] (e.g., Supabase auth, Firebase, Sign in with Apple)
3. [Data layer] (e.g., SwiftData, SQLite, Supabase, CoreData)
4. [Navigation pattern] (e.g., TabView, sidebar, drawer)

Project structure:
- Models/
- Views/
- ViewModels/
- Services/
```

### Pattern: PRD-First (recommended for complex apps)

```
I'm building [app description]. Target users: [who].

Core features:
1. [Feature A]: [brief description]
2. [Feature B]: [brief description]
3. [Feature C]: [brief description]

Tech constraints: [platform], [language], [key libraries].

Create a step-by-step implementation plan. Start with data model,
then backend/services, then UI. Each step should be independently testable.
```

---

## Feature Prompts

### Pattern: Vertical Slice

Build one complete feature top-to-bottom:

```
Add [feature name] to the app:
1. Data model: [describe entities/fields]
2. Service layer: [describe logic/API calls]
3. UI: [describe screens/components]
4. Connect: [describe how data flows to UI]

Use existing patterns from [reference file/component].
```

### Pattern: Component Addition

```
In [file path], add a [component type] that:
- Displays [what data]
- Handles [user interactions]
- Uses [styling approach] matching existing style
- Calls [service/API] for data

Do not modify other files unless necessary.
```

### Pattern: API Integration

```
Add [API name] integration:
- Endpoint: [URL or service]
- Auth: [method]
- Request: [what to send]
- Response: [what to expect]
- Error handling: show [toast/alert/inline] on failure
- Loading state: show [skeleton/spinner] while fetching

Store API key in [.env / Keychain / SecureStorage].
```

---

## UI/UX Prompts

### Pattern: Design-to-Code (UX Designer Strength)

```
Create a [screen name] screen with this layout:
- Top: [navigation bar with title "X" and back button]
- Body: [scrollable list of cards, each showing: icon, title, subtitle]
- Bottom: [floating action button, primary color]

Style: [modern/minimal/material], rounded corners 12px,
primary color #2563EB, spacing 16px between elements.
Dark mode support required.
```

### Pattern: Responsive Layout

```
Make [component/page] responsive:
- Mobile (<640px): single column, stacked cards
- Tablet (640-1024px): 2-column grid
- Desktop (>1024px): 3-column grid with sidebar

Use [Tailwind breakpoints / CSS Grid / platform-specific layout].
```

### Pattern: Animation & Micro-interactions

```
Add transitions to [component]:
- On appear: fade in + slide up (300ms, ease-out)
- On tap/click: scale to 0.95 then back (150ms)
- On delete: slide left + fade out (250ms)

Use [platform animation framework: SwiftUI .animation, Framer Motion, CSS transitions].
```

---

## Debug Prompts

### Pattern: Error Resolution

```
Error when [action]:
[PASTE FULL ERROR + STACK TRACE]

Expected behavior: [what should happen]
Actual behavior: [what happens instead]

Files involved:
- [file1.tsx]: [what it does]
- [file2.ts]: [what it does]

Environment: [OS, framework version, device]
```

### Pattern: "Why Doesn't This Work?"

```
This code should [expected behavior] but instead [actual behavior]:

[paste relevant code block, 10-30 lines max]

Context: This is called from [where], data comes from [source].
I already tried: [list what you attempted].
```

### Pattern: Performance Issue

```
[Screen/feature] is slow:
- Action: [what user does]
- Delay: [how long it takes]
- Expected: [should be instant / <500ms]

Relevant code: [file path]
Possible causes I suspect: [list any hunches]

Profile and suggest specific fixes.
```

---

## Refactor Prompts

### Pattern: Code Quality

```
Refactor [file/component] to:
- Extract [repeated logic] into [helper/hook/service]
- Improve error handling for [specific cases]
- Keep the same external behavior (no feature changes)

Show me the changes as a diff.
```

### Pattern: Architecture Migration

```
Migrate [component/module] from [current pattern] to [target pattern].
Example: "Migrate UserProfile from class component to functional component with hooks"

Requirements:
- Preserve all existing functionality
- Update tests if they exist
- Do not change the public API/interface
```

---

## Context Management

### Every 5-10 Prompts: Context Reset

```
Current state of the project:
- Completed: [list features done]
- Working on: [current feature]
- Architecture: [key patterns used]
- Key files: [list 3-5 most relevant files]

Next task: [what to build next]
```

### Before Complex Changes: State Current Architecture

```
Before making changes, here's the current architecture:
- Data flow: [User action] → [Component] → [Service] → [API/DB]
- State management: [approach used]
- Key dependencies: [list]

Now, [describe what to change]
```

### When AI Gets Confused: Narrow Scope

Instead of: "Fix the dashboard"
Use: "In src/components/Dashboard.tsx line 47, the map() call receives
undefined because the API response shape changed. The response is now
{ data: { items: [] } } instead of { items: [] }. Fix only this."
