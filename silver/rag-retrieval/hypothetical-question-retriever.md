---
doc_id: hypothetical-question-retriever
title: "Hypothetical Question Retriever"
bronze: "bronze/graphrag-retrieval-strategies/Hypothetical Question Retriever.md"
bronze_sha1: 480711facb32
source_url: https://graphrag.com/reference/graphrag/hypothetical-question-retriever
doc_type: article
topic: rag-retrieval
topics_secondary: []
language: en
indexed: 2026-12-09
---

# Hypothetical Question Retriever

Thay vì so vector câu hỏi với chunk, sinh sẵn câu hỏi giả định cho dứng chunk (LLM) rồi so vector câu hỏi với các câu hỏi này, trả về chunk tương ứng.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Required Graph Shape | L13-17 | image, prose | Yêu cầu dạng Lexical Graph with Hypothetical Questions. | [[graphrag-retrievers]] |
| s2 | Context | L18-21 | prose | Vector similarity giữa câu hỏi và chunk thường thấp; nếu có question-chunk pairs thì so với question embeddings tốt hơn. | [[graphrag-retrievers]] |
| s3 | Description | L22-25 | prose | Nhúng câu hỏi, tìm k câu hỏi giống nhất, trả chunk liên quan. | [[graphrag-retrievers]] |
| s4 | Usage | L26-29 | prose | Tốt hơn question-to-chunk nhưng tốn thêm LLM để sinh câu hỏi. | [[graphrag-retrievers]] |
| s5 | Required pre-processing | L30-33 | prose | LLM sinh câu hỏi giả định cho từng chunk, nhúng, lưu quan hệ chunk–câu hỏi. | [[graphrag-retrievers]] |
| s6 | Retrieval Query | L34-41 | code:cypher | Cypher mẫu: từ chunk đi HAS_QUESTION, dedup chunk theo max(score). | [[graphrag-retrievers]] |
| s7 | Resources | L42-45 | list | Danh sách bài đọc thêm. | [[graphrag-retrievers]] |
| s8 | Existing Implementations | L46-49 | list | Implementation có sẵn (LangChain MultiVector Retriever). | [[graphrag-retrievers]] |
| s9 | Example Implementations | L50-53 | list | Implementation mẫu (LangChain Neo4j Advanced RAG). | [[graphrag-retrievers]] |
| s10 | Notes | L54-56 | prose | Giống HyDE: đưa câu hỏi và text về cùng vùng không gian vector; khác ở chỗ sinh câu hỏi thay vì câu trả lời giả. | [[graphrag-retrievers]] |
