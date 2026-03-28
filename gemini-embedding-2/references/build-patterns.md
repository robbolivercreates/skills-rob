# Gemini Embedding 2 — Build Patterns

Practical patterns for building profitable tools with embeddings.

## Table of Contents

1. [Semantic Search Engine](#semantic-search-engine)
2. [RAG Pipeline](#rag-pipeline)
3. [Visual Product Search](#visual-product-search)
4. [Content Recommendation Engine](#content-recommendation-engine)
5. [Auto-Classification System](#auto-classification-system)
6. [Duplicate Detection](#duplicate-detection)
7. [Vector Database Integration](#vector-database-integration)
8. [Embedding Cache](#embedding-cache)
9. [Production Tips](#production-tips)

---

## Semantic Search Engine

Index documents with RETRIEVAL_DOCUMENT, search with RETRIEVAL_QUERY.

### Python
```python
import numpy as np
from google import genai
from google.genai import types
from sklearn.metrics.pairwise import cosine_similarity

client = genai.Client(api_key="YOUR_API_KEY")
DIM = 768

def embed_documents(docs: list[str]) -> list[list[float]]:
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=docs,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=DIM,
        ),
    )
    return [e.values for e in result.embeddings]

def search(query: str, doc_embeddings: list, documents: list[str], top_k=5):
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=DIM,
        ),
    )
    query_emb = result.embeddings[0].values
    scores = cosine_similarity([query_emb], doc_embeddings)[0]
    top_idx = np.argsort(scores)[::-1][:top_k]
    return [(documents[i], scores[i]) for i in top_idx]
```

### TypeScript
```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: "YOUR_API_KEY" });
const DIM = 768;

async function embedDocuments(docs: string[]): Promise<number[][]> {
  const result = await ai.models.embedContent({
    model: "gemini-embedding-2-preview",
    contents: docs,
    taskType: "RETRIEVAL_DOCUMENT",
    outputDimensionality: DIM,
  });
  return result.embeddings.map((e) => e.values);
}

async function search(query: string, docEmbeddings: number[][], docs: string[], topK = 5) {
  const result = await ai.models.embedContent({
    model: "gemini-embedding-2-preview",
    contents: query,
    taskType: "RETRIEVAL_QUERY",
    outputDimensionality: DIM,
  });
  const queryEmb = result.embeddings[0].values;

  const scores = docEmbeddings.map((docEmb) => cosineSimilarity(queryEmb, docEmb));
  const ranked = scores
    .map((score, i) => ({ doc: docs[i], score }))
    .sort((a, b) => b.score - a.score)
    .slice(0, topK);
  return ranked;
}

function cosineSimilarity(a: number[], b: number[]): number {
  const dot = a.reduce((sum, val, i) => sum + val * b[i], 0);
  const magA = Math.sqrt(a.reduce((sum, val) => sum + val * val, 0));
  const magB = Math.sqrt(b.reduce((sum, val) => sum + val * val, 0));
  return dot / (magA * magB);
}
```

---

## RAG Pipeline

Retrieve relevant context, then generate answers with a Gemini generative model.

### Python
```python
from google import genai
from google.genai import types
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

client = genai.Client(api_key="YOUR_API_KEY")

# 1. Build knowledge base (run once)
knowledge_base = [
    "Your company returns policy allows returns within 30 days...",
    "Shipping takes 3-5 business days for domestic orders...",
    # ... more documents
]

kb_result = client.models.embed_content(
    model="gemini-embedding-2-preview",
    contents=knowledge_base,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",
        output_dimensionality=768,
    ),
)
kb_embeddings = [e.values for e in kb_result.embeddings]

# 2. Answer questions with retrieved context
def rag_answer(question: str, top_k=3) -> str:
    # Embed the question
    q_result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=question,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768,
        ),
    )
    q_emb = q_result.embeddings[0].values

    # Find top-k relevant documents
    scores = cosine_similarity([q_emb], kb_embeddings)[0]
    top_idx = np.argsort(scores)[::-1][:top_k]
    context = "\n\n".join(knowledge_base[i] for i in top_idx)

    # Generate answer with context
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer based only on the context above.",
    )
    return response.text
```

---

## Visual Product Search

Search products by image — users upload a photo, find visually similar items.

### Python
```python
from google.genai import types

# Index product catalog (image + text description = richer embedding)
def embed_product(image_path: str, description: str):
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=[
            description,
            types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
        ],
    )
    return result.embeddings[0].values

# Search by image
def search_by_image(query_image_path: str, product_embeddings, products, top_k=5):
    with open(query_image_path, "rb") as f:
        query_bytes = f.read()

    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=[
            types.Part.from_bytes(data=query_bytes, mime_type="image/jpeg"),
        ],
    )
    query_emb = result.embeddings[0].values
    scores = cosine_similarity([query_emb], product_embeddings)[0]
    top_idx = np.argsort(scores)[::-1][:top_k]
    return [(products[i], scores[i]) for i in top_idx]
```

---

## Content Recommendation Engine

Find similar content using SEMANTIC_SIMILARITY (symmetric pairing).

### Python
```python
def build_recommendation_index(articles: list[str]):
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=articles,
        config=types.EmbedContentConfig(
            task_type="SEMANTIC_SIMILARITY",
            output_dimensionality=768,
        ),
    )
    return [e.values for e in result.embeddings]

def recommend(current_article_idx: int, all_embeddings, articles, top_k=5):
    current_emb = all_embeddings[current_article_idx]
    scores = cosine_similarity([current_emb], all_embeddings)[0]
    # Exclude current article
    scores[current_article_idx] = -1
    top_idx = np.argsort(scores)[::-1][:top_k]
    return [(articles[i], scores[i]) for i in top_idx]
```

---

## Auto-Classification System

Classify content into predefined categories.

### Python
```python
def classify(text: str, categories: list[str]) -> str:
    # Embed the text
    text_result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=text,
        config=types.EmbedContentConfig(
            task_type="CLASSIFICATION",
            output_dimensionality=768,
        ),
    )
    text_emb = text_result.embeddings[0].values

    # Embed category labels
    cat_result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=categories,
        config=types.EmbedContentConfig(
            task_type="CLASSIFICATION",
            output_dimensionality=768,
        ),
    )
    cat_embs = [e.values for e in cat_result.embeddings]

    # Find closest category
    scores = cosine_similarity([text_emb], cat_embs)[0]
    return categories[np.argmax(scores)]

# Usage
label = classify(
    "The stock market dropped 5% today amid inflation concerns",
    ["Technology", "Finance", "Sports", "Health", "Entertainment"],
)
# Returns: "Finance"
```

---

## Duplicate Detection

Detect near-duplicate content using a similarity threshold.

### Python
```python
def find_duplicates(texts: list[str], threshold=0.92) -> list[tuple[int, int, float]]:
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=texts,
        config=types.EmbedContentConfig(
            task_type="SEMANTIC_SIMILARITY",
            output_dimensionality=768,
        ),
    )
    embeddings = [e.values for e in result.embeddings]
    sim_matrix = cosine_similarity(embeddings)

    duplicates = []
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            if sim_matrix[i][j] >= threshold:
                duplicates.append((i, j, sim_matrix[i][j]))
    return duplicates
```

---

## Vector Database Integration

### ChromaDB

```python
import chromadb

chroma = chromadb.PersistentClient(path="./chroma_db")
collection = chroma.get_or_create_collection("products")

# Index
for i, doc in enumerate(documents):
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=doc,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=768,
        ),
    )
    collection.add(
        embeddings=[result.embeddings[0].values],
        documents=[doc],
        ids=[f"doc_{i}"],
        metadatas=[{"source": "catalog"}],
    )

# Search
def chroma_search(query: str, n_results=5):
    q_result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768,
        ),
    )
    return collection.query(
        query_embeddings=[q_result.embeddings[0].values],
        n_results=n_results,
    )
```

### Pinecone

```python
from pinecone import Pinecone

pc = Pinecone(api_key="YOUR_PINECONE_KEY")
index = pc.Index("products")

# Upsert
vectors = []
for i, doc in enumerate(documents):
    result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=doc,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT",
            output_dimensionality=768,
        ),
    )
    vectors.append({
        "id": f"doc_{i}",
        "values": result.embeddings[0].values,
        "metadata": {"text": doc},
    })
index.upsert(vectors=vectors)

# Query
def pinecone_search(query: str, top_k=5):
    q_result = client.models.embed_content(
        model="gemini-embedding-2-preview",
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768,
        ),
    )
    return index.query(
        vector=q_result.embeddings[0].values,
        top_k=top_k,
        include_metadata=True,
    )
```

---

## Embedding Cache

Avoid re-embedding identical content:

```python
import hashlib
import json

class EmbeddingCache:
    def __init__(self, cache_path="embedding_cache.json"):
        self.cache_path = cache_path
        try:
            with open(cache_path) as f:
                self.cache = json.load(f)
        except FileNotFoundError:
            self.cache = {}

    def get_or_embed(self, content: str, task_type="RETRIEVAL_DOCUMENT", dim=768):
        key = hashlib.sha256(f"{content}:{task_type}:{dim}".encode()).hexdigest()
        if key in self.cache:
            return self.cache[key]

        result = client.models.embed_content(
            model="gemini-embedding-2-preview",
            contents=content,
            config=types.EmbedContentConfig(
                task_type=task_type,
                output_dimensionality=dim,
            ),
        )
        embedding = result.embeddings[0].values
        self.cache[key] = embedding
        self.save()
        return embedding

    def save(self):
        with open(self.cache_path, "w") as f:
            json.dump(self.cache, f)
```

---

## Production Tips

| Area | Recommendation |
|------|----------------|
| **Dimensions** | Start with 768; only increase if quality metrics suffer |
| **Batching** | Embed multiple texts per request to reduce API calls |
| **Normalization** | Normalize vectors when using dimensions below 3,072 |
| **Task type consistency** | Always use the same task type + dimension for a given index |
| **Re-indexing** | Re-embed everything if changing model, task type, or dimensions |
| **Rate limiting** | Implement exponential backoff (free tier: 60 req/min) |
| **Chunking** | Split long documents into 500-1000 token chunks with overlap |
| **Video segments** | Chunk videos >128s into overlapping segments |
| **Monitoring** | Track embedding latency, cache hit rate, and search relevance |
| **Cost** | Use Batch API for bulk operations (50% cheaper) |
