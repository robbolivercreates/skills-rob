# Canva Interaction Patterns

## Table of Contents

- [Side Panel Layout](#side-panel-layout)
- [Drag and Drop](#drag-and-drop)
- [Overlays (Image Editing)](#overlays-image-editing)
- [Search](#search)
- [Forms](#forms)
- [Empty States](#empty-states)
- [Toasts](#toasts)
- [Alerts](#alerts)
- [Selection Flow](#selection-flow)
- [Error Handling](#error-handling)
- [Authentication](#authentication)
- [Mobile](#mobile)
- [Accessibility](#accessibility)
- [Localization](#localization)
- [Performance](#performance)

---

## Side Panel Layout

- **Width**: ~350px desktop, full device width on mobile
- **Primary layout**: Vertical stacking with `Rows` — never use `Columns` for main layout in narrow panels (makes it feel cramped)
- **Full-width components**: Preferred for visual balance and scannability
- **Single scrollbar**: Avoid nested scrollbars. Use one `Scrollable` at top level.
- **No horizontal scrolling** except in `Carousel` components
- **Padding**: Ensure content doesn't get clipped at iframe edges
- **Sticky positioning**: Avoid unless visibility is critical (e.g., primary action button)

### Panel Structure
```
┌─────────────────────┐
│ Title               │  <- Title size="small"
│                     │
│ [Input field      ] │  <- Full-width FormField
│ [Select dropdown  ] │  <- Full-width Select
│                     │
│ ┌─────┐ ┌─────┐    │  <- Grid for visual content
│ │     │ │     │    │
│ └─────┘ └─────┘    │
│ ┌─────┐ ┌─────┐    │
│ │     │ │     │    │
│ └─────┘ └─────┘    │
│                     │
│ [  Primary Action ] │  <- Button stretch variant="primary"
└─────────────────────┘
```

---

## Drag and Drop

Users add content to designs by **clicking thumbnails** or **dragging to canvas**.

### Implementation Rules
- **Hide thumbnail during drag** — creates "moving" effect matching native Canva behavior
- Media must be **high-resolution** and not pixelated
- **Consistent aspect ratios** across thumbnails, previews, and full-resolution images
- Use SDK methods: `ui.startDragToCursor`, `ui.startDragToPoint`, `ui.startDrag`

### Pattern
```tsx
<ImageCard
  thumbnailUrl={thumb}
  alt={title}
  onClick={() => addToDesign(item)}  // Click to add
  onDragStart={() => ui.startDrag({  // Drag to canvas
    type: "IMAGE",
    resolveImageRef: () => upload({ url: fullResUrl }),
  })}
/>
```

---

## Overlays (Image Editing)

Use for: filters, effects, blurring, color editing, cropping, in-painting.

### Rules
- **Never auto-open** on app launch
- Open via **meaningful UI trigger** with descriptive label (not "Open overlay")
- **Dark isolation layer** surrounds the image during editing
- Clicking outside **discards unsaved changes**
- **Primary button** for save; **secondary** for cancel
- Target completion **under 5 seconds**
- House primary UI in **object panel**, not the overlay itself

### Flow
```
User selects element → Opens overlay → Edits with controls
→ Primary: "Apply" (saves) | Secondary: "Cancel" (discards)
→ Click outside = discard
```

---

## Search

### Layout
- **Placeholder text** educates users on what's searchable
- **Filter buttons** inside search input; open `Flyout` for options
- Results render **directly below** search field
- Use **Grid** or inline layout for visual media
- **Immediate/dynamic filtering** when possible (no submit button)
- Show **"Clear all"** action in filter bar
- Show **query in search field** with close button to reset

### Pattern
```tsx
<Rows spacing="1u">
  <TextInput
    type="search"
    placeholder="Search photos, illustrations..."
    value={query}
    onChange={setQuery}
    start={<SearchIcon />}
    end={query && <ClearDecorator onClick={() => setQuery("")} />}
  />
  {filters.length > 0 && (
    <Columns spacing="0.5u">
      {filters.map(f => <Pill key={f} size="small">{f}</Pill>)}
      <LinkButton onClick={clearFilters}>Clear all</LinkButton>
    </Columns>
  )}
  <Grid columns={2} spacing="1u">
    {results.map(r => <ImageCard key={r.id} {...r} />)}
  </Grid>
</Rows>
```

---

## Forms

### Rules
- **Always use `FormField`** wrapper — provides consistent layout and accessibility
- Always pair labels with inputs via `id`/`htmlFor` (FormField handles this)
- **Never rely solely on placeholders** — not visible when focused
- **Checkboxes** for multiple selections; **RadioGroup** for single selection
- Show **error states on invalid submission** — error messages beneath inputs via FormField `error` prop
- Use `labelMarker="required"` or `labelMarker="optional"` to indicate field requirements

### Error Display
```tsx
<FormField label="Email" error={emailError ? "Enter a valid email address" : undefined}>
  <TextInput value={email} onChange={setEmail} type="text" />
</FormField>
```

---

## Empty States

### Rules (strict)
- **Center all content**
- `Title` size `small` for headline
- `Text` size `small` for description
- Both use `colorTypographyPrimary`
- **8px (1u)** between headline and body
- **16px (2u)** between body and button
- **Primary button** for action
- **No illustrations or graphics** — ever

### Pattern
```tsx
<Rows spacing="2u" align="center">
  <Rows spacing="1u" align="center">
    <Title size="small" alignment="center">No templates yet</Title>
    <Text size="small" alignment="center">Create your first template to get started</Text>
  </Rows>
  <Button variant="primary" onClick={create}>Create template</Button>
</Rows>
```

---

## Toasts

### Rules
- **Centered at top** of screen
- **Auto-dismiss**: 5 seconds default, 10 seconds max
- **One toast at a time** — new replaces old
- **Single concise sentence**
- Use when: app UI unavailable, background process status
- **Never use for**: obvious successes, onboarding, complex information

### When to Use Toast vs Alert
| Scenario | Use |
|---|---|
| Background process completed | Toast |
| Validation error on form | Alert (inline) |
| Important warning user must read | Alert |
| Content added to design | Toast |
| Auth required | Alert |

---

## Alerts

### Tone Guide
| Tone | Color | Use |
|---|---|---|
| `info` | Blue | Neutral information, tips |
| `positive` | Green | Successful action confirmation |
| `warn` | Gold | Non-blocking warning, caution |
| `critical` | Red | Error, data deletion warning |

- Alerts **remain visible** until dismissed or programmatically removed
- Place inline, near the relevant context

---

## Selection Flow

### Standard Pattern
```
Selection → Preview → User Confirmation → Apply
```

1. **Selection**: User picks content (image, template, style)
2. **Preview**: Show what it will look like applied (thumbnail or live preview)
3. **Confirmation**: User clicks "Add to design" / "Apply"
4. **Apply**: Content is placed on canvas

### Rules
- **Disable UI elements** not relevant to current selection
- Always show **preview before applying** content changes
- Show **loading states** for time-consuming operations
- Handle **multiple selection**: show alerts if batch operations aren't supported

---

## Error Handling

### Principles
1. **Prevention over messaging** — disable actions that would lead to errors
2. **Be specific** — "Image couldn't be uploaded because it exceeds 25 MB" not "Upload failed"
3. **Provide actionable fix** — tell the user what to do next
4. **Use contractions** — "couldn't" not "could not" (human feel)
5. **No exclamation marks**
6. **Positive framing** — "Try a smaller file" not "Your file is too big"
7. **Never blame the user**

### Pattern
```tsx
// Bad
<Alert tone="critical">Error! Upload failed.</Alert>

// Good
<Alert tone="critical">
  Couldn't upload image. Check your connection and try again.
</Alert>
```

---

## Authentication

### Rules
- **Defer auth as long as possible** — make the app useful before requiring login
- Auth happens in **pop-up windows**, never in the app iframe
- Use `requestAuthentication` from `@canva/user`
- **Account Switcher** pattern for multi-account (dropdown or avatar button)
- Support **separate auth per team**

### Flow
```
App loads → User explores features without login
→ User triggers premium action → Auth popup opens
→ User authenticates → App resumes with full access
```

---

## Mobile

### Key Rules
- Support **iOS 12+** and **Android 6.0+**
- Adjust **touch targets** for finger precision (minimum 44x44px)
- **Test on real devices** — Chrome DevTools isn't enough
- Limited vertical space — consider **multi-step flows** instead of long scrolling panels
- Test **low-power mode** on iOS (throttles requestAnimationFrame)
- App panel is **full device width** on mobile

---

## Accessibility

### WCAG 2.0 AA Compliance
- **Color contrast**: Met automatically by functional color token sets
- **Focus states**: Default, hover, active, focus (outline in keyboard mode)
- **Keyboard**: Tab, Shift+Tab, Enter, Escape navigation
- **Screen readers**: Semantic HTML, aria attributes, FormField for label association
- **Touch**: Sufficient click radius (44px minimum)
- **Animations**: Pause/stop for autoplay >5 seconds
- **Always use `alt` on ImageCard** — it's required for a reason
- **Always use `ariaLabel` on icon-only Buttons**

---

## Localization

### Rules
- **RTL support**: Test via pseudolocalization
- **Text expansion**: Accommodate 40%+ growth in translated text
- **Simple language**: No acronyms, idioms, jokes
- **Metric system** preferred
- **American English** spelling (color not colour, center not centre)
- Use `<FormattedDate />` for locale-aware dates

---

## Performance

### Rules
- Monitor bundle size with **Webpack Bundle Analyzer**
- Load assets via **URLs, not data URL imports**
- **Offload heavy computation** to backend
- Use `thumbnailUrl` parameter for image uploads (faster previews)
- Implement **loading indicators** for perceived performance
- Use **skeleton placeholders** (TitlePlaceholder, TextPlaceholder) during data fetching
