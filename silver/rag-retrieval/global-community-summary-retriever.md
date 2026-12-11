---
doc_id: global-community-summary-retriever
title: "Global Community Summary Retriever"
bronze: "bronze/graphrag-retrieval-strategies/Global Community Summary Retriever.md"
bronze_sha1: 4fe04ce8b41f
source_url: https://graphrag.com/reference/graphrag/global-community-summary-retriever
doc_type: article
topic: rag-retrieval
topics_secondary: []
language: en
indexed: 2026-12-09
---

# Global Community Summary Retriever

Cho câu hỏi 'toàn cục' (tổng hợp cả tập dữ liệu): lấy Community Summaries của một level và đưa cho LLM; graph cần entity, quan hệ và cộng đồng phân cấp.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Alternative Names | L13-18 | list | Các tên gọi khác: Microsoft GraphRAG, Global Retriever, Query Focused Summarization. | [[graphrag-retrievers]] |
| s2 | Required Graph Shape | L19-23 | image, prose | Yêu cầu dạng Lexical Graph with Extracted Entities and Community Summaries. | [[graphrag-retrievers]] |
| s3 | Context | L24-27 | prose | Câu hỏi toàn cục không nằm trong vài chunk nên các pattern cục bộ không phù hợp. | [[graphrag-retrievers]] |
| s4 | Description | L28-31 | prose | Trả về Community Summaries của một level cho LLM. | [[graphrag-retrievers]] |
| s5 | Usage | L32-35 | prose | Dùng cho câu hỏi tổng hợp/toàn cục; preprocessing đắt (entity extraction, community detection, summary). | [[graphrag-retrievers]] |
| s6 | Required pre-processing | L36-39 | prose | Dùng Louvain/Leiden để phân cấp cộng đồng, LLM tóm tắt từng cộng đồng. | [[graphrag-retrievers]] |
| s7 | Retrieval query | L40-49 | prose, code:plaintext | Cypher mẫu: lấy mọi community của level, trả full_content. | [[graphrag-retrievers]] |
| s8 | Variants | L50-57 | prose, list | Ba biến thể: local retriever bắt đầu từ vector search trên entity; vector search trên community summary rồi traversal; DRIFT (global rồi sinh câu hỏi local, xếp hạng lại). | [[graphrag-retrievers]] |
| s9 | Further reading | L58-64 | list | Danh sách bài/bài báo đọc thêm. | [[graphrag-retrievers]] |
| s10 | Existing Implementations | L65-68 | list | Danh sách implementation (Microsoft GraphRAG, Neo4j LLM Knowledge Graph Builder). | [[graphrag-retrievers]] |
