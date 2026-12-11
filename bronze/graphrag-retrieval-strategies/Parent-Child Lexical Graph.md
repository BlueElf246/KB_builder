---
title: "Parent-Child Lexical Graph"
source: "https://graphrag.com/reference/knowledge-graph/lexical-graph-parent-child"
author:
published: 2025-07-11
created: 2026-12-09
description: "A Lexical Graph that additionally contains a Parent-Child Structure"
tags:
  - "clippings"
  - "graphrag"
  - "retrieval"
---
## Context

It is useful to chunk large documents into smaller pieces for creating embeddings. An embedding is a text’s semantic representation capturing the meaning of what the text is about. If the given text is long and contains too many diverse subjects, the informative value of its embedding deteriorates. A more narrow piece of text will yield a more meaningful vector representation than a broader one since there is less noise from multiple topics. However if the LLM only receives a very small piece of information for answer generation, the information might be missing context. Retrieving the broader piece of text that the found information resides in solves the problem.  
This pattern is an evolution of the [Lexical Graph](https://graphrag.com/reference/knowledge-graph/lexical-graph/)

## Graph Pattern

![[bronze/attachments/c25de34607f2d2ed9ade49dd3587c17c_MD5.svg]]
[Source](https://graphrag.com/_astro/knowledge-graph-lexical-graph-parent-child.BU743WMk_175fxy.svg)

## Elements

### Nodes

![[bronze/attachments/ec118896528a8bf58d6a1c8b7cd169d5_MD5.svg]]
[Source](https://graphrag.com/_astro/element-document-node.EX6lWBy1_Z1tHYGY.svg) Document nodes contain the document name and its source. They may contain additional metadata. ![[bronze/attachments/b9bb993deaedcb944e5b284c9af41ead_MD5.svg]]
[Source](https://graphrag.com/_astro/element-chunk-node.D0fbLgMU_5u1eG.svg) Chunk nodes contain the human readable text of a chunk and its vector embedding. They may contain additional metadata.

### Relationships

![[bronze/attachments/f99d9d8812e1d25a47b1f44d98270184_MD5.svg]]
[Source](https://graphrag.com/_astro/element-part-of-relationship.DZmhpBxU_VhNpd.svg) The PART\_OF relationships do not require additional properties. However, they may contain additional metadata.

![[bronze/attachments/cd743e51cc95d2a9eac73fc21d2a2bfe_MD5.svg]]
[Source](https://graphrag.com/_astro/element-has-child-relationship.CfJz1uAU_Z1mumWb.svg) The HAS\_CHILD relationships do not require additional properties. However, they may contain additional metadata.

## Description

When chunking documents, split them into (bigger) chunks (aka Parent Chunks) and further split these chunks into smaller chunks (aka Child Chunks). Use an embedding model to embed the text content of the Child Chunks. Note, it is not necessary to embed the Parent Chunks since they are only used for the answer generation and not for the similarity search.

## GraphRAG Pattern

A Parent-Child Lexical Graph is used in [Parent-Child Retrievers](https://graphrag.com/reference/graphrag/parent-child-retriever/).
