# Gemini API Pricing Reference

> **Fonte oficial**: [ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)
> **Atualizado**: Março 2026 — Preços podem mudar; confirme sempre na fonte oficial.

## Table of Contents

- [Planos (Free / Paid / Enterprise)](#planos)
- [Gemini 3 — Modelos de Texto](#gemini-3--modelos-de-texto)
- [Gemini 3 — Modelos de Imagem (Nano Banana)](#gemini-3--modelos-de-imagem-nano-banana)
- [Gemini 2.5 — Modelos de Texto](#gemini-25--modelos-de-texto)
- [Gemini 2.5 — Modelos de Imagem e Áudio](#gemini-25--modelos-de-imagem-e-áudio)
- [Modelos de Mídia Generativa](#modelos-de-mídia-generativa)
- [Embeddings](#embeddings)
- [Ferramentas (Tools)](#ferramentas-tools)
- [Dicas de Redução de Custo](#dicas-de-redução-de-custo)

---

## Planos

| Plano | Para quem | Rate Limits | Dados usados para treino |
|-------|-----------|-------------|--------------------------|
| **Free** | Devs e projetos pequenos | Limitado | Sim |
| **Paid** | Produção, volumes maiores | Maior | Não |
| **Enterprise** | Grande escala (via Vertex AI) | Provisionado | Não |

**Batch API**: 50% de desconto em relação ao preço standard (turnaround de até 24h).

---

## Gemini 3 — Modelos de Texto

### Gemini 3.1 Pro Preview
`gemini-3.1-pro-preview` — Inteligência avançada, agentes, vibe coding.

| Tier | Input | Output | Context Caching |
|------|-------|--------|-----------------|
| **Free** | Disponível | Disponível | — |
| **Paid** | Consultar pricing page | Consultar pricing page | Disponível |
| **Batch** | −50% | −50% | — |

### Gemini 3 Flash Preview
`gemini-3-flash-preview` — Performance frontier com velocidade.

| Tier | Input | Output |
|------|-------|--------|
| **Free** | Disponível | Disponível |
| **Paid** | Consultar pricing page | Consultar pricing page |
| **Batch** | −50% | −50% |

> 🔍 Google Search Grounding: cobrado por query individual realizada.

### Gemini 3.1 Flash-Lite Preview
`gemini-3.1-flash-lite-preview` — Mais econômico da família 3, agentic tasks em volume.

| Tier | Input | Output |
|------|-------|--------|
| **Free** | Disponível | Disponível |
| **Paid** | Consultar pricing page | Consultar pricing page |

---

## Gemini 3 — Modelos de Imagem (Nano Banana)

### Nano Banana 2 — Gemini 3.1 Flash Image Preview 🍌
`gemini-3.1-flash-image-preview` — Go-to para imagens: melhor custo/performance.

**Imagens de saída** são precificadas a **$60 / 1M tokens**:

| Resolução | Tokens | Custo por imagem |
|-----------|--------|-----------------|
| 512px (0.5K) | 747 | **~$0.045** |
| 1024×1024px (1K) | 1.120 | **~$0.067** |
| 2048×2048px (2K) | 1.680 | **~$0.101** |
| 4096×4096px (4K) | 2.520 | **~$0.151** |

> 🔍 Google Search/Image Search Grounding: cobrado por query individual.

### Nano Banana Pro — Gemini 3 Pro Image Preview 🍌
`gemini-3-pro-image-preview` — Asset production profissional, 4K, Thinking mode.

**Imagens de saída** são precificadas a **$120 / 1M tokens**:

| Resolução | Tokens | Custo por imagem |
|-----------|--------|-----------------|
| 1K–2K (até 2048×2048px) | 1.120 | **~$0.134** |
| 4K (até 4096×4096px) | 2.000 | **~$0.24** |

**Imagens de entrada**: 560 tokens = ~$0.0011 por imagem de input.

> Texto input/output precificado igual ao Gemini 3 Pro.

---

## Gemini 2.5 — Modelos de Texto

### Gemini 2.5 Pro
`gemini-2.5-pro` — Coding e reasoning complexo.

| Tier | Disponibilidade |
|------|----------------|
| **Free** | Sim |
| **Paid** | Sim |
| **Batch** | Sim (−50%) |

### Gemini 2.5 Flash
`gemini-2.5-flash` — Melhor custo-benefício, 1M token context, thinking budgets.

| Tier | Disponibilidade |
|------|----------------|
| **Free** | Sim |
| **Paid** | Sim |
| **Batch** | Sim (−50%) |

### Gemini 2.5 Flash-Lite
`gemini-2.5-flash-lite` — Mais barato e mais rápido da família 2.5, uso em escala.

| Tier | Disponibilidade |
|------|----------------|
| **Free** | Sim |
| **Paid** | Sim |
| **Batch** | Sim (−50%) |

---

## Gemini 2.5 — Modelos de Imagem e Áudio

### Nano Banana — Gemini 2.5 Flash Image 🍌
`gemini-2.5-flash-image` — Geração rápida, eficiente, 1024px.

**Imagens de saída** precificadas a **$30 / 1M tokens**:

| Resolução | Tokens | Custo por imagem |
|-----------|--------|-----------------|
| 1024×1024px | 1.290 | **~$0.039** |

> Texto input/output precificado igual ao Gemini 2.5 Flash.

### Gemini 2.5 Flash Native Audio (Live API)
`gemini-2.5-flash-native-audio-preview-12-2025` — Áudio nativo em tempo real.

- Precificação por tokens de áudio (input e output)
- Consultar pricing page para valores exatos de áudio tokens

### Gemini 2.5 Flash TTS Preview
`gemini-2.5-flash-preview-tts` — Text-to-speech, baixa latência.

- Cobrado por tokens de áudio de saída

### Gemini 2.5 Pro TTS Preview
`gemini-2.5-pro-preview-tts` — TTS alta fidelidade (podcasts, audiobooks).

- Cobrado por tokens de áudio de saída

---

## Modelos de Mídia Generativa

| Modelo | IDs | Disponibilidade |
|--------|-----|----------------|
| **Imagen 4** | `imagen-4.0-generate-001`, `imagen-4.0-ultra-generate-001`, `imagen-4.0-fast-generate-001` | Paid only |
| **Veo 3.1** | `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview` | Paid only |
| **Veo 3** | `veo-3.0-generate-001`, `veo-3.0-fast-generate-001` | Paid only |
| **Veo 2** | `veo-2.0-generate-001` | Paid only |

> Vídeo é cobrado por segundo de vídeo gerado. Consulte pricing page para valores.

---

## Embeddings

### Gemini Embedding
`gemini-embedding-001` — Busca semântica, RAG, classificação.

| Tier | Disponibilidade |
|------|----------------|
| **Free** | Sim |
| **Paid** | Sim |
| **Batch** | Sim (−50%) |

---

## Ferramentas (Tools)

Tools têm preços próprios, cobrados além do modelo:

| Tool | Modelo Compatível | Preço |
|------|------------------|-------|
| **Google Search** | Vários modelos | Por query realizada |
| **Google Maps** | Vários modelos | Consultar [Maps pricing](https://ai.google.dev/gemini-api/docs/maps-grounding#pricing_and_rate_limits) |
| **Code Execution** | Vários modelos | Consultar [docs](https://ai.google.dev/gemini-api/docs/code-execution#billing) |
| **File Search** | Vários modelos | Consultar [docs](https://ai.google.dev/gemini-api/docs/file-search#pricing) |
| **Computer Use** | `gemini-2.5-computer-use-preview-10-2025` | Consultar pricing page |

> 🔍 **Dynamic Retrieval**: Com Google Search, só são cobradas requests que retornam ao menos 1 resultado de grounding. Custos do Gemini sempre se aplicam.

---

## Dicas de Redução de Custo

| Estratégia | Economia |
|-----------|---------|
| **Batch API** | 50% de desconto no preço standard |
| **Context Caching** | Cache de tokens repetidos entre requests (paid only) |
| **Modelos Flash-Lite** | Menor custo por token para tarefas simples |
| **Dynamic Retrieval** | Paga Google Search só quando realmente usada |
| **Menor resolução de imagem** | Ex: 512px vs 4K = ~3.4x mais barato por imagem |
| **Thinking budget controlado** | Limitar thinking tokens reduz custo em modelos com reasoning |

---

> 💡 **Google AI Studio**: sempre gratuito em todas as regiões disponíveis.
> 💡 **Vertex AI**: preços diferentes — consulte [Vertex AI pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing).
