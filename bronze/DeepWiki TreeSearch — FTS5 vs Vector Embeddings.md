---
title: "FTS5 vs Vector Embeddings"
source: "https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings"
captured: "d0df2cd9ce36"
author:
published:
created: 2026-12-10
description: "This page compares TreeSearch's FTS5 keyword-based retrieval approach with traditional vector embedding-based Retrieval-Augmented Generation (RAG) systems. It explains the fundamental architectural di"
tags:
  - "clippings"
  - "clippings"
---
[DeepWiki](https://deepwiki.com/)

Index your code with

Devin

Last indexed: 13 March 2026 ([cad5eb](https://github.com/shibing624/TreeSearch/commits/cad5eb88))

- [Overview](https://deepwiki.com/shibing624/TreeSearch/1-overview)
- [Getting Started](https://deepwiki.com/shibing624/TreeSearch/2-getting-started)
- [Installation](https://deepwiki.com/shibing624/TreeSearch/2.1-installation)
- [Quick Start Guide](https://deepwiki.com/shibing624/TreeSearch/2.2-quick-start-guide)
- [Basic Usage Examples](https://deepwiki.com/shibing624/TreeSearch/2.3-basic-usage-examples)
- [Core Concepts](https://deepwiki.com/shibing624/TreeSearch/3-core-concepts)
- [Document Tree Structure](https://deepwiki.com/shibing624/TreeSearch/3.1-document-tree-structure)
- [FTS5 vs Vector Embeddings](https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings)
- [Structure-Aware Retrieval](https://deepwiki.com/shibing624/TreeSearch/3.3-structure-aware-retrieval)
- [API Reference](https://deepwiki.com/shibing624/TreeSearch/4-api-reference)
- [TreeSearch Class](https://deepwiki.com/shibing624/TreeSearch/4.1-treesearch-class)
- [Indexing API](https://deepwiki.com/shibing624/TreeSearch/4.2-indexing-api)
- [Search API](https://deepwiki.com/shibing624/TreeSearch/4.3-search-api)
- [Document and Tree API](https://deepwiki.com/shibing624/TreeSearch/4.4-document-and-tree-api)
- [FTS5Index API](https://deepwiki.com/shibing624/TreeSearch/4.5-fts5index-api)
- [Configuration API](https://deepwiki.com/shibing624/TreeSearch/4.6-configuration-api)
- [Indexing System](https://deepwiki.com/shibing624/TreeSearch/5-indexing-system)
- [Parser Registry and Dispatch](https://deepwiki.com/shibing624/TreeSearch/5.1-parser-registry-and-dispatch)
- [Supported File Formats](https://deepwiki.com/shibing624/TreeSearch/5.2-supported-file-formats)
- [Tree Building and Structure Detection](https://deepwiki.com/shibing624/TreeSearch/5.3-tree-building-and-structure-detection)
- [Incremental Indexing](https://deepwiki.com/shibing624/TreeSearch/5.4-incremental-indexing)
- [Node Summarization and Thinning](https://deepwiki.com/shibing624/TreeSearch/5.5-node-summarization-and-thinning)
- [Search System](https://deepwiki.com/shibing624/TreeSearch/6-search-system)
- [Search Pipeline Overview](https://deepwiki.com/shibing624/TreeSearch/6.1-search-pipeline-overview)
- [PreFilter Protocol and Implementations](https://deepwiki.com/shibing624/TreeSearch/6.2-prefilter-protocol-and-implementations)
- [GrepFilter and Code Search](https://deepwiki.com/shibing624/TreeSearch/6.3-grepfilter-and-code-search)
- [FTS5 Scoring and BM25](https://deepwiki.com/shibing624/TreeSearch/6.4-fts5-scoring-and-bm25)
- [Result Merging Strategies](https://deepwiki.com/shibing624/TreeSearch/6.5-result-merging-strategies)
- [Storage and Persistence](https://deepwiki.com/shibing624/TreeSearch/7-storage-and-persistence)
- [FTS5Index and SQLite Schema](https://deepwiki.com/shibing624/TreeSearch/7.1-fts5index-and-sqlite-schema)
- [In-Memory vs Persistent Mode](https://deepwiki.com/shibing624/TreeSearch/7.2-in-memory-vs-persistent-mode)
- [Document Persistence and Loading](https://deepwiki.com/shibing624/TreeSearch/7.3-document-persistence-and-loading)
- [Configuration](https://deepwiki.com/shibing624/TreeSearch/8-configuration)
- [Configuration Priority and Management](https://deepwiki.com/shibing624/TreeSearch/8.1-configuration-priority-and-management)
- [Configuration Parameters Reference](https://deepwiki.com/shibing624/TreeSearch/8.2-configuration-parameters-reference)
- [Advanced Topics](https://deepwiki.com/shibing624/TreeSearch/9-advanced-topics)
- [Creating Custom Parsers](https://deepwiki.com/shibing624/TreeSearch/9.1-creating-custom-parsers)
- [Creating Custom PreFilters](https://deepwiki.com/shibing624/TreeSearch/9.2-creating-custom-prefilters)
- [Performance Tuning](https://deepwiki.com/shibing624/TreeSearch/9.3-performance-tuning)
- [CJK Language Support](https://deepwiki.com/shibing624/TreeSearch/9.4-cjk-language-support)
- [Benchmarks and Performance](https://deepwiki.com/shibing624/TreeSearch/10-benchmarks-and-performance)
- [QASPER Benchmark Results](https://deepwiki.com/shibing624/TreeSearch/10.1-qasper-benchmark-results)
- [CodeSearchNet Benchmark Results](https://deepwiki.com/shibing624/TreeSearch/10.2-codesearchnet-benchmark-results)
- [Performance Characteristics](https://deepwiki.com/shibing624/TreeSearch/10.3-performance-characteristics)
- [Command Line Interface](https://deepwiki.com/shibing624/TreeSearch/11-command-line-interface)
- [FAQ and Troubleshooting](https://deepwiki.com/shibing624/TreeSearch/12-faq-and-troubleshooting)

## FTS5 vs Vector Embeddings

Relevant source files
- [README.md](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1)
- [README\_ZH.md](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1)
- [examples/benchmark/codesearchnet\_benchmark.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/codesearchnet_benchmark.py)
- [examples/benchmark/qasper\_benchmark.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py)

## Purpose and Scope

This page compares TreeSearch's FTS5 keyword-based retrieval approach with traditional vector embedding-based Retrieval-Augmented Generation (RAG) systems. It explains the fundamental architectural differences, performance characteristics, and trade-offs between the two approaches, supported by benchmark results on academic paper QA (QASPER) and code search (CodeSearchNet) datasets.

For information about how TreeSearch's search pipeline works specifically, see [Search Pipeline Overview](https://deepwiki.com/shibing624/TreeSearch/6.1-search-pipeline-overview). For details on FTS5 implementation, see [FTS5 Scoring and BM25](https://deepwiki.com/shibing624/TreeSearch/6.4-fts5-scoring-and-bm25).

**Sources**: [README.md69-90](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L69-L90) [README.md286-338](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L286-L338) [examples/benchmark/qasper\_benchmark.py1-801](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L1-L801)

---

## Architectural Differences

The fundamental difference between FTS5 and vector embedding approaches lies in how documents are preprocessed and represented.

### Document Preprocessing Pipeline Comparison

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-1.svg]]

**Key Differences**:

| Aspect | Vector Embeddings | TreeSearch FTS5 |
| --- | --- | --- |
| **Preprocessing** | Fixed-size chunking destroys structure | Structure-preserving tree building |
| **Representation** | Dense vectors (e.g., 512 dimensions) | Inverted index with tokens |
| **Storage** | In-memory numpy arrays or vector DB | SQLite database with FTS5 virtual tables |
| **Dependencies** | Embedding API + vector DB | SQLite only (zero external dependencies) |
| **Indexing Cost** | API calls for every chunk | Local computation only |

**Sources**: [examples/benchmark/qasper\_benchmark.py156-223](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L156-L223) [README.md75-91](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L75-L91)

---

## Chunking vs Structure Preservation

### Traditional RAG Chunking Approach

The embedding-based approach splits documents into fixed-size chunks, losing hierarchical structure:

![[bronze/attachments/FTS5 vs Vector Embeddings-2.svg]]

The `chunk_document_by_paragraph` function [examples/benchmark/qasper\_benchmark.py156-223](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L156-L223) splits papers into paragraph-based chunks with a maximum size (e.g., 512 tokens), but this approach:

- Loses heading hierarchy (no parent-child relationships)
- Breaks long sections into arbitrary fragments
- Cannot navigate between related sections
- Requires metadata tags to preserve minimal context

**Sources**: [examples/benchmark/qasper\_benchmark.py156-223](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L156-L223) [README.md71-72](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L71-L72)

### TreeSearch Structure Preservation

TreeSearch parses documents into hierarchical trees that preserve natural structure:

![[bronze/attachments/FTS5 vs Vector Embeddings-3.svg]]

The `build_index` function [treesearch/indexer.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/indexer.py) uses format-specific parsers to extract structure:

- **MarkdownParser**: Extracts H1-H6 headings
- **PythonParser**: Extracts classes and functions via AST
- **CodeParser**: Regex patterns for Java/Go/JS/C++

Each node retains:

- `title`: Section/function name
- `level`: Depth in hierarchy
- `text`: Content
- `line_start`, `line_end`: Source location
- `parent_node_id`: Hierarchical relationship

**Sources**: [README.md96-97](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L96-L97) [README\_ZH.md108-109](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1#L108-L109)

---

## Retrieval Mechanisms

The embedding approach uses cosine similarity between query and chunk embeddings:

![[bronze/attachments/FTS5 vs Vector Embeddings-4.svg]]

The `EmbeddingIndex.search` method [examples/benchmark/qasper\_benchmark.py296-329](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L296-L329) implements:

1. **Query Embedding**: Convert query to 512-dimensional vector via API call
2. **Similarity Computation**: Compute cosine similarity with all chunk embeddings
3. **Ranking**: Sort by similarity score, return top-K

**Pros**:

- Captures semantic similarity (synonyms, paraphrases)
- Works for natural language queries with different vocabulary

**Cons**:

- Requires expensive API calls for every query
- Loses exact keyword matching (e.g., variable names, technical terms)
- High latency (100-200ms per query)

**Sources**: [examples/benchmark/qasper\_benchmark.py229-330](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L229-L330) [examples/benchmark/codesearchnet\_benchmark.py205-277](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/codesearchnet_benchmark.py#L205-L277)

### FTS5 Keyword Matching

TreeSearch uses SQLite FTS5's BM25 algorithm for keyword-based ranking:

![[bronze/attachments/FTS5 vs Vector Embeddings-5.svg]]

The `FTS5Index.search` method [treesearch/fts.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/fts.py) implements:

1. **Tokenization**: Split query into tokens (CJK: jieba/bigram, English: regex+stem)
2. **FTS5 Query**: Execute SQLite FTS5 query with column weighting
3. **BM25 Scoring**: SQLite computes BM25 scores considering:
	- Term frequency (TF)
	- Inverse document frequency (IDF)
	- Document length normalization
	- Column-specific weights (title: 5.0, body: 10.0, summary: 2.0)

**Pros**:

- Sub-millisecond query latency (0.9ms average on QASPER)
- Exact keyword matching for technical terms
- No API costs or network latency
- Strong for code search where query/code share vocabulary

**Cons**:

- Vocabulary mismatch (can't match synonyms like "car" vs "automobile")
- Requires overlapping tokens between query and document

**Sources**: [README.md109-133](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L109-L133) [treesearch/fts.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/fts.py)

---

## Benchmark Results

### QASPER: Academic Paper QA

The QASPER benchmark [examples/benchmark/qasper\_benchmark.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py) evaluates retrieval on 50 questions across 18 academic papers:

| Metric | Embedding (zhipu-embedding-3) | TreeSearch FTS5 | Winner |
| --- | --- | --- | --- |
| **MRR** | 0.4235 | 0.3863 | Embedding (+9.6%) |
| **Precision@1** | 0.2553 | 0.1915 | Embedding (+33.3%) |
| **Recall@5** | 0.4259 | **0.5514** | **FTS5 (+29.5%)** |
| **NDCG@3** | 0.3053 | 0.2836 | Embedding (+7.7%) |
| **F1@3** | 0.2196 | 0.2207 | FTS5 (+0.5%) |
| **Index Time** | 22.8s | **0.1s** | **FTS5 (228x faster)** |
| **Avg Query Time** | 199.7ms | **0.9ms** | **FTS5 (217x faster)** |

**Key Findings**:

1. **Precision vs Recall Trade-off**: Embeddings achieve better precision (finding the single best match), while FTS5 achieves better recall (finding more relevant content in top-5). This is because FTS5's keyword matching retrieves all sections containing query terms, while embeddings may miss relevant sections with different vocabulary.
2. **Speed**: FTS5 is **217x faster** for queries (0.9ms vs 199.7ms) and **228x faster** for indexing (0.1s vs 22.8s), with no API calls required.
3. **Use Case**: For academic papers where readers want comprehensive coverage (e.g., "find all sections discussing methodology"), FTS5's superior recall is valuable. For pinpoint questions, embeddings' precision advantage helps.

**Sources**: [README.md286-329](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L286-L329) [examples/benchmark/qasper\_benchmark.py462-693](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L462-L693)

### CodeSearchNet: Code Retrieval

The CodeSearchNet benchmark [examples/benchmark/codesearchnet\_benchmark.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/codesearchnet_benchmark.py) evaluates retrieval on 50 queries across 500 Python functions:

| Metric | Embedding (zhipu-embedding-3) | TreeSearch FTS5 | Winner |
| --- | --- | --- | --- |
| **MRR** | 0.8483 | 0.8433 | Embedding (+0.6%) |
| **Precision@1** | 0.7800 | **0.8000** | **FTS5 (+2.6%)** |
| **Recall@5** | **0.9400** | 0.9000 | Embedding (+4.4%) |
| **Hit@1** | 0.7800 | **0.8000** | **FTS5 (+2.6%)** |
| **Index Time** | 33.8s | **3.5s** | **FTS5 (10x faster)** |
| **Avg Query Time** | 179.0ms | **2.4ms** | **FTS5 (74x faster)** |

**Key Findings**:

1. **Near-Parity Performance**: FTS5 nearly matches embedding MRR (0.84 vs 0.85), demonstrating that keyword matching excels when query and code share vocabulary (e.g., searching for "parse JSON" finds functions with "json" and "parse" in docstrings/code).
2. **Precision Winner**: FTS5 achieves **higher Precision@1** (0.80 vs 0.78), showing that exact keyword matching is strong for code search where technical terms are precise.
3. **Speed Dominance**: FTS5 is **74x faster** for queries and **10x faster** for indexing, making it practical for large codebases.
4. **Lexical Overlap**: Code search benefits from high lexical overlap between queries and code comments/identifiers, where BM25's term matching is highly effective.

**Sources**: [README.md307-337](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L307-L337) [examples/benchmark/codesearchnet\_benchmark.py383-446](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/codesearchnet_benchmark.py#L383-L446)

---

## Performance Characteristics

### Query Latency Comparison

![[bronze/attachments/FTS5 vs Vector Embeddings-6.svg]]

The performance difference comes from:

1. **Network Latency**: Embedding queries require API calls (100-200ms), while FTS5 is local
2. **Computation**: BM25 uses pre-computed inverted index, while embeddings compute similarity over all vectors
3. **Scalability**: FTS5 latency grows logarithmically with corpus size (index lookup), while embedding similarity is O(N) for brute force

**Sources**: [README.md299-300](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L299-L300) [README.md318-319](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L318-L319)

### Indexing Cost Comparison

![[bronze/attachments/FTS5 vs Vector Embeddings-7.svg]]

**Cost Analysis**:

| Factor | Embedding | FTS5 |
| --- | --- | --- |
| **API Cost** | ~$0.10-0.50 per 1M tokens (embedding API) | $0 (local) |
| **Time** | 10-30s per 1000 docs (API limited) | 1-5s per 1000 docs (CPU limited) |
| **Storage** | 10-50 MB (dense vectors) | 5-20 MB (inverted index) |
| **Updates** | Re-embed changed chunks | Incremental FTS5 insert |

**Sources**: [examples/benchmark/qasper\_benchmark.py266-294](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L266-L294) [examples/benchmark/codesearchnet\_benchmark.py242-266](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/codesearchnet_benchmark.py#L242-L266)

---

## Trade-offs and Use Cases

### When to Use FTS5

**Best For**:

1. **Code Search**: High lexical overlap between queries and code (function names, variable names, comments)
	```
	Query: "parse JSON config"
	Code: def parse_json_config(...) → Direct keyword match
	```
2. **Technical Documentation**: Precise technical terms where exact matches are needed
	```
	Query: "Redis connection pooling"
	Doc: Contains exact phrase → High relevance
	```
3. **Zero-Cost Requirements**: No budget for embedding APIs, no external dependencies
4. **High Query Volume**: Sub-millisecond latency enables real-time search in large codebases
5. **Incremental Updates**: Fast index updates when documents change [treesearch/fts.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/fts.py)

**Limitations**:

- **Vocabulary Mismatch**: Cannot match synonyms (e.g., "automobile" vs "car")
- **Semantic Gap**: Struggles with queries phrased differently than documents
- **Natural Language**: Less effective for conversational queries

**Sources**: [README.md321-328](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L321-L328) [README\_ZH.md332-340](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1#L332-L340)

### When to Use Vector Embeddings

**Best For**:

1. **Semantic Search**: Queries with different vocabulary than documents
	```
	Query: "How to speed up training?"
	Doc: "Techniques for accelerating model convergence" → Semantic match
	```
2. **Natural Language Queries**: Conversational questions requiring semantic understanding
	```
	Query: "What causes high memory usage?"
	Doc: "The system consumes excessive RAM due to..." → Embedding finds this
	```
3. **Cross-Lingual Search**: Embedding models can match queries/documents in different languages
4. **Domain-Specific Similarity**: Fine-tuned embeddings capture domain-specific semantics

**Limitations**:

- **Cost**: API fees for embedding generation ($0.10-0.50 per 1M tokens)
- **Latency**: 100-200ms per query (network + computation)
- **Exact Match Miss**: May miss documents with exact keyword matches but different semantics
- **Infrastructure**: Requires vector DB for large scale

**Sources**: [README.md302-305](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L302-L305) [README.md313-317](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L313-L317)

### Hybrid Approach: CombinedScorer

TreeSearch supports combining both approaches via `CombinedScorer` [treesearch/search.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/search.py):

```
# Hybrid: GrepFilter (exact) + FTS5 (keyword)from treesearch import search results = await search(    query="authentication token validation",    documents=docs,    pre_filter="combined",  # Uses CombinedScorer)
```

The `CombinedScorer` [treesearch/search.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/search.py) merges:

- **GrepFilter**: Exact literal/regex matching for precise symbols
- **FTS5 Scorer**: BM25 keyword ranking for broader context

This provides both precision (exact matches) and recall (keyword variants).

**Sources**: [README.md97-103](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L97-L103) [treesearch/search.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/search.py)

---

## Implementation Details

### Embedding Index Implementation

The `EmbeddingIndex` class [examples/benchmark/qasper\_benchmark.py229-330](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L229-L330) demonstrates the embedding approach:

```
class EmbeddingIndex:    def __init__(self, embedding_client, cache_dir):        self.client = embedding_client  # ZhipuEmbeddingClient        self.chunks: list[Chunk] = []        self.embeddings: np.ndarray = None  # (N, 512) float32        def index_chunks(self, chunks):        texts = [c.text for c in chunks]        # API calls for each chunk        embeddings = self.client.embed(texts)        self.embeddings = np.array(embeddings)        # L2 normalization for cosine similarity        norms = np.linalg.norm(self.embeddings, axis=1, keepdims=True)        self.embeddings = self.embeddings / (norms + 1e-9)        def search(self, query, top_k):        # API call for query        query_emb = self.client.embed_single(query)        query_emb = query_emb / (np.linalg.norm(query_emb) + 1e-9)        # Cosine similarity (dot product after normalization)        similarities = self.embeddings @ query_emb        # Top-K indices        top_indices = np.argsort(similarities)[-top_k:][::-1]        return results
```

**Sources**: [examples/benchmark/qasper\_benchmark.py229-330](https://github.com/shibing624/TreeSearch/blob/cad5eb88/examples/benchmark/qasper_benchmark.py#L229-L330)

### FTS5 Index Implementation

The `FTS5Index` class [treesearch/fts.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/fts.py) implements keyword-based search:

```
class FTS5Index:    def __init__(self, db_path=None):        self.db_path = db_path or ":memory:"        # SQLite FTS5 virtual table with column weights        # CREATE VIRTUAL TABLE fts_nodes USING fts5(        #   title, summary, body, code_blocks, front_matter,        #   tokenize='porter unicode61'        # )        def index_documents(self, documents):        for doc in documents:            # Extract text from tree nodes            nodes = flatten_tree(doc.structure)            for node in nodes:                # Tokenize and insert into FTS5                self._insert_node(node)        def search(self, query, top_k):        # Tokenize query        tokens = self.tokenizer.tokenize(query)        # FTS5 query with BM25 ranking        sql = """            SELECT node_id, bm25(fts_nodes, 5.0, 2.0, 10.0, 1.0, 2.0) AS fts_score            FROM fts_nodes            WHERE fts_nodes MATCH ?            ORDER BY fts_score            LIMIT ?        """        # Column weights: title=5.0, summary=2.0, body=10.0, etc.        return self.db.execute(sql, (query, top_k))
```

**Sources**: [treesearch/fts.py](https://github.com/shibing624/TreeSearch/blob/cad5eb88/treesearch/fts.py)

---

## Summary

TreeSearch's FTS5 approach and vector embedding approaches serve different needs:

**FTS5 Strengths**:

- **Speed**: 74-217x faster queries, 10-228x faster indexing
- **Cost**: Zero API fees, no external dependencies
- **Code Search**: Near-parity with embeddings on CodeSearchNet (MRR 0.84 vs 0.85)
- **Recall**: Superior recall@5 on document search (+29% on QASPER)
- **Exact Matching**: Excels when query/document share vocabulary

**Embedding Strengths**:

- **Semantic Search**: Better precision on natural language queries (+9.6% MRR on QASPER)
- **Vocabulary Flexibility**: Handles synonyms and paraphrases
- **Cross-Lingual**: Can match across languages
- **Domain Fine-Tuning**: Can be specialized for specific domains

**Recommendation**: Use FTS5 for code search, technical documentation, and high-volume queries where speed and cost matter. Use embeddings for semantic natural language search where precision on conversational queries justifies the cost and latency.

For most technical documentation and codebase search use cases, TreeSearch's FTS5 approach provides **comparable accuracy at 100x+ better performance** with zero dependencies.

**Sources**: [README.md326-329](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L326-L329) [README\_ZH.md338-340](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1#L338-L340)

Refresh this wiki

### On this page

- [FTS5 vs Vector Embeddings](#fts5-vs-vector-embeddings)
- [Purpose and Scope](#purpose-and-scope)
- [Architectural Differences](#architectural-differences)
- [Document Preprocessing Pipeline Comparison](#document-preprocessing-pipeline-comparison)
- [Chunking vs Structure Preservation](#chunking-vs-structure-preservation)
- [Traditional RAG Chunking Approach](#traditional-rag-chunking-approach)
- [TreeSearch Structure Preservation](#treesearch-structure-preservation)
- [Retrieval Mechanisms](#retrieval-mechanisms)
- [Vector Similarity Search](#vector-similarity-search)
- [FTS5 Keyword Matching](#fts5-keyword-matching)
- [Benchmark Results](#benchmark-results)
- [QASPER: Academic Paper QA](#qasper-academic-paper-qa)
- [CodeSearchNet: Code Retrieval](#codesearchnet-code-retrieval)
- [Performance Characteristics](#performance-characteristics)
- [Query Latency Comparison](#query-latency-comparison)
- [Indexing Cost Comparison](#indexing-cost-comparison)
- [Trade-offs and Use Cases](#trade-offs-and-use-cases)
- [When to Use FTS5](#when-to-use-fts5)
- [When to Use Vector Embeddings](#when-to-use-vector-embeddings)
- [Hybrid Approach: CombinedScorer](#hybrid-approach-combinedscorer)
- [Implementation Details](#implementation-details)
- [Embedding Index Implementation](#embedding-index-implementation)
- [FTS5 Index Implementation](#fts5-index-implementation)
- [Summary](#summary)
