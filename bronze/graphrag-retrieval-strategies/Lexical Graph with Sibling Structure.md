---
title: "Lexical Graph with Sibling Structure"
source: "https://graphrag.com/reference/knowledge-graph/lexical-graph-sibling-structure"
author:
published: 2025-07-11
created: 2026-12-09
description: "A Lexical Graph that additionally contains a relationships between adjacent Chunks"
tags:
  - "clippings"
  - "graphrag"
  - "retrieval"
---
## Context

It is useful to keep track of adjacent chunks for a possible retrieval of them. This pattern is an evolution of the [Lexical Graph](https://graphrag.com/reference/knowledge-graph/lexical-graph/)

## Graph Pattern

![[bronze/attachments/dcaf3219c963a3b0e0acda117f605827_MD5.svg]]
[Source](https://graphrag.com/_astro/knowledge-graph-lexical-graph-sibling-structure.BlvN-GwY_Z21kpFr.svg)

## Elements

### Nodes

![[bronze/attachments/ec118896528a8bf58d6a1c8b7cd169d5_MD5.svg]]
[Source](https://graphrag.com/_astro/element-document-node.EX6lWBy1_Z1tHYGY.svg) Document nodes contain the document name and its source. They may contain additional metadata. ![[bronze/attachments/b9bb993deaedcb944e5b284c9af41ead_MD5.svg]]
[Source](https://graphrag.com/_astro/element-chunk-node.D0fbLgMU_5u1eG.svg) Chunk nodes contain the human readable text of a chunk and its vector embedding. They may contain additional metadata.

### Relationships

![[bronze/attachments/f99d9d8812e1d25a47b1f44d98270184_MD5.svg]]
[Source](https://graphrag.com/_astro/element-part-of-relationship.DZmhpBxU_VhNpd.svg) The PART\_OF relationships do not require additional properties. However, they may contain additional metadata.

![[bronze/attachments/00b2a7b6519f5eccf1eba374ccfa599e_MD5.svg]]
[Source](https://graphrag.com/_astro/element-first-chunk-relationship.Bp3XUzi-_Z2ttb5S.svg) The FIRST\_CHUNK relationships do not require additional properties. However, they may contain additional metadata.

![[bronze/attachments/cd348e0d30470dd989c9e03fad7d3b4e_MD5.svg]]
[Source](https://graphrag.com/_astro/element-next-chunk-relationship.DwEqc5jV_2j7ToT.svg) The NEXT\_CHUNK relationships do not require additional properties. However, they may contain additional metadata.

## Description

When chunking documents, record the adjacency relationships between the chunks.
