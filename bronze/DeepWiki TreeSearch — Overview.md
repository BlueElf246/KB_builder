---
title: "shibing624/TreeSearch"
source: "https://deepwiki.com/shibing624/TreeSearch/1-overview"
captured: "47590074102a"
author:
published:
created: 2026-12-10
description: "TreeSearch is a structure-aware document retrieval system that indexes documents as hierarchical trees and retrieves content using SQLite FTS5 keyword matching. This page provides a high-level introdu"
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

## Overview

Relevant source files
- [README.md](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1)
- [README\_ZH.md](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1)
- [pyproject.toml](https://github.com/shibing624/TreeSearch/blob/cad5eb88/pyproject.toml)

## Purpose and Scope

TreeSearch is a structure-aware document retrieval system that indexes documents as hierarchical trees and retrieves content using SQLite FTS5 keyword matching. This page provides a high-level introduction to TreeSearch's architecture, design principles, and the problem it solves.

For installation and basic usage, see [Getting Started](https://deepwiki.com/shibing624/TreeSearch/2-getting-started). For detailed information about specific subsystems, see [Indexing System](https://deepwiki.com/shibing624/TreeSearch/5-indexing-system), [Search System](https://deepwiki.com/shibing624/TreeSearch/6-search-system), and [Storage and Persistence](https://deepwiki.com/shibing624/TreeSearch/7-storage-and-persistence).

**Sources**: [README.md1-377](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L1-L377) [README\_ZH.md1-389](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1#L1-L389) [pyproject.toml1-59](https://github.com/shibing624/TreeSearch/blob/cad5eb88/pyproject.toml#L1-L59)

## The Problem: Context Loss in Traditional RAG

Traditional RAG (Retrieval-Augmented Generation) systems split documents into fixed-size chunks before retrieval. This approach destroys document structure, loses heading hierarchy, and fragments context across arbitrary boundaries. When a user asks "How does authentication work?", chunk-based systems may return fragments from different sections without preserving the original organizational structure.

TreeSearch takes a fundamentally different approach:

| Aspect | Traditional RAG | TreeSearch |
| --- | --- | --- |
| **Preprocessing** | Split into fixed-size chunks + embed | Parse structure → build tree |
| **Retrieval** | Vector similarity search | FTS5 keyword matching |
| **Structure** | Lost after chunking | Preserved as tree hierarchy |
| **Dependencies** | Vector DB + embedding model | SQLite only |
| **Multi-document** | Requires vector DB routing | FTS5 cross-document scoring |
| **API costs** | Embedding API calls required | Zero API calls |

**Sources**: [README.md69-82](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L69-L82) [README\_ZH.md70-102](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README_ZH.md?plain=1#L70-L102)

## Core Approach: Trees + FTS5

TreeSearch's architecture revolves around two key principles:

1. **Structure Preservation**: Documents are parsed into hierarchical trees based on their natural structure (headings in Markdown, classes/functions in code, elements in XML)
2. **Keyword-Based Retrieval**: SQLite FTS5 inverted index provides BM25 ranking without embeddings

This combination enables millisecond-latency search over thousands of documents while maintaining complete structural context.

**Sources**: [README.md19-21](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L19-L21) [README.md73-89](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L73-L89)

## System Architecture

![[bronze/attachments/DeepWiki TreeSearch — Overview-1.svg]]

**Diagram: TreeSearch System Architecture - Core Components and Data Flow**

This diagram shows the three main subsystems:

- **Indexing Pipeline**: Processes files through parsers → builds trees → persists to FTS5
- **Search Pipeline**: Applies pre-filters → scores nodes → merges results
- **Storage Layer**: Manages document persistence and FTS5 indexing

**Sources**: [README.md152-169](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L152-L169) [pyproject.toml50-51](https://github.com/shibing624/TreeSearch/blob/cad5eb88/pyproject.toml#L50-L51)

## Key Components

### TreeSearch Class

The `TreeSearch` class provides the primary user-facing API. It combines indexing and search with lazy initialization and incremental updates.

```
from treesearch import TreeSearch ts = TreeSearch("project_root/", "docs/")results = ts.search("How does auth work?")
```

**Sources**: [README.md31-55](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L31-L55)

### FTS5Index

The `FTS5Index` class wraps SQLite FTS5 functionality, managing both document persistence and full-text search. It supports two operational modes:

- **Persistent mode**: `db_path="file.db"` - indexes written to disk, reusable across sessions
- **In-memory mode**: `db_path=None` - indexes kept in memory, lost on exit

The FTS5 schema includes structure-aware columns with weighted scoring:

- `title` (weight: 5.0)
- `body` (weight: 10.0)
- `summary` (weight: 2.0)
- `code_blocks` (weight: 1.0)
- `front_matter` (weight: 2.0)

**Sources**: [README.md57-67](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L57-L67) [README.md109-132](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L109-L132)

### ParserRegistry and Parsers

The `ParserRegistry` dispatches file extensions to format-specific parsers. All parsers convert their input format to a common tree structure with these properties:

- `title`: Section/node name
- `level`: Hierarchical depth
- `text`: Content text
- `line_start`, `line_end`: Source location
- Parent-child relationships

Supported parsers include:

- `MarkdownParser`: Extracts H1-H6 headings
- `PythonParser`: Uses AST module for classes/functions with signatures
- `TreeSitterParser`: Handles 40+ languages via tree-sitter
- `JSONParser`, `CSVParser`, `XMLParser`: Structure-based parsing
- `PDFParser`, `DOCXParser`, `HTMLParser`: Optional binary format support

**Sources**: [README.md96-100](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L96-L100) [README.md43-48](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L43-L48)

### PreFilter Protocol

The `PreFilter` protocol defines the interface for scoring nodes during search. Implementations include:

- **FTS5 scorer**: BM25 ranking for keyword matching
- **GrepFilter**: Literal/regex matching with ripgrep acceleration
- **CombinedScorer**: Merges multiple pre-filters

Source-type routing automatically selects pre-filters based on file type (e.g., code files use `GrepFilter` + FTS5).

**Sources**: [README.md97-102](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L97-L102)

![[bronze/attachments/shibing624TreeSearch-2.svg]]

**Diagram: Indexing and Search Data Flow with Function Names**

The flow demonstrates two distinct paths:

1. **Indexing path** (left): Files → Parser → Tree → FTS5Index → SQLite
2. **Search path** (right): Query → Pre-filter → BM25 ranking → Merge → Results

**Sources**: [README.md152-169](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L152-L169)

## Design Principles

### Zero Required Dependencies

TreeSearch's core has zero runtime dependencies. All functionality relies on Python stdlib + SQLite (included in Python). Optional dependencies (`jieba`, `pageindex`, `python-docx`, `beautifulsoup4`, `tree-sitter-languages`, `pathspec`) are loaded lazily only when needed.

```
dependencies = []  # pyproject.toml line 29
```

This enables minimal installations (e.g., Markdown + FTS5 only) or comprehensive setups with all features.

**Sources**: [pyproject.toml29-43](https://github.com/shibing624/TreeSearch/blob/cad5eb88/pyproject.toml#L29-L43)

### Async-First Design

All core functions (`build_index`, `search`) are asynchronous with configurable concurrency. Synchronous wrappers are provided for convenience:

```
# Async (preferred)docs = await build_index(paths=["src/"])results = await search(query="auth", documents=docs) # Sync wrapperts = TreeSearch("src/")results = ts.search("auth")  # internally calls async version
```

**Sources**: [README.md105](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L105-L105)

### Structure-Aware Columns

Unlike traditional FTS5 indexes that treat documents as flat text, TreeSearch uses structure-aware columns extracted during parsing:

- **Front matter**: YAML/TOML metadata from Markdown
- **Code blocks**: Fenced code sections (````python`, etc.)
- **Body text**: Main content excluding code/metadata
- **Title/summary**: Extracted from structure

This enables queries like `title:authentication AND body:config` to target specific document regions.

**Sources**: [README.md95](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L95-L95) [README.md126](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L126-L126)

### Incremental Indexing

The `index_meta` table tracks file hashes (mtime + size) to avoid re-indexing unchanged files. Only modified files are re-parsed during subsequent `build_index()` calls.

**Sources**: High-level diagrams (Diagram 5)

## Performance Characteristics

TreeSearch achieves millisecond-latency search through several optimizations:

1. **FTS5 inverted index**: O(log N) keyword lookup vs O(N) vector search
2. **Ripgrep acceleration**: System `rg` binary for line-level matching (10-100x faster than Python regex)
3. **Async concurrency**: Configurable `max_concurrency` for parallel document processing
4. **In-memory mode**: Avoids disk I/O for ephemeral use cases

Typical performance on consumer hardware:

- **Indexing**: 5,000 documents in <10 seconds
- **Search**: <10ms per query across 5,000 documents
- **Memory**: ~50-100 MB for 1,000 documents in-memory

For detailed benchmarks, see [Benchmarks and Performance](https://deepwiki.com/shibing624/TreeSearch/10-benchmarks-and-performance).

**Sources**: [README.md67](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L67-L67) [README.md97](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L97-L97) [README.md286-337](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L286-L337)

## Comparison with Vector Embedding RAG

| Aspect | Vector Embedding RAG | TreeSearch FTS5 |
| --- | --- | --- |
| **Indexing speed** | 22.8s (QASPER) | 0.1s (228x faster) |
| **Query latency** | 199.7ms (QASPER) | 0.9ms (217x faster) |
| **MRR (documents)** | 0.4235 | 0.3863 (-9%) |
| **Recall@5 (documents)** | 0.4259 | 0.5514 (+29%) |
| **MRR (code)** | 0.8483 | 0.8433 (-0.6%) |
| **Precision@1 (code)** | 0.7800 | 0.8000 (+2.6%) |
| **Dependencies** | Embedding model + vector DB | SQLite only |
| **API costs** | Per-embedding charges | Zero |

**Key Insight**: TreeSearch matches or exceeds embedding-based retrieval on code search (high lexical overlap) while providing 100-200x faster queries. For natural language documents, embeddings have a modest edge in precision while TreeSearch excels in recall through structure preservation.

**Sources**: [README.md286-337](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L286-L337)

## Supported File Formats

TreeSearch supports 40+ file formats through its parser registry:

| Category | Formats | Parser |
| --- | --- | --- |
| **Markdown** | `.md`, `.markdown` | `MarkdownParser` |
| **Plain Text** | `.txt` | `TextParser` (multi-pattern: ALL CAPS, numeric, Roman numerals, Chinese chapters) |
| **Python** | `.py` | `PythonParser` (AST + regex fallback) |
| **Code (Tree-sitter)** | `.java`, `.go`, `.js`, `.ts`, `.cpp`, `.c`, `.php`, `.rb`, `.rs`, etc. | `TreeSitterParser` (40+ languages) |
| **Data** | `.json`, `.csv`, `.xml` | `JSONParser`, `CSVParser`, `XMLParser` |
| **Web** | `.html` | `HTMLParser` (BeautifulSoup4) |
| **Documents** | `.pdf`, `.docx` | `PDFParser` (pageindex), `DOCXParser` (python-docx) |

All parsers output the same tree structure schema, enabling uniform downstream processing.

**Sources**: [README.md19](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L19-L19) [README.md96](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L96-L96) [README.md100](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L100-L100) [pyproject.toml32-39](https://github.com/shibing624/TreeSearch/blob/cad5eb88/pyproject.toml#L32-L39)

## Use Cases

TreeSearch is optimized for three primary scenarios:

1. **Technical Documentation QA**: API docs, design docs, RFCs where complete sections (not fragments) are needed with heading context
2. **Codebase Search**: Finding classes/functions with structure-aware results (not just line matches from grep)
3. **Long Document QA**: Academic papers, books where chapter/section location matters

For detailed examples, see [Basic Usage Examples](https://deepwiki.com/shibing624/TreeSearch/2.3-basic-usage-examples).

**Sources**: [README.md176-283](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L176-L283)

## Configuration System

TreeSearch uses a global configuration singleton accessible via `get_config()` and modifiable via `set_config()`. Configuration sources are prioritized as:

1. **Programmatic overrides** (highest priority): `set_config()`
2. **Environment variables**: `TREESEARCH_*` prefix
3. **Built-in defaults** (lowest priority): Defined in `TreeSearchConfig`

Key configuration parameters:

- `max_nodes_per_doc`: Default 5
- `top_k_docs`: Default 3
- `max_concurrency`: Default 5
- `cjk_tokenizer`: `"auto"` (tries jieba → bigram → char)
- Column weights for FTS5 scoring

**Sources**: [README.md106](https://github.com/shibing624/TreeSearch/blob/cad5eb88/README.md?plain=1#L106-L106)

- To start using TreeSearch, see [Installation](https://deepwiki.com/shibing624/TreeSearch/2.1-installation) and [Quick Start Guide](https://deepwiki.com/shibing624/TreeSearch/2.2-quick-start-guide)
- For API details, see [API Reference](https://deepwiki.com/shibing624/TreeSearch/4-api-reference)
- For understanding tree structures, see [Document Tree Structure](https://deepwiki.com/shibing624/TreeSearch/3.1-document-tree-structure)
- For indexing details, see [Indexing System](https://deepwiki.com/shibing624/TreeSearch/5-indexing-system)
- For search mechanics, see [Search System](https://deepwiki.com/shibing624/TreeSearch/6-search-system)

Refresh this wiki

### On this page

- [Overview](#overview)
- [Purpose and Scope](#purpose-and-scope)
- [The Problem: Context Loss in Traditional RAG](#the-problem-context-loss-in-traditional-rag)
- [Core Approach: Trees + FTS5](#core-approach-trees-fts5)
- [System Architecture](#system-architecture)
- [Key Components](#key-components)
- [TreeSearch Class](#treesearch-class)
- [FTS5Index](#fts5index)
- [ParserRegistry and Parsers](#parserregistry-and-parsers)
- [PreFilter Protocol](#prefilter-protocol)
- [Indexing and Search Flow](#indexing-and-search-flow)
- [Design Principles](#design-principles)
- [Zero Required Dependencies](#zero-required-dependencies)
- [Async-First Design](#async-first-design)
- [Structure-Aware Columns](#structure-aware-columns)
- [Incremental Indexing](#incremental-indexing)
- [Performance Characteristics](#performance-characteristics)
- [Comparison with Vector Embedding RAG](#comparison-with-vector-embedding-rag)
- [Supported File Formats](#supported-file-formats)
- [Use Cases](#use-cases)
- [Configuration System](#configuration-system)
- [Next Steps](#next-steps)
