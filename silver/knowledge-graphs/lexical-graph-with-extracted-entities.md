---
doc_id: lexical-graph-with-extracted-entities
title: "Lexical Graph with Extracted Entities"
bronze: "bronze/graphrag-retrieval-strategies/Lexical Graph with Extracted Entities.md"
bronze_sha1: c9d29b388984
source_url: https://graphrag.com/reference/knowledge-graph/lexical-graph-extracted-entities/
doc_type: article
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-12-10
---

# Lexical Graph with Extracted Entities

Pattern Lexical Graph (Document –PART_OF– Chunk) bổ sung node Entity với quan hệ HAS_ENTITY từ chunk tới entity; các entity nối nhau bằng quan hệ trích xuất (RELATES_TO là ví dụ). Dùng trong Graph-Enhanced Vector Search.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Context | L11-14 | prose | Vector search khó tìm đủ ngữ cảnh vì nó rải rác nhiều chunk; nối thực thể thật giữa các chunk lại cho ngữ cảnh bổ sung về các thực thể chunk nhắc tới. | [[lexical-graph-patterns]] |
| s2 | Graph Pattern | L15-19 | image, prose | Sơ đồ pattern Lexical Graph with Extracted Entities. | [[lexical-graph-patterns]] |
| s3 | Elements | L20-21 | (chỉ có mục con) | Mục cha 'Elements' mở hai mục con Nodes và Relationships. | [[lexical-graph-patterns]] |
| s4 | Elements › Nodes | L22-28 | image, prose | Document node (tên + nguồn), Chunk node (text + vector embedding), Entity node (tên, có thể mô tả + vector embedding; label thêm theo prompt trích xuất). | [[lexical-graph-patterns]] |
| s5 | Elements › Relationships | L29-39 | image, prose | PART_OF và HAS_ENTITY không cần thuộc tính; RELATES_TO là ví dụ, kiểu tuỳ prompt trích xuất, có thể có mô tả. | [[lexical-graph-patterns]] |
| s6 | Description | L40-43 | prose | Dùng LLM trích entity và quan hệ trên chunk, nạp triple vào graph. | [[lexical-graph-patterns]] |
| s7 | GraphRAG Pattern | L44-46 | prose | Pattern này được dùng trong Graph-Enhanced Vector Search. | [[lexical-graph-patterns]] |
