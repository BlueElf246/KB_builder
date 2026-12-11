---
title: "Text Chunking"
source: "https://graphrag.com/guides/chunking"
author:
published: 2025-07-11
created: 2026-12-09
description: "Guide on Document Chunking"
tags:
  - "clippings"
  - "graphrag"
  - "retrieval"
---
## Text Chunking

Text documents can be short (a social sedia post or comment) or very long (a book).

As longer text documents cover many different topics in sequential order (sometimes with references), it is desireable to structure them into smaller pieces that are semantically coherent and focus on one topic.

This process of splitting up documents into smaller pieces is called *Chunking*.

There are a number of different chunking strategies, listed below.

- Splitting: Split a document into equal sized sections (by character or token-count), with an optional overlap (typical sizes are 250-500 tokens with 50-100 tokens overlap)
- Hierarchical Document Chunking: Split a document alongside lexical boundaries - chapters, sections, paragraphs
- Sentence Chunking: Split a document into individual sentences
- Semantic Chunking: Split documents into sentences, generate embeddings and split on boundaries where the embedding vector distance exceeds a certain threshold
