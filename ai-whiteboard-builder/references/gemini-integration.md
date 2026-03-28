# Gemini 3.1 Flash-Lite Integration Guide

## Table of Contents
- [Model Overview](#model-overview)
- [Capabilities](#capabilities)
- [Performance](#performance)
- [Pricing](#pricing)
- [API Patterns](#api-patterns)
- [Architecture for Real-Time Whiteboard](#architecture-for-real-time-whiteboard)
- [Cost Estimation](#cost-estimation)

---

## Model Overview

- **Model ID**: `gemini-3.1-flash-lite-preview`
- **Context Window**: 1M tokens input, 64K tokens output
- **Status**: Preview (may change, restrictive rate limits)
- **Knowledge cutoff**: January 2025

## Capabilities

### Supported
- Text, Image, Audio, Video, PDF input
- Function calling
- Structured outputs (JSON mode, ~97% compliance)
- Code execution
- Search grounding (Google Search + Maps)
- Context caching
- Batch API
- Thinking mode (configurable)
- URL context
- Streaming responses

### NOT Supported
- Audio/image/video generation
- Computer use
- Live API (use Gemini 3.1 Flash Live for that)

## Performance

| Metric | Value |
|--------|-------|
| Output speed (Google) | 363 tokens/sec |
| Output speed (independent) | 232-260 tokens/sec |
| TTFT (independent) | 6.7-8.4 seconds |
| vs Gemini 2.5 Flash | 2.5x faster TTFT, 45% faster output |
| vs Gemini 3.1 Pro | ~4x faster output |

### Key Benchmarks
| Benchmark | Score |
|-----------|-------|
| GPQA Diamond (science) | 86.9% |
| MMMU-Pro (multimodal) | 76.8% |
| Video-MMMU | 84.8% |
| LiveCodeBench (code) | 72.0% |
| MRCR v2 128k (long-context) | 60.1% |

**Trade-off**: Strong reasoning/multimodal, weaker on factuality (40.6% FACTS). Acceptable for whiteboard — generating/transforming content, not factual Q&A.

## Pricing

### Per 1M Tokens
| Type | Standard | Cached | Batch |
|------|----------|--------|-------|
| Input (text/image/video) | $0.25 | $0.025 | $0.125 |
| Input (audio) | $0.50 | $0.05 | — |
| Output | $1.50 | — | $0.75 |
| Cache storage | $1.00/hour | — | — |

### Free Tier
Fully free input and output. Data may be used for product improvement.

### vs Other Models
| Model | Input | Output | Relative Cost |
|-------|-------|--------|---------------|
| 3.1 Flash-Lite | $0.25 | $1.50 | 1x |
| 3.0 Flash | $0.50 | $3.00 | 2x |
| 2.5 Flash | $0.30 | $2.50 | ~1.5x |
| 3.1 Pro | $2.00 | $12.00 | 8x |

## API Patterns

### Basic Call (TypeScript)
```typescript
import { GoogleGenerativeAI } from "@google/generative-ai";

const genAI = new GoogleGenerativeAI(process.env.GEMINI_API_KEY);
const model = genAI.getGenerativeModel({ model: "gemini-3.1-flash-lite-preview" });

const result = await model.generateContent("Create a flowchart for user authentication");
```

### Streaming (Essential for Real-Time)
```typescript
const result = await model.generateContentStream(prompt);
for await (const chunk of result.stream) {
  const text = chunk.text();
  // Update UI incrementally
}
```

### Structured Output (JSON Schema)
```typescript
const model = genAI.getGenerativeModel({
  model: "gemini-3.1-flash-lite-preview",
  generationConfig: {
    responseMimeType: "application/json",
    responseSchema: {
      type: "object",
      properties: {
        elements: {
          type: "array",
          items: {
            type: "object",
            properties: {
              type: { type: "string", enum: ["rectangle", "ellipse", "arrow", "text"] },
              x: { type: "number" },
              y: { type: "number" },
              width: { type: "number" },
              height: { type: "number" },
              label: { type: "string" }
            }
          }
        }
      }
    }
  }
});
```

### Function Calling (Whiteboard Tools)
```typescript
const tools = [{
  functionDeclarations: [{
    name: "addElement",
    description: "Add a shape or text to the whiteboard",
    parameters: {
      type: "object",
      properties: {
        elementType: { type: "string", enum: ["rectangle", "ellipse", "diamond", "text", "arrow"] },
        x: { type: "number" },
        y: { type: "number" },
        label: { type: "string" },
        connectTo: { type: "string", description: "ID of element to connect with arrow" }
      }
    }
  }, {
    name: "modifyElement",
    description: "Modify an existing element",
    parameters: {
      type: "object",
      properties: {
        id: { type: "string" },
        changes: { type: "object" }
      }
    }
  }]
}];
```

### Context Caching (Reduce Latency + Cost)
```typescript
const cache = await genAI.cacheContent({
  model: "gemini-3.1-flash-lite-preview",
  contents: [{
    role: "user",
    parts: [{ text: JSON.stringify(whiteboardState) }]
  }],
  systemInstruction: "You are a whiteboard AI assistant...",
  ttl: "300s"
});

// Subsequent calls use cached context — pay only $0.025/1M vs $0.25/1M
const model = genAI.getGenerativeModelFromCachedContent(cache);
```

## Architecture for Real-Time Whiteboard

```
User interaction
       |
       v
[Flash-Lite Router] — classify intent (<100ms with small prompt)
       |
       +→ Simple (label, summarize, format) → Flash-Lite streaming, thinking OFF
       +→ Complex (diagram generation, analysis) → Flash-Lite, thinking ON
       +→ Factual queries → Flash-Lite + Search grounding, or route to Pro
       +→ Voice/real-time → Gemini 3.1 Flash Live (separate model)
```

### TTFT Mitigation Strategies
1. **Streaming**: Start rendering as tokens arrive
2. **Context caching**: Cache whiteboard state, pay only for new input
3. **Disable thinking mode**: For latency-critical paths
4. **Optimistic UI**: Show "thinking" indicator immediately
5. **Pre-warm connections**: Keep model connection alive
6. **Keep context < 128K**: Quality degrades significantly at full 1M

## Cost Estimation

### Per Session (With Caching)
- Average session: ~500 interactions
- Input per call: ~2,000 tokens (cached — only new content)
- Output per call: ~500 tokens
- Input cost: 500 x 2,000 / 1M x $0.025 = **$0.025**
- Output cost: 500 x 500 / 1M x $1.50 = **$0.375**
- **Total per session: ~$0.40**

### Monthly Cost at Scale (10K MAU)
- Avg 5 sessions/user/month = 50K sessions
- Cost: 50K x $0.40 = **$20K/month**
- Revenue at $10/user/mo (2K paying, 20% conversion) = **$20K/month**
- Break-even at ~20% conversion with $10/month plan
