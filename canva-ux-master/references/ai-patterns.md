# Canva AI Feature Patterns

## Table of Contents

- [Magic Studio Features](#magic-studio-features)
- [AI UX Interaction Model](#ai-ux-interaction-model)
- [AI Generation Flow (Code Pattern)](#ai-generation-flow-code-pattern)
- [Loading States](#loading-states)
- [Credit System UX](#credit-system-ux)
- [Premium Feature Indicators](#premium-feature-indicators)
- [Content Safety](#content-safety)
- [AI App Template Architecture](#ai-app-template-architecture)

---

## Magic Studio Features

Understanding how Canva's own AI features work is essential to building features that feel native.

| Feature | What It Does | UX Pattern |
|---|---|---|
| **Magic Design** | Generates complete designs from text prompts | Prompt → multiple layout options (12+) → select → customize |
| **Magic Write** | AI text: summarize, expand, rewrite, brand voice | Inline editing, contextual to design type |
| **Magic Edit** | Localized generative fill (paint + prompt) | Brush selection → prompt → preview → apply |
| **Magic Eraser** | Remove objects from images | Brush over area → auto-process → preview → apply |
| **Magic Grab** | Isolate subjects as movable layers | Click subject → auto-detect → separate layer + fill background |
| **Magic Expand** | Extend image borders with AI content | Drag border → generate fill → preview → apply |
| **Magic Switch** | Convert between formats | Select target format → auto-convert → review → apply |
| **Magic Animate** | AI-applied animations | Select element → suggested animations → preview → apply |
| **Magic Morph** | Texture/style effects on text/objects | Select → choose style → preview → apply |
| **Magic Media** | Text-to-image and text-to-video | Prompt → generate → preview thumbnails → add to design |
| **Dream Lab** | High-end image generation (Leonardo Phoenix) | Prompt + style refs → generate → select → add |
| **Highlights** | Auto-clip moments from video | Upload video → AI identifies moments → select clips |
| **Canva Code** | Text-to-interactive widget (HTML/CSS/JS) | Prompt → generate code → preview → embed |

### Common Patterns Across All Features
1. **Context-aware activation**: AI tools appear when relevant (select an image → image AI tools appear)
2. **Preset-first**: Offer preset options before free-form prompts
3. **Preview before commit**: Always show result before applying to design
4. **Regenerate option**: Always offer "Try again" alongside "Apply"
5. **Non-destructive**: Original content preserved, user can undo

---

## AI UX Interaction Model

### Standard Flow
```
1. User selects content or opens tool
2. Relevant AI tools appear contextually
3. User inputs prompt OR selects preset
4. Generation processes (with loading state + cancel)
5. Preview renders as thumbnail or on canvas
6. User accepts, adjusts, or regenerates
```

### Key Principles
- **Presets over blank prompts** — inspire with "Watercolor", "Minimalist", "Bold" rather than empty text fields
- **Inspiration prompts** — show example prompts to reduce blank-page anxiety
- **Thumbnail previews first** — load small previews before full resolution for perceived speed
- **Always cancellable** — any generation can be stopped mid-process
- **Never auto-apply** — always require user confirmation before changing the design
- **Show time expectations** — "This usually takes 5-10 seconds" for operations >2s

---

## AI Generation Flow (Code Pattern)

### Complete Implementation
```tsx
import {
  Rows, Title, Text, Button, FormField, MultilineInput,
  ImageCard, Grid, LoadingIndicator, ProgressBar, Alert,
  SegmentedControl
} from "@canva/app-ui-kit";

type State = "idle" | "loading" | "results" | "error";

function AIGeneratePanel() {
  const [state, setState] = useState<State>("idle");
  const [prompt, setPrompt] = useState("");
  const [style, setStyle] = useState("photo");
  const [results, setResults] = useState<GeneratedImage[]>([]);
  const [progress, setProgress] = useState(0);
  const [error, setError] = useState("");

  const generate = async () => {
    if (!prompt.trim()) return;
    setState("loading");
    setProgress(0);

    try {
      const images = await api.generate({ prompt, style }, {
        onProgress: (p) => setProgress(p),
      });
      setResults(images);
      setState("results");
    } catch (e) {
      setError("Couldn't generate images. Try a different prompt.");
      setState("error");
    }
  };

  const cancel = () => {
    api.cancel();
    setState("idle");
  };

  const addToDesign = async (image: GeneratedImage) => {
    await addNativeElement({ type: "IMAGE", ref: image.ref });
    // Toast: "Image added to design"
  };

  // LOADING STATE
  if (state === "loading") {
    return (
      <Rows spacing="2u" align="center">
        <LoadingIndicator />
        <Text size="small" alignment="center">Creating your images...</Text>
        <ProgressBar value={progress} />
        <Button variant="secondary" onClick={cancel}>Cancel</Button>
      </Rows>
    );
  }

  // RESULTS STATE
  if (state === "results") {
    return (
      <Rows spacing="2u">
        <Title size="xsmall">Results</Title>
        <Grid columns={2} spacing="1u">
          {results.map((img) => (
            <ImageCard
              key={img.id}
              thumbnailUrl={img.thumbnailUrl}
              alt={`Generated: ${prompt}`}
              onClick={() => addToDesign(img)}
            />
          ))}
        </Grid>
        <Rows spacing="1u">
          <Button variant="secondary" stretch onClick={() => setState("idle")}>
            Try different prompt
          </Button>
          <Button variant="secondary" stretch onClick={generate}>
            Regenerate
          </Button>
        </Rows>
      </Rows>
    );
  }

  // ERROR STATE
  if (state === "error") {
    return (
      <Rows spacing="2u">
        <Alert tone="critical">{error}</Alert>
        <Button variant="primary" stretch onClick={() => setState("idle")}>
          Try again
        </Button>
      </Rows>
    );
  }

  // IDLE STATE (input)
  return (
    <Rows spacing="2u">
      <Title size="small">Generate image</Title>

      <FormField label="Style">
        <SegmentedControl
          options={[
            { value: "photo", label: "Photo" },
            { value: "illustration", label: "Illustration" },
            { value: "3d", label: "3D" },
          ]}
          value={style}
          onChange={setStyle}
        />
      </FormField>

      <FormField label="Prompt" labelMarker="required">
        <MultilineInput
          value={prompt}
          onChange={setPrompt}
          placeholder="A serene mountain landscape at sunset..."
          autoGrow
          footer={<CharacterCountDecorator max={500} count={prompt.length} />}
        />
      </FormField>

      {/* Inspiration prompts */}
      <Rows spacing="0.5u">
        <Text size="small" tone="tertiary">Try these:</Text>
        <Columns spacing="0.5u">
          <Pill size="xsmall" onClick={() => setPrompt("Minimalist logo")}>
            Minimalist logo
          </Pill>
          <Pill size="xsmall" onClick={() => setPrompt("Watercolor flowers")}>
            Watercolor flowers
          </Pill>
        </Columns>
      </Rows>

      <Button
        variant="primary"
        stretch
        onClick={generate}
        disabled={!prompt.trim()}
      >
        Generate
      </Button>
    </Rows>
  );
}
```

---

## Loading States

### Rules
- **Always show loading indicator** for any operation >500ms
- **Always provide cancel** for operations >2s
- **ProgressBar** when progress is deterministic; **LoadingIndicator** when indeterminate
- **Descriptive text** below indicator: "Creating your images..." not "Loading..."
- **Time expectations** for longer operations: "This usually takes 10-15 seconds"
- Use **skeleton placeholders** (TitlePlaceholder, TextPlaceholder, Placeholder) for content that's loading

### Loading Hierarchy
```
< 500ms  → No indicator (feels instant)
500ms-2s → LoadingIndicator only
2s-10s   → LoadingIndicator + descriptive text + Cancel button
> 10s    → ProgressBar + descriptive text + time estimate + Cancel button
```

---

## Credit System UX

### Free Users
```tsx
// Show remaining uses (not raw credit counts)
<Alert tone="info">You have 3 free generations remaining</Alert>

// When depleted
<Alert tone="critical">
  Free generations used up. Log in for more.
</Alert>
<Button variant="primary" stretch onClick={login}>Log in</Button>

// Disable generate button when depleted
<Button variant="primary" stretch disabled={credits <= 0}>Generate</Button>
```

### Paid Users
- **Hide** usage limit messaging entirely
- Only show limits if **monthly cap reached**
- Option to **purchase additional usage** off-platform

### Rules
- Display as **remaining attempts** ("3 free generations left"), not raw credit numbers
- Use `info` Alert for remaining count, `critical` Alert when depleted
- **Login option** for existing off-platform accounts
- **Disable primary button** when depleted

---

## Premium Feature Indicators

### Crown Icon Placement
- **Form fields**: After label text
- **Option items**: End of option
- **Upgrade buttons**: Before button text

### Crown Color
| User Type | Crown Color | Purpose |
|---|---|---|
| Free user | Yellow | Attention — "this is premium" |
| Paid user | Grey | Confirmation — "you have access" |

### Pro Badge
- Position: **Lower-right corner** of cards
- Interaction: Tooltip on hover
- Use `<Badge tone="contrast">Pro</Badge>`

### Pattern
```tsx
// In a card grid
<ImageCard
  thumbnailUrl={url}
  alt="Premium template"
  bottomEnd={<Badge tone="contrast">Pro</Badge>}
/>

// In a form
<FormField label={<>Style <CrownIcon /></>}>
  <Select options={premiumStyles} />
</FormField>
```

---

## Content Safety

### Input Filtering
- Implement **basic content restrictions** against offensive/harmful prompts
- Filter **before sending to API** — don't waste compute on blocked content
- Show clear, non-judgmental message: "Try a different description" not "Your prompt was inappropriate"

### Output Filtering
- Verify generated content meets Canva's quality standards
- Provide **regenerate option** if output is unexpected
- Never auto-apply generated content without user review

---

## AI App Template Architecture

### Key Files (from Canva's official template)

| File | Purpose |
|---|---|
| `prompt_input.tsx` | Inspiration prompts, preset suggestions |
| `loading_results.tsx` | Progress bar timing, waiting messages |
| `backend/routers/image.ts` | API integration point for generation |

### State Management
- **React Context** for simple apps
- More comprehensive state library for complex multi-screen apps
- **React Router** for navigation within app interface

### Navigation Flow
```
Prompt Input → Loading → Results → (Add to Design | Try Again | New Prompt)
                  ↓
              Error → Try Again → Prompt Input
```
