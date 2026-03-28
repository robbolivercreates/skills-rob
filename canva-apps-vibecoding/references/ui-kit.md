# Canva App UI Kit Components

Full reference: https://www.canva.dev/docs/apps/app-ui-kit/
Storybook: https://www.canva.dev/docs/apps/app-ui-kit/storybook/
Playroom: https://playroom.canva.dev/app-ui-kit/

## Table of Contents
- [Layout Components](#layout-components)
- [Form Elements](#form-elements)
- [Cards](#cards)
- [Typography](#typography)
- [Informational](#informational)
- [Color Components](#color-components)
- [Navigation](#navigation)
- [Progress & Loading](#progress--loading)
- [Other Components](#other-components)
- [UI Patterns](#ui-patterns)

## Layout Components

| Component | Usage |
|-----------|-------|
| `Accordion` | Collapsible content sections |
| `Box` | General-purpose container with spacing |
| `Carousel` | Horizontally scrollable content |
| `Column` | Single column within `Columns` |
| `Columns` | Multi-column layout |
| `Grid` | Grid layout for cards/items |
| `Masonry` | Pinterest-style staggered grid |
| `Rows` | Vertical stack with consistent spacing |
| `Scrollable` | Scrollable container |

```tsx
import { Rows, Columns, Column, Box, Grid } from "@canva/app-ui-kit";

<Rows spacing="2u">
  <Columns spacing="1u">
    <Column width="1/3"><Text>Left</Text></Column>
    <Column width="2/3"><Text>Right</Text></Column>
  </Columns>
</Rows>
```

## Form Elements

| Component | Usage |
|-----------|-------|
| `Button` | Primary actions (`variant="primary"/"secondary"/"tertiary"`) |
| `Checkbox` / `CheckboxGroup` | Boolean selection |
| `CustomizableSelect` | Dropdown with custom rendering |
| `DateInput` | Date picker |
| `FileInput` | File upload |
| `FormField` | Wrapper with label + description + error |
| `MultilineInput` | Textarea |
| `NumberInput` | Numeric input |
| `RadioGroup` | Single selection from options |
| `SearchInputMenu` | Search with dropdown results |
| `SegmentedControl` | Toggle between options |
| `Select` | Standard dropdown |
| `Slider` | Range slider |
| `Switch` | On/off toggle |
| `TextInput` | Single-line text input |
| `TimeInput` | Time picker |
| `PillsInput` / `InputPill` | Tag-style multi-input |

```tsx
import { Button, FormField, TextInput, Select, Switch } from "@canva/app-ui-kit";

<FormField label="Name" description="Enter your name">
  <TextInput value={name} onChange={setName} />
</FormField>
<Button variant="primary" onClick={handleClick}>Submit</Button>
```

## Cards

| Component | Usage |
|-----------|-------|
| `AudioCard` | Audio file preview |
| `EmbedCard` | Embedded content preview |
| `HorizontalCard` | Horizontal layout card |
| `ImageCard` | Image preview with actions |
| `TypographyCard` | Font/text preview |
| `VideoCard` | Video preview |

```tsx
import { ImageCard, Grid } from "@canva/app-ui-kit";

<Grid columns={2} spacing="1u">
  <ImageCard thumbnailUrl="..." onClick={handleClick} alt="Description" />
</Grid>
```

## Typography

| Component | Usage |
|-----------|-------|
| `Text` | Body text (`variant="regular"/"bold"`) |
| `Title` | Headings (`size="xsmall"/"small"/"medium"/"large"`) |
| `TruncatedText` | Auto-truncated text with ellipsis |

## Informational

| Component | Usage |
|-----------|-------|
| `Alert` | Info/warning/error banners (`tone="info"/"warn"/"critical"/"positive"`) |
| `Avatar` / `AvatarGroup` | User avatars |
| `Badge` | Status indicators |

## Color Components

| Component | Usage |
|-----------|-------|
| `ColorSelector` | Full color picker |
| `Swatch` | Color preview chip |

## Navigation

| Component | Usage |
|-----------|-------|
| `FlyoutMenu` | Dropdown menu |
| `Flyout` | Popover |
| `Link` | Styled link |

## Progress & Loading

| Component | Usage |
|-----------|-------|
| `LoadingIndicator` | Spinner |
| `ProgressBar` | Progress indicator |
| `Placeholder` / `TextPlaceholder` / `TitlePlaceholder` | Skeleton loaders |

## Other Components

| Component | Usage |
|-----------|-------|
| `HtmlPreview` | Render HTML in sandbox |
| `Icons` | Canva icon set |
| `Pill` | Tag/chip |
| `Tabs` | Tab navigation |
| `SurfaceHeader` | App header bar |

## UI Patterns

Pre-built patterns for common needs:
- **Account Switcher** - Multi-account support
- **Credit Counter** - Usage tracking display
- **Empty State** - No-content placeholder
- **Loading Progress Bar** - Long operation feedback
- **Search** - Search input with results
- **Surface Header** - App header with back/close

## Styling

Use Canva's design tokens, not custom CSS:
```tsx
import styles from "styles/components.css";
// Use CSS modules with Canva design tokens
```

All components auto-adapt to Canva's light/dark themes.
