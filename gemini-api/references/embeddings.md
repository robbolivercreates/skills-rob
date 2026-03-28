# Embeddings Reference

## Table of Contents

- [Overview](#overview)
- [Generating Embeddings](#generating-embeddings)
- [Batch Embeddings](#batch-embeddings)
- [Task Types](#task-types)
- [Controlling Dimensions](#controlling-dimensions)
- [Use Cases](#use-cases)

---

## Overview

Gemini Embeddings generate high-dimensional vectors for semantic search, classification, clustering, and RAG. The model is `gemini-embedding-001`.

For managed RAG, consider the [File Search](https://ai.google.dev/gemini-api/docs/file-search) tool.

---

## Generating Embeddings

### Python

```python
from google import genai

client = genai.Client()

result = client.models.embed_content(
    model="gemini-embedding-001",
    contents="What is the meaning of life?"
)
print(result.embeddings)
```

### JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const response = await ai.models.embedContent({
    model: "gemini-embedding-001",
    contents: "What is the meaning of life?",
});
console.log(response.embeddings);
```

### REST

```bash
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:embedContent" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -d '{"model": "models/gemini-embedding-001", "content": {"parts": [{"text": "What is the meaning of life?"}]}}'
```

---

## Batch Embeddings

Process multiple texts at once:

### Python

```python
result = client.models.embed_content(
    model="gemini-embedding-001",
    contents=[
        "What is the meaning of life?",
        "What is the purpose of existence?",
        "How do I bake a cake?",
    ]
)
for embedding in result.embeddings:
    print(embedding)
```

### JavaScript

```javascript
const response = await ai.models.embedContent({
    model: "gemini-embedding-001",
    contents: [
        "What is the meaning of life?",
        "What is the purpose of existence?",
        "How do I bake a cake?",
    ],
});
console.log(response.embeddings);
```

---

## Task Types

Optimize embeddings by specifying the intended use:

| Task Type | Description |
|-----------|-------------|
| `RETRIEVAL_QUERY` | Query text for search |
| `RETRIEVAL_DOCUMENT` | Document text being indexed |
| `SEMANTIC_SIMILARITY` | Comparing text similarity |
| `CLASSIFICATION` | Text classification |
| `CLUSTERING` | Grouping similar texts |
| `QUESTION_ANSWERING` | Question text in Q&A |
| `FACT_VERIFICATION` | Text for fact checking |
| `CODE_RETRIEVAL_QUERY` | Code search queries |

### Python

```python
from google.genai import types

result = client.models.embed_content(
    model="gemini-embedding-001",
    contents="What is the meaning of life?",
    config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY")
)
```

---

## Controlling Dimensions

Reduce dimensions for storage efficiency (with quality trade-off):

### Python

```python
result = client.models.embed_content(
    model="gemini-embedding-001",
    contents="What is the meaning of life?",
    config=types.EmbedContentConfig(output_dimensionality=256)
)
```

Default dimensionality varies by model. Smaller dimensions = faster search, less storage, but potentially lower quality.

---

## Use Cases

| Use Case | Task Type | Example |
|----------|-----------|---------|
| **Semantic search** | `RETRIEVAL_QUERY` + `RETRIEVAL_DOCUMENT` | Find relevant docs for a query |
| **Clustering** | `CLUSTERING` | Group similar support tickets |
| **Classification** | `CLASSIFICATION` | Categorize text by topic |
| **RAG** | `RETRIEVAL_QUERY` + `RETRIEVAL_DOCUMENT` | Ground LLM responses in your data |
| **Recommendation** | `SEMANTIC_SIMILARITY` | Find similar items |
