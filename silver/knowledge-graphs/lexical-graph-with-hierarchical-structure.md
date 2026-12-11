---
doc_id: lexical-graph-with-hierarchical-structure
title: "Lexical Graph with Hierarchical Structure"
bronze: "bronze/graphrag-retrieval-strategies/Lexical Graph with Hierarchical Structure.md"
bronze_sha1: def0273bf286
source_url: https://graphrag.com/reference/knowledge-graph/lexical-graph-hierarchical-structure
doc_type: article
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-12-09
---

# Lexical Graph with Hierarchical Structure

Pattern lưu hệ thống phân cấp tài liệu (chapter/section/subsection) vào lexical graph: node Document/Chunk/Chapter/Section/Subsection, quan hệ PART_OF và HAS_CHAPTER/HAS_SECTION/HAS_SUBSECTION.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Context | L13-16 | prose | Tài liệu có cấu trúc sẵn thì nên lưu cấu trúc đó vào chunk; pattern là biến thể của Lexical Graph. | [[lexical-graph-patterns]] |
| s2 | Graph Pattern | L17-21 | image, prose | Sơ đồ graph pattern với node và quan hệ của pattern. | [[lexical-graph-patterns]] |
| s3 | Elements | L22-23 | (chỉ có mục con) | Mục cha 'Elements' mở hai mục con Nodes và Relationships. | [[lexical-graph-patterns]] |
| s4 | Elements › Nodes | L24-32 | image, prose | Document node chứa tên và nguồn; Chunk node chứa text và vector embedding; Chapter/Section/Subsection node chứa tên tương ứng. | [[lexical-graph-patterns]] |
| s5 | Elements › Relationships | L33-42 | image, prose | PART_OF nối chunk với document; HAS_CHAPTER/HAS_SECTION/HAS_SUBSECTION nối document với node phân cấp. | [[lexical-graph-patterns]] |
| s6 | Description | L43-45 | prose | Khi chunking, ghi lại hệ thống phân cấp của tài liệu. | [[lexical-graph-patterns]] |
