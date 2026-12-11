---
doc_id: lexical-graph-with-sibling-structure
title: "Lexical Graph with Sibling Structure"
bronze: "bronze/graphrag-retrieval-strategies/Lexical Graph with Sibling Structure.md"
bronze_sha1: 08800699732e
source_url: https://graphrag.com/reference/knowledge-graph/lexical-graph-sibling-structure
doc_type: article
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-12-09
---

# Lexical Graph with Sibling Structure

Pattern lưu quan hệ kề nhau giữa các chunk: FIRST_CHUNK và NEXT_CHUNK, để khi truy xuất một chunk có thể lấy thêm các chunk liền kề.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Context | L13-16 | prose | Giữ quan hệ chunk kề nhau để truy xuất thêm; pattern là biến thể của Lexical Graph. | [[lexical-graph-patterns]] |
| s2 | Graph Pattern | L17-21 | image, prose | Sơ đồ graph pattern với node và quan hệ. | [[lexical-graph-patterns]] |
| s3 | Elements | L22-23 | (chỉ có mục con) | Mục cha 'Elements' mở hai mục con Nodes và Relationships. | [[lexical-graph-patterns]] |
| s4 | Elements › Nodes | L24-29 | image, prose | Document node (tên + nguồn) và Chunk node (text + vector embedding). | [[lexical-graph-patterns]] |
| s5 | Elements › Relationships | L30-40 | image, prose | PART_OF nối chunk với document; FIRST_CHUNK và NEXT_CHUNK nối các chunk liền kề. | [[lexical-graph-patterns]] |
| s6 | Description | L41-43 | prose | Khi chunking, ghi lại quan hệ kề nhau giữa các chunk. | [[lexical-graph-patterns]] |
