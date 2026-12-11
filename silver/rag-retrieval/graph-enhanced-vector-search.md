---
doc_id: graph-enhanced-vector-search
title: "Graph-Enhanced Vector Search"
bronze: "bronze/graphrag-retrieval-strategies/Graph-Enhanced Vector Search.md"
bronze_sha1: c85ef9816056
source_url: https://graphrag.com/reference/graphrag/graph-enhanced-vector-search
doc_type: article
topic: rag-retrieval
topics_secondary: []
language: en
indexed: 2026-12-09
---

# Graph-Enhanced Vector Search

Trộn vector search với graph: nhúng câu hỏi, vector search trên chunk rồi traversal từ chunk tìm được để lấy thêm ngữ cảnh entity/quan hệ; đòi hỏi trích entity bằng LLM khi dựng graph.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Alternative Names | L13-17 | list | Các tên gọi khác: Graph + Vector, Augmented Vector Search. | [[graphrag-retrievers]] |
| s2 | Required Graph Shape | L18-22 | image, prose | Yêu cầu dạng Lexical Graph with Extracted Entities. | [[graphrag-retrievers]] |
| s3 | Context | L23-26 | prose | Vấn đề của GraphRAG cơ bản là khó tìm đủ ngữ cảnh; nối entity giữa các chunk giúp trả thêm ngữ cảnh. | [[graphrag-retrievers]] |
| s4 | Description | L27-30 | prose | Nhúng câu hỏi, vector search trên chunk lấy k chunk gần nhất, rồi traversal từ bbộ đó để lấy thêm ngữ cảnh. | [[graphrag-retrievers]] |
| s5 | Usage | L31-34 | prose | Trả ngữ cảnh giàu hơn vector search đơn thuầa nhưng tốn preprocessing và ngữ cảnh trả về có thể rất lớn. | [[graphrag-retrievers]] |
| s6 | Required pre-processing | L35-38 | prose | Dùng LLM trích entity và quan hệ từ chunk, nạp triple vào graph. | [[graphrag-retrievers]] |
| s7 | Retrieval Query | L39-50 | code:cypher | Cypher mẫu: từ chunk đi HAS_ENTITY rồi mở rộng 0–2 bước, bỏ HAS_ENTITY/PART_OF. | [[graphrag-retrievers]] |
| s8 | Variants | L51-59 | prose, list | Bốn biến thể: entity disambiguation, question-guided/schema-defined extraction, entity embeddings, ontology-driven traversal. | [[graphrag-retrievers]] |
| s9 | Further reading | L60-63 | list | Danh sách video/bài đọc thêm. | [[graphrag-retrievers]] |
| s10 | Existing Implementations | L64-65 | (trống) | Không có nội dung (mục trống). | [[graphrag-retrievers]] |
| s11 | Example Implementations | L66-68 | list | Danh sách implementation mẫu (Neo4j Knowledge Graph Builder). | [[graphrag-retrievers]] |
