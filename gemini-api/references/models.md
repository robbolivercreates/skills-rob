# Gemini Models Reference

## Table of Contents

- [Gemini 3 Family](#gemini-3-family)
- [Gemini 2.5 Family](#gemini-25-family)
- [Audio Models](#audio-models)
- [Generative Media Models](#generative-media-models)
- [Tool and Agent Models](#tool-and-agent-models)
- [Specialized Task Models](#specialized-task-models)
- [Version Naming Patterns](#version-naming-patterns)

---

## Gemini 3 Family

### Gemini 3.1 Pro (New Preview)

- **ID**: `gemini-3.1-pro-preview`
- **Best for**: Advanced intelligence, complex problem-solving, agentic and vibe coding
- **Capabilities**: Text, code, reasoning, multimodal

### Gemini 3 Flash (Preview)

- **ID**: `gemini-3-flash-preview`
- **Best for**: Frontier-class performance at a fraction of the cost
- **Capabilities**: Text, code, reasoning, multimodal, function calling

### Gemini 3.1 Flash-Lite (New Preview)

- **ID**: `gemini-3.1-flash-lite-preview`
- **Best for**: Fast, budget-friendly tasks
- **Capabilities**: Text, code, multimodal

### Nano Banana 2 (Preview)

- **ID**: `gemini-3.1-flash-image-preview`
- **Best for**: High-efficiency image generation/editing, optimized for speed and high-volume
- **Capabilities**: Text-to-image, image editing, up to 4K resolution, 14 reference images, Google Search/Image Search grounding, thinking mode
- **Resolutions**: 0.5K (512px), 1K, 2K, 4K
- **Aspect ratios**: Standard + 1:4, 4:1, 1:8, 8:1

### Nano Banana Pro (Preview)

- **ID**: `gemini-3-pro-image-preview`
- **Best for**: Professional asset production, complex instructions, studio-quality 4K visuals
- **Capabilities**: Text-to-image, image editing, 4K resolution, Google Search grounding, Thinking process
- **Resolutions**: 1K, 2K, 4K
- **Max reference images**: 5 high fidelity, 14 total

### Gemini 3 Pro (Discontinuing)

- **ID**: `gemini-3-pro-preview`
- **Note**: Being replaced by Gemini 3.1 Pro

---

## Gemini 2.5 Family

### Gemini 2.5 Flash (Stable)

- **ID**: `gemini-2.5-flash`
- **Best for**: Price-performance, low-latency high-volume reasoning tasks
- **Capabilities**: Text, code, reasoning, multimodal, function calling

### Nano Banana (Stable)

- **ID**: `gemini-2.5-flash-image`
- **Best for**: Fast creative image generation/editing workflows
- **Capabilities**: Text-to-image, image editing, 1024px resolution
- **Max input images**: 3

### Gemini 2.5 Flash-Lite (Stable)

- **ID**: `gemini-2.5-flash-lite`
- **Best for**: Fastest, most budget-friendly multimodal tasks

### Gemini 2.5 Pro (Stable)

- **ID**: `gemini-2.5-pro`
- **Best for**: Most advanced complex tasks, deep reasoning and coding

---

## Audio Models

### Gemini 2.5 Flash Live Preview

- **ID**: `gemini-2.5-flash-native-audio-preview-12-2025`
- **Best for**: Real-time conversational agents, sub-second native audio streaming
- **API**: Live API (WebSocket)

### Gemini 2.5 Flash TTS Preview

- **ID**: `gemini-2.5-flash-preview-tts`
- **Best for**: Controllable text-to-speech, low-latency, real-time assistants

### Gemini 2.5 Pro TTS Preview

- **ID**: `gemini-2.5-pro-preview-tts`
- **Best for**: High-fidelity speech, podcasts, audiobooks

### Lyria Experimental

- **ID**: `lyria-realtime-exp`
- **Best for**: Music generation with granular control over instruments, BPM, compositions

---

## Generative Media Models

### Veo 3.1 Preview

- **ID**: `veo-3.1-generate-preview`
- **Best for**: Cinematic video generation with synchronized audio

### Imagen 4

- **ID**: `imagen-4.0-generate-001`
- **Best for**: Text-to-image, fast/ultra-fast generation, up to 2K resolution
- **Note**: Standalone image model (not via generateContent)

---

## Tool and Agent Models

### Computer Use Preview

- **ID**: `gemini-2.5-computer-use-preview-10-2025`
- **Best for**: Automating browser tasks — clicking, typing, navigating

### Gemini Deep Research Preview

- **ID**: `deep-research-pro-preview-12-2025`
- **Best for**: Multi-step research across hundreds of sources, cited reports

---

## Specialized Task Models

### Gemini Embeddings

- **ID**: `gemini-embedding-001`
- **Best for**: Semantic search, classification, clustering, RAG
- **Output**: High-dimensional vectors, configurable dimensions

### Gemini Robotics Preview

- **ID**: `gemini-robotics-er-1.5-preview`
- **Best for**: Physical space understanding, multi-step robotic planning

---

## Version Naming Patterns

| Type | Pattern | Description |
|------|---------|-------------|
| **Stable** | `gemini-2.5-flash` | Specific stable model, rarely changes. Use for production. |
| **Preview** | `gemini-2.5-flash-preview-09-2025` | Billing enabled, stricter rate limits, 2-week deprecation notice. |
| **Latest** | `gemini-flash-latest` | Points to latest release, hot-swapped with 2-week notice. |
| **Experimental** | `gemini-*-exp-*` | Not for production, restrictive rate limits, may disappear. |

## Deprecated Models

| Model | Status |
|-------|--------|
| Gemini 2.0 Flash | Deprecated |
| Gemini 2.0 Flash-Lite | Deprecated |
