---
name: gemini-embedding-2
description: >
  Build profitable tools and integrate Google Gemini Embedding 2 API for multimodal
  embeddings (text, images, video, audio, PDFs) in a unified vector space. Covers
  semantic search, RAG systems, classification, clustering, recommendation engines,
  and cross-modal retrieval with Python and TypeScript examples. Use when building
  embedding-based features, integrating Gemini embeddings, choosing task types,
  selecting dimensions, implementing vector search, creating RAG pipelines,
  building recommendation systems, or working with multimodal content retrieval.
  Triggers on "Gemini embedding", "embeddings API", "vector search", "semantic search",
  "RAG pipeline", "embed content", "embedding dimensions", "retrieval augmented generation",
  "cross-modal search", "multimodal embeddings", "cosine similarity", "vector database".
---

# Gemini Embedding 2

Build and integrate multimodal embedding systems using Google Gemini Embedding 2.

## Models

| Model | Modalities | Max Input | Dimensions | Status |
|-------|-----------|-----------|------------|--------|
| `gemini-embedding-2-preview` | Text, Image, Video, Audio, PDF | 8,192 tokens | 128–3,072 | Preview |
| `gemini-embedding-001` | Text only | 2,048 tokens | 128–3,072 | Stable/GA |

Embedding spaces between models are **incompatible** — re-embed all data when switching models.

## What You Can Build

| Product | Task Type | Revenue Model |
|---------|-----------|---------------|
| **Semantic search engine** | RETRIEVAL_QUERY + RETRIEVAL_DOCUMENT | SaaS subscription |
| **RAG chatbot / knowledge base** | RETRIEVAL_QUERY + RETRIEVAL_DOCUMENT | Per-query pricing |
| **Content recommendation engine** | SEMANTIC_SIMILARITY | Engagement-based |
| **Duplicate/plagiarism detector** | SEMANTIC_SIMILARITY | Per-scan pricing |
| **Auto-categorization system** | CLASSIFICATION | API usage |
| **Visual product search** | Multimodal (image+text) | E-commerce integration |
| **Video/audio content search** | Multimodal (video/audio) | Media platform |
| **Fact-checking tool** | FACT_VERIFICATION | Subscription |
| **Code search engine** | CODE_RETRIEVAL_QUERY | Developer tool SaaS |
| **Document clustering/topic discovery** | CLUSTERING | Analytics platform |

## Quick Start

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(api_key="YOUR_API_KEY")

result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents="Your text here",
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",
        output_dimensionality=768,
    ),
)
embedding = result.embeddings[0].values
```

### TypeScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: "YOUR_API_KEY" });

const response = await ai.models.embedContent({
  model: "gemini-embedding-2-preview",
  contents: "Your text here",
  taskType: "RETRIEVAL_DOCUMENT",
  outputDimensionality: 768,
});
const embedding = response.embeddings[0].values;
```

## Task Types

Choose the right task type — it optimizes the embedding for your use case:

| Task Type | Use For | Pairing |
|-----------|---------|---------|
| `RETRIEVAL_DOCUMENT` | Index documents/articles/pages | Pair with RETRIEVAL_QUERY |
| `RETRIEVAL_QUERY` | Search queries | Pair with RETRIEVAL_DOCUMENT |
| `SEMANTIC_SIMILARITY` | Compare text similarity | Symmetric (same for both sides) |
| `CLASSIFICATION` | Categorize by preset labels | Symmetric |
| `CLUSTERING` | Group similar content | Symmetric |
| `QUESTION_ANSWERING` | Q&A system queries | Pair with RETRIEVAL_DOCUMENT |
| `FACT_VERIFICATION` | Fact-checking queries | Pair with RETRIEVAL_DOCUMENT |
| `CODE_RETRIEVAL_QUERY` | Natural language code search | Pair with RETRIEVAL_DOCUMENT |

**Default rule:** When uncertain, use `RETRIEVAL_QUERY`.

**Asymmetric vs Symmetric:**
- Retrieval tasks are **asymmetric** — use different task types for queries vs documents
- Similarity/classification/clustering are **symmetric** — use the same type for both sides

## Dimensions

Matryoshka Representation Learning enables truncation without re-training:

| Dimensions | Storage | Quality | Best For |
|-----------|---------|---------|----------|
| 768 | 75% savings | Near-peak | Cost-sensitive, large-scale |
| 1,536 | 50% savings | High | Balanced |
| 3,072 | Baseline | Maximum | Quality-critical |

Normalize when using dimensions below 3,072:
```python
import numpy as np
normed = embedding / np.linalg.norm(embedding)
```

## Multimodal Input Limits

| Modality | Limit | Formats |
|----------|-------|---------|
| Text | 8,192 tokens | Plain text |
| Image | 6 per request | PNG, JPEG |
| Video | 128 seconds | MP4, MOV |
| Audio | 80 seconds | MP3, WAV |
| PDF | 6 pages | application/pdf |

Interleaved input (e.g., image + text together) returns one aggregated embedding.
Separate entries return separate embeddings.

## Integration Patterns

For complete code examples and integration patterns:

- **API reference (Python + TypeScript)**: [api-reference.md](references/api-reference.md)
  - REST API, batch processing, multimodal examples, error handling
- **Build patterns (RAG, search, vector DBs)**: [build-patterns.md](references/build-patterns.md)
  - Semantic search, RAG pipeline, ChromaDB/Pinecone integration, caching, production tips

## Cost Optimization

- **Test at 768 dimensions** — scale up only if quality insufficient
- **Batch API**: 50% cost reduction for bulk processing
- **Cache embeddings** — hash content to avoid re-embedding identical inputs
- **Free tier**: 60 requests/minute
- Use `gemini-embedding-001` for text-only workloads (stable, lower latency)

## Similarity Metric

Always use **cosine similarity** (range: -1 to 1):
```python
from sklearn.metrics.pairwise import cosine_similarity
score = cosine_similarity([emb_a], [emb_b])[0][0]
```

## Google Cloud Integration

Compatible vector stores:
- **Google**: BigQuery, AlloyDB, Cloud SQL, Vertex AI Vector Search
- **Third-party**: ChromaDB, Qdrant, Weaviate, Pinecone, Milvus
