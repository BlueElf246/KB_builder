# rag-retrieval

Kỹ thuật retrieval trong RAG/LLM: vector store, các retriever (naive, parent document, self query, contextual compression/reranking), đánh giá RAG.

## Bài viết
- [[advanced-retriever-techniques]] — Bài Towards Data Science của Damian Gil giới thiệu 4 retriever của LangChain (Naive, Parent Document, Self Query, Contextual Compression/reranking) trên RAG review phim John Wick, kèm code Chroma và gợi ý RAGAS + LangSmith.
- [[graphrag-global-questions]] — Ba bài cho hai tình huống mà retrieval cục bộ thông thường kém: câu hỏi gắn với toàn bộ tập dữ liệu (tổng hợp chủ đề) và thông tin hữu ích bị phân tán rải rác.
- [[graphrag-reranking]] — Hai bài về chấm lại thứ hạng sau khi truy xuất: G-RAG đặt reranker GNN giữa retriever và reader; G-Retriever coi truy xuất trên đồ thị chữ là một bài toán Steiner Tree.
- [[graphrag-retrievers]] — Ba retriever mở rộng vector search đơn thuầng: sinh câu hỏi giả định cho từng chunk rồi so với chúng (hypothetical question); vector search trên chunk rồi traversal lấy thêm ngữ cảnh entity/quan hệ (g
- [[graphrag-surveys]] — Hai bài tổng quan về GraphRAG: bài 2024 định nghĩa quy trình (Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation); bài 2025 đưa khung theo thành phần (query processor, retriever
- [[treesearch-fts5-vs-embeddings]] — Trang 3.2 của wiki DeepWiki TreeSearch so sánh hai hướng retrieval: **FTS5 keyword-based** (BM25, zero dependency) với **vector embedding RAG** truyền thống — khác biệt kiến trúc, cơ chế truy xuất, be
- [[treesearch-overview]] — TreeSearch (repo `shibing624/TreeSearch`) là hệ thống retrieval **structure-aware**: index tài liệu thành **cây phân cấp theo cấu trúc tự nhiên** (heading Markdown, class/function code, phần tử XML) v
