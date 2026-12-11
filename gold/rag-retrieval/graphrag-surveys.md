---
topic: rag-retrieval
sources: [graph-retrieval-augmented-generation-a-survey#s0-s1, retrieval-augmented-generation-with-graphs-graphrag#s0-s1]
updated: 2026-12-09
---

# Hai khảo sát GraphRAG: 2408.08921 và 2501.00309

Hai bài tổng quan về GraphRAG: bài 2024 định nghĩa quy trình (Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation); bài 2025 đưa khung theo thành phần (query processor, retriever, organizer, generator, data source) và rà theo từng domain.

## Graph Retrieval-Augmented Generation: A Survey (2408.08921)

^[graph-retrieval-augmented-generation-a-survey#s0] Bài arXiv 2408.08921 (cs.AI, cs.CL, cs.IR), repo `pengboci/GraphRAG-Survey`.

^[graph-retrieval-augmented-generation-a-survey#s1] RAG giúp LLM hạn chế hallucination, thiếu kiến thức domain và thông tin lỗi thời, nhưng quan hệ giữa các entity khiến retrieval khó. GraphRAG dùng thông tin cấu trúc của entity để truy xuất chính xác và đầy đủ hơn. Bài cho **khảo sát đầu tiên** về GraphRAG: định nghĩa quy trình gồm **Graph-Based Indexing**, **Graph-Guided Retrieval**, **Graph-Enhanced Generation**, trình bày công nghệ lõi và cách huấn luyện ở từng bước, rồi tác vụ downstream, ứng dụng, cách đánh giá và ca công nghiệp.

## Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)

^[retrieval-augmented-generation-with-graphs-graphrag#s0] Bài arXiv 2501.00309 (cs.IR, cs.CL, cs.LG), repo `Graph-RAG/GraphRAG`.

^[retrieval-augmented-generation-with-graphs-graphrag#s1] Graph mã hoá nhiều thông tin quan hệ đồng dạng, là nguồn cho RAG; nhưng khác RAG thông thường (nơi retriever, generator, dữ liệu nằm chung không gian embedding), dữ liệu đồ thị có dạng và domain riêng nên thiết kế GraphRAG theo domain là cần thiết. Bài đưa khung gồm **query processor**, **retriever**, **organizer**, **generator**, **data source**, rồi rà soát kỹ thuật GraphRAG cho từng domain và nêu thách thức.

## Liên kết

- [[#Graph Retrieval-Augmented Generation: A Survey (2408.08921)]] **PREREQUISITE_OF** → [[#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)]] — bài 2025 mở rộng khung theo domain

## Key Takeaways

- Quy trình GraphRAG ba bước: Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation.
- Khung theo thành phần: query processor, retriever, organizer, generator, data source.
- RAG thường gắn trục retrieval – generation trong không gian embedding; dữ liệu đồ thị cần thiết kế riêng theo domain.

## Liên quan

- [[graphrag-reranking]] — G-RAG, G-Retriever (chi tiết hai nhánh Graph-Guided Retrieval)
- [[graphrag-global-questions]] — local/global, StructRAG, LightRAG
- [[graphrag-retrievers]] — các retriever mẫu trong GraphRAG

## Nguồn

- [[graph-retrieval-augmented-generation-a-survey]] (silver) — https://graphrag.com/appendices/research/2408.08921
- [[retrieval-augmented-generation-with-graphs-graphrag]] (silver) — https://graphrag.com/appendices/research/2501.00309
