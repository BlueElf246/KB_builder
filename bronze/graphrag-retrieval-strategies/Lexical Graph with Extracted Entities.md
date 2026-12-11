---
title: "Lexical Graph with Extracted Entities"
source: "https://graphrag.com/reference/knowledge-graph/lexical-graph-extracted-entities/"
author:
published: 2025-07-11
created: 2026-12-10
description: "A Lexical Graph that additionally contains extracted entities and relationships."
tags:
  - "clippings"
---
## Context

The biggest problem with the vector search approach as in the e.g. [Basic Retrievers](https://graphrag.com/reference/graphrag/basic-retriever/) or [Parent-Child Retrievers](https://graphrag.com/reference/graphrag/parent-child-retriever/) is finding all relevant context that is necessary to answer a question. The context can be spread across many chunks not being found by the search. Relating the real-world entities from the chunks to each other and retrieving these relationships together with a vector search provides additional context about these entities that the chunks deal with.

## Graph Pattern

![[bronze/attachments/e302a71410ff8f8d561e46b7b6b8574d_MD5.svg]]
[Source](https://graphrag.com/_astro/knowledge-graph-lexical-graph-extracted-entities.BsKeTZFb_ZxxPUk.svg)

## Elements

### Nodes

![[bronze/attachments/ec118896528a8bf58d6a1c8b7cd169d5_MD5.svg]]
[Source](https://graphrag.com/_astro/element-document-node.EX6lWBy1_Z1tHYGY.svg) Document nodes contain the document name and its source. They may contain additional metadata. ![[bronze/attachments/b9bb993deaedcb944e5b284c9af41ead_MD5.svg]]
[Source](https://graphrag.com/_astro/element-chunk-node.D0fbLgMU_5u1eG.svg) Chunk nodes contain the human readable text of a chunk and its vector embedding. They may contain additional metadata. ![[bronze/attachments/6543a7ee54d367fcf586d70f47ea2fe1_MD5.svg]]
[Source](https://graphrag.com/_astro/element-entity-node.CYz1nSiG_ZPvnfF.svg) Entity nodes contain the name of the entity. Additionally they might contain a description of the entity and a vector embedding (of name and description). They may contain additional metadata. Entity nodes can have additional labels based on the extraction prompt.

### Relationships

![[bronze/attachments/f99d9d8812e1d25a47b1f44d98270184_MD5.svg]]
[Source](https://graphrag.com/_astro/element-part-of-relationship.DZmhpBxU_VhNpd.svg) The PART\_OF relationships do not require additional properties. However, they may contain additional metadata.

![[bronze/attachments/b193e8cc7efcaab5e8eef3d198cf57fa_MD5.svg]]
[Source](https://graphrag.com/_astro/element-has-entity-relationship.DdiLLxiJ_Mn4Nw.svg) The HAS\_ENTITY relationships do not require additional properties. However, they may contain additional metadata.

![[bronze/attachments/2fb78c481edff4ad3ea637579596f4d1_MD5.svg]]
[Source](https://graphrag.com/_astro/element-relates-to-relationship.CpVW-cwF_Z20j95u.svg) The RELATES\_TO relationships are examplary here. They can have any type based on the extraction prompt. They may also have a description. They may contain additional metadata.

## Description

Use an LLM to execute entity and relationship extraction on the chunks. Import the retrieved triples into the Graph.

## GraphRAG Pattern

A Lexical Graph with Extracted Entities is used in the [Graph-Enhanced Vector Search](https://graphrag.com/reference/graphrag/graph-enhanced-vector-search).
