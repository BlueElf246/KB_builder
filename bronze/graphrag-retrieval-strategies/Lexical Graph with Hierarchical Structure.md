---
title: "Lexical Graph with Hierarchical Structure"
source: "https://graphrag.com/reference/knowledge-graph/lexical-graph-hierarchical-structure"
author:
published: 2025-07-11
created: 2026-12-09
description: "A Lexical Graph that additionally contains a Hierarchical Structure"
tags:
  - "clippings"
  - "graphrag"
  - "retrieval"
---
## Context

If the given documents have pre-defined structures, it is useful to persist them into the chunk structure. This pattern is an evolution of the [Lexical Graph](https://graphrag.com/reference/knowledge-graph/lexical-graph/)

## Graph Pattern

![[bronze/attachments/1600a803bcbc864a5127189661a88180_MD5.svg]]
[Source](https://graphrag.com/_astro/knowledge-graph-lexical-graph-hierarchical-structure.9SFxqb4Q_ZNvQ6r.svg)

## Elements

### Nodes

![[bronze/attachments/ec118896528a8bf58d6a1c8b7cd169d5_MD5.svg]]
[Source](https://graphrag.com/_astro/element-document-node.EX6lWBy1_Z1tHYGY.svg) Document nodes contain the document name and its source. They may contain additional metadata. ![[bronze/attachments/b9bb993deaedcb944e5b284c9af41ead_MD5.svg]]
[Source](https://graphrag.com/_astro/element-chunk-node.D0fbLgMU_5u1eG.svg) Chunk nodes contain the human readable text of a chunk and its vector embedding. They may contain additional metadata. ![[bronze/attachments/a79db9989ef4c01d43fb65f351c55e2e_MD5.svg]]
[Source](https://graphrag.com/_astro/element-chapter-node.DkKyH5Mp_1brKo5.svg) ![[bronze/attachments/530850a940fc44b02912b65aeb39279e_MD5.svg]]
[Source](https://graphrag.com/_astro/element-section-node.OWVXGMOs_2aMGHG.svg) ![[bronze/attachments/ff498013a1acff535adb534a730f42fc_MD5.svg]]
[Source](https://graphrag.com/_astro/element-subsection-node.BrtzRLKf_Z2jLMiW.svg) Chapter, Section and Subsection nodes contain the name of the Chapter, Section and Subsection, respectively. They may contain additional metadata. These nodes are exemplary for possible hierarchies that can be present in documents.

### Relationships

![[bronze/attachments/f99d9d8812e1d25a47b1f44d98270184_MD5.svg]]
[Source](https://graphrag.com/_astro/element-part-of-relationship.DZmhpBxU_VhNpd.svg) The PART\_OF relationships do not require additional properties. However, they may contain additional metadata.

![[bronze/attachments/9951ffa40cf3be9a9789f9d375e66968_MD5.svg]]
[Source](https://graphrag.com/_astro/element-has-chapter-relationship.BMv8V15w_1WewNm.svg) ![[bronze/attachments/69661f11b5de3216133fe023f028fadf_MD5.svg]]
[Source](https://graphrag.com/_astro/element-has-section-relationship.B4klJ2Wh_2sKCEq.svg) ![[bronze/attachments/c12ba5f6289c3f70c73628c3e43bb7d9_MD5.svg]]
[Source](https://graphrag.com/_astro/element-has-subsection-relationship.Blp0Kv9K_Z1sKOsu.svg) The HAS\_CHAPTER, HAS\_SECTION and HAS\_SUBSECTION relationships do not require additional properties. However, they may contain additional metadata. These relationships are exemplary for possible hierarchies that can be present in documents.

## Description

When chunking documents, record the hierarchies of the documents.
