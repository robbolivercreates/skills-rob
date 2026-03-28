# AI Feature Implementation Guide

## Table of Contents
- [Text-to-Diagram](#text-to-diagram)
- [Natural Language to Mind Map](#natural-language-to-mind-map)
- [AI Board Summarization](#ai-board-summarization)
- [Smart Auto-Layout](#smart-auto-layout)
- [Image/Sketch to Diagram](#imagesketch-to-diagram)
- [Wireframe-to-Code](#wireframe-to-code)
- [AI Brainstorming](#ai-brainstorming)
- [Prompt Engineering Patterns](#prompt-engineering-patterns)

---

## Text-to-Diagram

The most valuable AI feature. Convert natural language descriptions into visual diagrams on the canvas.

### Flow
```
User types: "Authentication flow: user enters email → verify → if valid, show dashboard, else show error"
       ↓
Gemini (structured output) → JSON array of Excalidraw elements
       ↓
excalidrawAPI.updateScene({ elements: generatedElements })
```

### System Prompt
```
Convert the user's description into an Excalidraw-compatible diagram.
Return a JSON array of elements with these types: rectangle, ellipse, diamond (for decisions), arrow, text.
Use diamond shapes for if/else conditions.
Connect elements with arrows following the logical flow.
Space elements 200px apart horizontally, 150px vertically.
Use consistent sizing: rectangles 200x60, diamonds 140x140, text 14px.
Label all shapes and arrows with descriptive text.
```

### Schema for Structured Output
```typescript
interface DiagramElement {
  type: "rectangle" | "ellipse" | "diamond" | "arrow" | "text";
  x: number;
  y: number;
  width: number;
  height: number;
  label?: string;
  strokeColor?: string;
  backgroundColor?: string;
  // For arrows
  startId?: string;
  endId?: string;
  arrowLabel?: string;
}

interface DiagramResponse {
  elements: DiagramElement[];
  title?: string;
  layout: "horizontal" | "vertical" | "radial";
}
```

### Mapping to Excalidraw Elements
```typescript
function mapToExcalidraw(aiElements: DiagramElement[]): ExcalidrawElement[] {
  return aiElements.map((el) => {
    const base = {
      id: nanoid(),
      type: el.type === "arrow" ? "arrow" : el.type,
      x: el.x,
      y: el.y,
      width: el.width,
      height: el.height,
      strokeColor: el.strokeColor || "#1e1e1e",
      backgroundColor: el.backgroundColor || "transparent",
      fillStyle: "hachure",
      strokeWidth: 2,
      roughness: 1,
      opacity: 100,
    };

    if (el.label) {
      base.label = { text: el.label, fontSize: 16 };
    }

    return base;
  });
}
```

### Diagram Types to Support
- **Flowcharts**: Sequential process with decisions
- **Sequence diagrams**: Actor interactions over time
- **ER diagrams**: Entity-relationship for databases
- **Mind maps**: Hierarchical idea branching
- **Org charts**: Hierarchical reporting structure
- **User journeys**: Step-by-step user experience
- **Architecture diagrams**: System component connections

---

## Natural Language to Mind Map

### Flow
```
User types: "Marketing strategy for SaaS product"
       ↓
Gemini expands into hierarchical topics
       ↓
Radial layout algorithm positions nodes
       ↓
Render as Excalidraw rectangles + arrows from center
```

### Layout Algorithm
```typescript
function layoutMindMap(root: MindMapNode, centerX: number, centerY: number): ExcalidrawElement[] {
  const elements: ExcalidrawElement[] = [];
  const angleStep = (2 * Math.PI) / root.children.length;

  // Root node
  elements.push(createRectangle(centerX - 100, centerY - 30, 200, 60, root.label, "#a5d8ff"));

  root.children.forEach((child, i) => {
    const angle = angleStep * i - Math.PI / 2;
    const radius = 300;
    const cx = centerX + Math.cos(angle) * radius;
    const cy = centerY + Math.sin(angle) * radius;

    // Child node
    elements.push(createRectangle(cx - 80, cy - 25, 160, 50, child.label, "#d0bfff"));
    // Arrow from root to child
    elements.push(createArrow(centerX, centerY, cx, cy));

    // Grandchildren
    child.children?.forEach((grandchild, j) => {
      const subAngle = angle + (j - (child.children.length - 1) / 2) * 0.3;
      const subRadius = 200;
      const gx = cx + Math.cos(subAngle) * subRadius;
      const gy = cy + Math.sin(subAngle) * subRadius;

      elements.push(createRectangle(gx - 70, gy - 20, 140, 40, grandchild.label, "#ffd8a8"));
      elements.push(createArrow(cx, cy, gx, gy));
    });
  });

  return elements;
}
```

### Mind Map Schema
```typescript
interface MindMapNode {
  label: string;
  children?: MindMapNode[];
  color?: string;
}

interface MindMapResponse {
  root: MindMapNode;
  maxDepth: number;
}
```

---

## AI Board Summarization

Analyze all elements on the canvas and generate a text summary.

### Implementation
```typescript
async function summarizeBoard(elements: ExcalidrawElement[]): Promise<string> {
  const boardDescription = elements
    .filter(el => !el.isDeleted)
    .map(el => {
      if (el.type === "text") return `Text: "${el.text}"`;
      if (el.label) return `${el.type}: "${el.label.text}"`;
      if (el.type === "arrow") return `Arrow connecting elements`;
      return `${el.type} at (${el.x}, ${el.y})`;
    })
    .join("\n");

  const result = await model.generateContent(`
    Analyze this whiteboard content and provide a concise summary:
    ${boardDescription}

    Include: main topics, relationships between concepts, and key takeaways.
  `);

  return result.response.text();
}
```

---

## Smart Auto-Layout

Reorganize messy canvases into clean, readable layouts.

### Approach
1. Extract element groups (connected components via arrows)
2. Send to Gemini for semantic ordering
3. Apply force-directed or tree layout
4. Animate elements to new positions

```typescript
async function autoLayout(elements: ExcalidrawElement[]) {
  // 1. Extract graph structure
  const graph = buildGraph(elements);

  // 2. Ask Gemini for logical ordering
  const ordering = await model.generateContent({
    contents: `Given these connected elements: ${JSON.stringify(graph)},
    determine the logical flow order (left-to-right or top-to-bottom).
    Return ordered node IDs.`,
    generationConfig: { responseMimeType: "application/json" }
  });

  // 3. Apply tree layout
  const positions = treeLayout(ordering, { spacing: 200, direction: "LR" });

  // 4. Animate transition
  animateElements(elements, positions);
}
```

---

## Image/Sketch to Diagram

Use Gemini's vision to convert photos/screenshots into editable diagrams.

### Flow
```
User uploads photo of whiteboard/napkin sketch
       ↓
Gemini Vision analyzes image
       ↓
Returns structured diagram elements
       ↓
Render as editable Excalidraw elements
```

### Implementation
```typescript
async function imageToDigram(imageDataUrl: string): Promise<ExcalidrawElement[]> {
  const result = await model.generateContent([
    {
      inlineData: {
        mimeType: "image/png",
        data: imageDataUrl.split(",")[1]
      }
    },
    `Analyze this image of a diagram/sketch. Identify all shapes, text, and connections.
    Return as a JSON array of Excalidraw elements with type, position, size, and labels.
    Preserve the spatial relationships from the original image.`
  ]);

  const elements = JSON.parse(result.response.text());
  return mapToExcalidraw(elements);
}
```

---

## Wireframe-to-Code

Convert canvas wireframes into working HTML/React code.

### Flow
```
User draws UI wireframe on canvas
       ↓
Export canvas as PNG + element metadata
       ↓
Gemini analyzes layout and components
       ↓
Generates HTML/Tailwind or React code
       ↓
Preview in iframe on canvas
```

### System Prompt
```
Analyze this wireframe image and element metadata.
Generate a complete, responsive HTML page using Tailwind CSS that matches the wireframe.
Include: proper semantic HTML, responsive layout, hover states, placeholder content.
Output only the HTML code, no explanations.
```

---

## AI Brainstorming

Expand a single idea into multiple related concepts on the canvas.

### Flow
```
User selects a sticky note/text → clicks "Expand with AI"
       ↓
Gemini generates 5-8 related ideas
       ↓
Place as new elements radiating from the selected element
```

---

## Prompt Engineering Patterns

### System Prompt Base (for all AI features)
```
You are an AI assistant for a visual whiteboard tool. Your outputs will be rendered
as diagram elements on an infinite canvas.

Rules:
- Return structured JSON matching the requested schema
- Use consistent element sizing (rectangles: 200x60, diamonds: 140x140)
- Space elements at least 150px apart to avoid overlap
- Use descriptive labels (2-5 words per element)
- Prefer left-to-right or top-to-bottom flow
- Use color coding: blue for start/input, green for success, red for error, yellow for decision
- Connect related elements with arrows
- Include arrow labels for decision branches (yes/no, true/false)
```

### Temperature Settings
| Feature | Temperature | Reasoning |
|---------|-------------|-----------|
| Text-to-diagram | 0.2 | Deterministic structure |
| Mind map expansion | 0.7 | Creative branching |
| Summarization | 0.3 | Accurate extraction |
| Brainstorming | 0.9 | Maximum creativity |
| Image-to-diagram | 0.1 | Faithful reproduction |
| Wireframe-to-code | 0.2 | Consistent code output |

### Error Handling
```typescript
async function safeAICall<T>(fn: () => Promise<T>, fallback: T): Promise<T> {
  try {
    const result = await fn();
    return result;
  } catch (error) {
    if (error.status === 429) {
      // Rate limited — show upgrade prompt
      showUpgradeModal("You've reached your AI credit limit");
      return fallback;
    }
    if (error.status === 503) {
      // Model unavailable — retry with backoff
      await delay(1000);
      return safeAICall(fn, fallback);
    }
    console.error("AI call failed:", error);
    showToast("AI is temporarily unavailable. Please try again.");
    return fallback;
  }
}
```
