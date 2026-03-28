# Canva App UI Kit v5 — Complete Component Reference

**Package**: `@canva/app-ui-kit` (React 19 required)
**Setup**: Wrap root in `<AppUiProvider>`, import `@canva/app-ui-kit/styles.css`

## Table of Contents

- [Layout](#layout)
- [Typography](#typography)
- [Buttons and Actions](#buttons-and-actions)
- [Form Inputs](#form-inputs)
- [Cards](#cards)
- [Color](#color)
- [Surfaces and Menus](#surfaces-and-menus)
- [Feedback and Status](#feedback-and-status)
- [Loading and Progress](#loading-and-progress)
- [Navigation](#navigation)
- [Avatar](#avatar)
- [Utility](#utility)
- [Icons](#icons)
- [Composition Patterns](#composition-patterns)

---

## Layout

### Rows
Vertical stacking — the primary layout primitive for side panels.
```tsx
<Rows spacing="2u">
  <Title size="small">Section</Title>
  <Text>Content here</Text>
</Rows>
```
Props: `spacing` (unit string), `align`

### Columns / Column
Horizontal layout. **Avoid in narrow side panels** — use only in wider contexts.
```tsx
<Columns spacing="1u">
  <Column width="fluid"><Text>Left</Text></Column>
  <Column width="content"><Button>Action</Button></Column>
</Columns>
```
Column `alignY` defaults to `stretch` in v5.

### Box
Flexbox container with design-token-aware props.
```tsx
<Box padding="2u" background="surface" borderRadius="large">
  <Text>Contained content</Text>
</Box>
```
Props: `padding`, `background` (canvas, tabdock, page, surface, neutralLow), `borderRadius`, `display` (flex, inline-flex)

### Grid
Grid layout with alignment.
```tsx
<Grid columns={3} spacing="1u" alignX="center">
  {items.map(item => <ImageCard key={item.id} {...item} />)}
</Grid>
```

### Masonry
Waterfall layout for variable-height content.
```tsx
<Masonry columns={2} spacing="1u">
  {items.map(item => <ImageCard key={item.id} {...item} />)}
</Masonry>
```

### Carousel
Horizontal scrolling with snap and virtualization.
```tsx
<Carousel>
  {items.map(item => <ImageCard key={item.id} {...item} />)}
</Carousel>
```
Supports smooth scroll buttons, snap behavior.

### Scrollable
Scrollable container.
```tsx
<Scrollable onScroll={handleScroll}>
  <Rows spacing="1u">{longContent}</Rows>
</Scrollable>
```
Avoid nested scrollbars — use a single Scrollable at top level.

### Accordion / AccordionItem
Collapsible sections for progressive disclosure.
```tsx
<Accordion>
  <AccordionItem title="Advanced settings">
    <Rows spacing="1u">{advancedControls}</Rows>
  </AccordionItem>
</Accordion>
```

---

## Typography

### Title
Headings — uses Canva Sans Display (medium/large) or Canva Sans (small/xsmall).
```tsx
<Title size="small">Generate image</Title>
<Title size="xsmall">Options</Title>
```
Sizes: `large` (24px), `medium` (20px), `small` (16px), `xsmall` (14px)

### Text
Body text — always Canva Sans.
```tsx
<Text size="small">Describe what you want to create</Text>
<Text size="small" tone="tertiary">Optional helper text</Text>
```
Props: `size`, `tone`, `alignment`, `tagName`

### TruncatedText
Ellipsis truncation for overflow.
```tsx
<TruncatedText>Very long text that might overflow...</TruncatedText>
```

---

## Buttons and Actions

### Button
```tsx
<Button variant="primary" stretch onClick={handleClick}>Generate</Button>
<Button variant="secondary" icon={PlusIcon} onClick={handleAdd}>Add element</Button>
<Button variant="tertiary" icon={MoreHorizontalIcon} ariaLabel="More options" />
```
Variants: `primary`, `secondary`, `tertiary`, `contrast`
Props: `stretch` (full width), `icon`, `iconPosition`, `pressed` (secondary/tertiary), `selected`, `disabled`, `loading`, `tooltipLabel`, `tooltipDescription`, `ariaLabel`, `size` (tertiary icon buttons)

**Rules**:
- One primary button per view — the main action
- Secondary for supporting actions
- Tertiary for subtle/icon-only actions
- `stretch` for full-width in panels (the default for main actions)

### Pill
Round-shaped tags/chips.
```tsx
<Pill size="small" maxWidth="120px">Category name</Pill>
```
Sizes: `xsmall`, `small`. Props: `maxWidth` (replaces truncateText in v5), `showTooltip`

### Link
Navigation to external URLs.
```tsx
<Link href="https://example.com" tooltipLabel="Open in browser">Learn more</Link>
```

### LinkButton
In-app actions that look like links (no URL navigation).
```tsx
<LinkButton variant="regular" onClick={handleReset}>Reset all</LinkButton>
<LinkButton variant="critical" onClick={handleDelete}>Remove</LinkButton>
```

---

## Form Inputs

**Always wrap inputs in `FormField`** for label association and consistent layout.

### FormField
```tsx
<FormField label="Prompt" labelMarker="required" description="Describe your image">
  <TextInput value={prompt} onChange={setPrompt} />
</FormField>
```
Props: `label`, `labelMarker` ("required" | "optional"), `description`, `error` (string)

### TextInput
```tsx
<TextInput
  value={text}
  onChange={setText}
  placeholder="Search templates..."
  type="search"
  start={<SearchIcon />}
  end={<ClearDecorator onClick={clear} />}
/>
```
Types: `text`, `search`, `tel`, `url`. Props: `start`/`end` (decorators)

### MultilineInput
```tsx
<MultilineInput
  value={text}
  onChange={setText}
  placeholder="Enter a detailed description..."
  autoGrow
  footer={<CharacterCountDecorator max={500} count={text.length} />}
/>
```
Props: `autoGrow`, `footer` (for CharacterCountDecorator, WordCountDecorator)

### NumberInput
```tsx
<NumberInput value={num} onChange={setNum} min={1} max={100} />
```
Supports decimal as first character.

### DateInput / TimeInput
```tsx
<FormField label="Due date"><DateInput value={date} onChange={setDate} /></FormField>
<FormField label="Time"><TimeInput value={time} onChange={setTime} /></FormField>
```

### Select
```tsx
<Select
  options={[
    { value: "photo", label: "Photo realistic" },
    { value: "illustration", label: "Illustration" },
  ]}
  value={style}
  onChange={setStyle}
  placeholder="Choose style"
  searchable
/>
```
Props: `searchable`, `type="multi"` (multiple selections), option grouping supported.

### CustomizableSelect
Fully customizable dropdown for complex option rendering.

### Checkbox / CheckboxGroup
```tsx
<CheckboxGroup>
  <Checkbox label="Remove background" description="AI-powered" checked={bg} onChange={setBg} />
  <Checkbox label="Enhance colors" checked={colors} onChange={setColors} />
</CheckboxGroup>
```

### RadioGroup
```tsx
<RadioGroup value={size} onChange={setSize}>
  <Radio label="Square (1:1)" value="square" description="Best for social posts" />
  <Radio label="Landscape (16:9)" value="landscape" />
</RadioGroup>
```

### Slider
```tsx
<Slider value={opacity} onChange={setOpacity} min={0} max={100} step={1} />
```
Comes with integrated number input.

### Switch
```tsx
<Switch label="Auto-enhance" checked={enhance} onChange={setEnhance} />
```

### FileInput / FileInputItem
```tsx
<FileInput accept="image/*" onFiles={handleFiles}>
  {files.map(f => <FileInputItem key={f.name} filename={f.name} />)}
</FileInput>
```

### PillsInput / InputPill
Tag input with delimiters.
```tsx
<PillsInput delimiters={[",", "Tab"]}>
  {tags.map(tag => <InputPill key={tag} label={tag} onDelete={() => removeTag(tag)} />)}
</PillsInput>
```

### SearchInputMenu
Search with results menu.
```tsx
<SearchInputMenu
  value={query}
  onChange={setQuery}
  onSelect={handleSelect}
  options={searchResults}
/>
```

### SegmentedControl
Tab-like toggle between options.
```tsx
<SegmentedControl
  options={[
    { value: "text", label: "Text" },
    { value: "image", label: "Image" },
  ]}
  value={mode}
  onChange={setMode}
/>
```

---

## Cards

### ImageCard
```tsx
<ImageCard
  thumbnailUrl={url}
  alt="Template preview"
  onClick={handleSelect}
  selectable
  selected={isSelected}
  thumbnailAspectRatio={16/9}
/>
```
Props: `alt` (required), `thumbnailAspectRatio`, `selectable`, `selected`, `disabled`, drag support

### VideoCard
```tsx
<VideoCard thumbnailUrl={thumbUrl} borderRadius="standard" loading={isLoading} />
```

### AudioCard
```tsx
<AudioCard
  title="Background music"
  thumbnailUrl={coverUrl}
  onPlay={play}
  onPause={pause}
  selectable
/>
```

### HorizontalCard
```tsx
<HorizontalCard
  thumbnailUrl={url}
  title="Item name"
  description="Description"
  bottomEnd={<Badge tone="contrast">Pro</Badge>}
/>
```

### TypographyCard
Font/typography preview with hover effect.

### EmbedCard
Embed content with thumbnail.

---

## Color

### ColorSelector
Full color picker flyout with document colors, brand kit, defaults, eyedropper, hex input.
```tsx
<ColorSelector
  color={selectedColor}
  onChange={setSelectedColor}
  onDeleteColor={handleDelete}
/>
```

### Swatch
Color trigger button.
```tsx
<Swatch fill={color} tooltipLabel="Background color" onClick={openPicker} />
```

---

## Surfaces and Menus

### Flyout
Popover surface.
```tsx
<Flyout
  trigger={<Button variant="tertiary" icon={SettingsIcon}>Settings</Button>}
>
  <Rows spacing="1u" padding="2u">
    <Text>Flyout content</Text>
  </Rows>
</Flyout>
```

### FlyoutMenu / FlyoutMenuItem
```tsx
<FlyoutMenu
  trigger={<Button variant="tertiary" icon={MoreHorizontalIcon} ariaLabel="More" />}
>
  <FlyoutMenuItem label="Duplicate" onClick={duplicate} />
  <FlyoutMenuDivider />
  <FlyoutMenuItem label="Delete" onClick={del} />
</FlyoutMenu>
```

### SurfaceHeader
Header for surfaces/flyouts.
```tsx
<SurfaceHeader title="Filter options" onClose={close} />
```

---

## Feedback and Status

### Alert
```tsx
<Alert tone="info">Your design is being processed</Alert>
<Alert tone="positive">Image added to your design</Alert>
<Alert tone="warn">This action can't be undone</Alert>
<Alert tone="critical">Failed to generate image. Try again.</Alert>
```
Tones: `info` (blue), `positive` (green), `warn` (gold), `critical` (red), `neutral`
Remains visible until dismissed or removed.

### Badge
```tsx
<Badge tone="contrast" tooltipLabel="Premium feature">Pro</Badge>
```
Props: `tone`, `wrapInset`, `tooltipLabel`

---

## Loading and Progress

### LoadingIndicator
```tsx
<LoadingIndicator />
```
Spinner animation. Use for indeterminate loading.

### ProgressBar
```tsx
<ProgressBar value={65} />
```
Determinate progress. Show percentage when possible.

### Placeholder / TextPlaceholder / TitlePlaceholder
Skeleton loading states.
```tsx
<Rows spacing="1u">
  <TitlePlaceholder />
  <TextPlaceholder />
  <TextPlaceholder />
  <Placeholder shape="rectangle" />
</Rows>
```

---

## Navigation

### Tabs / Tab / TabList / TabPanel / TabPanels
```tsx
<Tabs>
  <TabList>
    <Tab>Templates</Tab>
    <Tab>Uploads</Tab>
  </TabList>
  <TabPanels>
    <TabPanel><TemplateGrid /></TabPanel>
    <TabPanel><UploadGrid /></TabPanel>
  </TabPanels>
</Tabs>
```

---

## Avatar

### Avatar / AvatarGroup / AvatarPlaceholder
```tsx
<Avatar name="Jane Doe" imageUrl={avatarUrl} />
<AvatarGroup>
  <Avatar name="User 1" /><Avatar name="User 2" />
</AvatarGroup>
```

---

## Utility

### ClearDecorator
Input clear button — use as `end` decorator in TextInput.

### CharacterCountDecorator / WordCountDecorator
Use in MultilineInput `footer`.

### HtmlPreview
HTML content display for previewUi.
```tsx
<HtmlPreview html={previewHtml} />
```

---

## Icons

Import from `@canva/app-ui-kit`. Common icons:
`ArrowMultiDirectionalIcon`, `CalendarIcon`, `ChartLineIcon`, `CopyPlusIcon`, `DatabaseIcon`, `ExportIcon`, `EyeIcon`, `FileTextIcon`, `FlagIcon`, `FlipHorizontalIcon`, `GlobeIcon`, `ImageIcon`, `LayoutIcon`, `LightBulbIcon`, `LineWeightsIcon`, `LinkIcon`, `LockClosedIcon`, `LockOpenIcon`, `MaximizeIcon`, `MinimizeIcon`, `MoreHorizontalIcon`, `MoveLayerDownIcon`, `MoveLayerUpIcon`, `PlusIcon`, `SearchIcon`, `SpacingIcon`, `StarFilledIcon`, `StarIcon`, `StrikethroughIcon`, `TeamIcon`, `TextSpacingIcon`

Full catalog: Storybook at `canva.dev/docs/apps/app-ui-kit/storybook/?path=/story/components-icons-icons--all-icons`

---

## Composition Patterns

### Search + Filter + Results
```tsx
<Rows spacing="1u">
  <TextInput type="search" placeholder="Search photos..." start={<SearchIcon />} end={<ClearDecorator />} />
  <Columns spacing="0.5u">
    <Pill size="small">All</Pill>
    <Pill size="small">Photos</Pill>
    <Pill size="small">Illustrations</Pill>
  </Columns>
  <Grid columns={2} spacing="1u">
    {results.map(r => <ImageCard key={r.id} thumbnailUrl={r.url} alt={r.title} />)}
  </Grid>
</Rows>
```

### Settings Panel
```tsx
<Rows spacing="2u">
  <Title size="xsmall">Settings</Title>
  <FormField label="Quality">
    <SegmentedControl options={qualityOptions} value={quality} onChange={setQuality} />
  </FormField>
  <FormField label="Opacity">
    <Slider value={opacity} onChange={setOpacity} min={0} max={100} />
  </FormField>
  <Switch label="Auto-enhance" checked={enhance} onChange={setEnhance} />
  <Accordion>
    <AccordionItem title="Advanced">
      <Rows spacing="1u">
        <FormField label="Seed"><NumberInput value={seed} onChange={setSeed} /></FormField>
      </Rows>
    </AccordionItem>
  </Accordion>
</Rows>
```

### Credit Counter (AI Apps)
```tsx
<Rows spacing="1u">
  <Alert tone="info">You have 3 free generations remaining</Alert>
  {/* When depleted: */}
  <Alert tone="critical">Free generations used. Log in for more.</Alert>
  <Button variant="primary" stretch disabled={creditsExhausted}>Generate</Button>
</Rows>
```

### Empty State
```tsx
<Rows spacing="2u" align="center">
  <Title size="small" alignment="center">No results found</Title>
  <Text size="small" alignment="center">Try a different search term</Text>
  <Button variant="primary" onClick={clearSearch}>Clear search</Button>
</Rows>
```
Rules: centered, no illustrations, Title/Small + Text/Small, 1u between headline/body, 2u between body/button.

### Account Switcher
```tsx
<FlyoutMenu trigger={<Avatar name={user.name} imageUrl={user.avatar} />}>
  <FlyoutMenuItem label={user.email} onClick={noop} />
  <FlyoutMenuDivider />
  <FlyoutMenuItem label="Switch account" onClick={switchAccount} />
  <FlyoutMenuItem label="Log out" onClick={logout} />
</FlyoutMenu>
```
