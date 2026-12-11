---
doc_id: parent-child-lexical-graph
title: "Parent-Child Lexical Graph"
bronze: "bronze/graphrag-retrieval-strategies/Parent-Child Lexical Graph.md"
bronze_sha1: 0836b363b817
source_url: https://graphrag.com/reference/knowledge-graph/lexical-graph-parent-child
doc_type: article
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-12-09
---

# Parent-Child Lexical Graph

Pattern parent-child: chỉ nhúng child chunk (nhỏ, chính xác) còn parent chunk giữ lại để trả về khi cần ngữ cảnh rộng; dùng cho Parent-Child Retriever.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Context | L13-17 | prose | Embedding của đoạn dài nhiễu nhiều chủ đề; trả child chunk nhỏ nhưng thiếu ngữ cảnh thì lấy lại parent chunk. | [[lexical-graph-patterns]] |
| s2 | Graph Pattern | L18-22 | image, prose | Sơ đồ graph pattern parent-child. | [[lexical-graph-patterns]] |
| s3 | Elements | L23-24 | (chỉ có mục con) | Mục cha 'Elements' mở hai mục con Nodes và Relationships. | [[lexical-graph-patterns]] |
| s4 | Elements › Nodes | L25-30 | image, prose | Document node (tên + nguồn) và Chunk node (text + vector embedding). | [[lexical-graph-patterns]] |
| s5 | Elements › Relationships | L31-38 | image, prose | PART_OF nối chunk với document; HAS_CHILD nối parent chunk với child chunk. | [[lexical-graph-patterns]] |
| s6 | Description | L39-42 | prose | Chia chunk cha rồi chia tiếp thành child; chỉ nhúng child, parent chỉ dùng để sinh câu trả lời. | [[lexical-graph-patterns]] |
| s7 | GraphRAG Pattern | L43-45 | prose | Pattern này dùng trong Parent-Child Retriever. | [[lexical-graph-patterns]] |
