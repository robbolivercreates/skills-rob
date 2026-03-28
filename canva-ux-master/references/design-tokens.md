# Canva Design Tokens — App UI Kit v5

## Token Access

```tsx
// CSS variables
var(--ui-kit-color-action-primary-bg)
var(--ui-kit-space-200)
var(--ui-kit-base-unit) /* 8px */

// JavaScript
import { tokens } from "@canva/app-ui-kit";
tokens.colorActionPrimaryBg
tokens.baseUnit // "8px"
```

## Color Token Taxonomy

All colors are **functional/semantic** — named by purpose, not hue. They auto-adapt to dark/light theme.

### Action Colors (Buttons, Menu Items, Pills)

| Category | Token Pattern | Purpose |
|---|---|---|
| Primary | `colorActionPrimaryBg`, `colorActionPrimaryFore` | Key actions — the main purpose of the screen |
| Secondary | `colorActionSecondaryBg`, `colorActionSecondaryFore` | Supporting actions |
| Tertiary | `colorActionTertiaryBg`, `colorActionTertiaryFore` | Subdued actions (menu items) |
| Overlay | `colorActionOverlayBg`, `colorActionOverlayFore` | Actions over busy backgrounds |
| Selected | `colorActionSelectedBg`, `colorActionSelectedFore` | User selection indicators |

Each has states: `default`, `hover`, `active`, `disabled` (e.g., `colorActionPrimaryBgHover`).

### Feedback Colors (Status Indicators)

| Tone | Token Pattern | Use |
|---|---|---|
| Positive | `colorFeedbackPositiveBg`, `colorFeedbackPositiveFore` | Success (green) |
| Info | `colorFeedbackInfoBg`, `colorFeedbackInfoFore` | Information (blue) |
| Warn | `colorFeedbackWarnBg`, `colorFeedbackWarnFore` | Caution (gold) |
| Critical | `colorFeedbackCriticalBg`, `colorFeedbackCriticalFore` | Errors (red) |
| Hint | `colorFeedbackHintBg`, `colorFeedbackHintFore` | Assistive info |

### Content Colors (Text and Icons)

| Token | Purpose |
|---|---|
| `colorContentFg` | General foreground for text and icons |
| `colorTypographyPrimary` | Primary text |
| `colorTypographyTertiary` | Secondary/muted text |
| `colorTypographyPlaceholder` | Placeholder text in inputs |

### Control Colors (Form Elements)

| Category | Token Pattern | Use |
|---|---|---|
| General | `colorControlBg`, `colorControlBorder`, `colorControlFore` | Default input/select states |
| Critical | `colorControlCriticalBg`, `colorControlCriticalBorder` | Error/validation states |
| Selected | `colorControlSelectedBg`, `colorControlSelectedBorder` | Active/chosen states |

States: `default`, `hover`, `active`, `disabled`, `focus`.

### Surface Colors (Backgrounds/Elevation)

| Token | Level | Use |
|---|---|---|
| `colorCanvas` | Base | Root background |
| `colorTabdock` | Tab dock | Tab navigation area |
| `colorPage` | Page | Page-level background |
| `colorSurface` | Surface | Elevated surface |
| `elevationSurfaceFloatingBg` | Floating | Flyouts, tooltips, popovers |
| `colorUiOverlayBg` | Overlay | Modal/overlay backdrop |

### UI Colors (Structural)

| Token | Use |
|---|---|
| `colorUiBorder` | Structural borders/dividers |
| `colorUiNeutralBg` | Neutral backgrounds |
| `colorUiOverlayBg` | Overlay backgrounds (slightly darker in dark mode) |

### Link Colors

| Token | Use |
|---|---|
| `colorLinkFg` | Link text |
| `colorLinkFgHover` | Link hover state |

### Handle Colors

| Token | Use |
|---|---|
| `colorHandleBg` | Draggable handles/grabbers |

### Low-Coloring Variants

More subdued versions of primary colors, available for contexts where full-saturation is too strong.

## Spacing System

**Base unit**: `8px` = `1u`

| Value | Pixels | CSS Variable | JS Token |
|---|---|---|---|
| 0 | 0px | `--ui-kit-space-0` | `tokens.space0` |
| 0.5u | 4px | `--ui-kit-space-050` | `tokens.space050` |
| 1u | 8px | `--ui-kit-space-100` | `tokens.space100` |
| 1.5u | 12px | `--ui-kit-space-150` | `tokens.space150` |
| 2u | 16px | `--ui-kit-space-200` | `tokens.space200` |
| 3u | 24px | `--ui-kit-space-300` | `tokens.space300` |
| 4u | 32px | `--ui-kit-space-400` | `tokens.space400` |

**Usage in components**: `<Rows spacing="2u">` = 16px vertical gaps.

**Label-to-input spacing**: Always `0.5u` (4px) — handled automatically by `FormField`.

**Raster images** may disregard grid alignment.

## Typography

| Element | Font | Size | Weight |
|---|---|---|---|
| Title large | Canva Sans Display | 24px | — |
| Title medium | Canva Sans Display | 20px | — |
| Title small | Canva Sans | 16px | — |
| Title xsmall | Canva Sans | 14px | — |
| Text (body) | Canva Sans | various | 400 |
| Text bold | Canva Sans | various | 600 |
| Text large line-height | Canva Sans | — | 24px |

### Typography Rules
- **Sentence case** for ALL UI content: buttons, headings, labels, paragraphs
- **No underlining** for emphasis — use bold (weight 600) or larger sizes
- **American English** spelling conventions
- Bold/strong weight is always `600`

## Shadows and Elevation

- Shadows are subtle — more visible in light theme, blend into background in dark theme
- Use `elevationSurfaceFloatingBg` for floating surfaces (flyouts, tooltips)
- Do not create custom box-shadows — rely on component-level elevation

## v4 to v5 Migration Quick Reference

| v4 Token | v5 Token |
|---|---|
| `--ui-kit-color-primary` | `--ui-kit-color-action-primary-bg` |
| `--ui-kit-space-2` | `--ui-kit-space-200` |
| `colorTypographyQuaternary` | `colorTypographyPlaceholder` |
