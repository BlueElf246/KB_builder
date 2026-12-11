---
topic: rag-retrieval
sources: [don-t-forget-to-connect-improving-rag-with-graph-based-reranking#s0-s1, g-retriever-retrieval-augmented-generation-for-textual-graph-understanding-and-question-answering#s0-s1]
updated: 2026-12-09
---

# Xếp hạng lại (reranking) trong GraphRAG: G-RAG và G-Retriever

Hai bài về chấm lại thứ hạng sau khi truy xuất: G-RAG đặt reranker GNN giữa retriever và reader; G-Retriever coi truy xuất trên đồ thị chữ là một bài toán Steiner Tree. Cả hai đều nhằm khắc phục chỗ trải điểm đầu tiên rồi mới chọn kết quả.

## G-RAG: reranker GNN giữa retriever và reader

^[don-t-forget-to-connect-improving-rag-with-graph-based-reranking#s0] Bài arXiv 2405.18414 (cs.CL, cs.AI, cs.LG, cs.SI).

^[don-t-forget-to-connect-improving-rag-with-graph-based-reranking#s1] RAG chạy tốt khi tài liệu rõ ràng liên quan, nhưng kém khi tài liệu chỉ có thông tin một phần hoặc liên kết không rõ ràng. Tác giả giới thiệu **G-RAG**, reranker dựa trên mạng nơ-ron đồ thị (GNN) đặt giữa retriever và reader, kết hợp **kết nối giữa các tài liệu** với **ngữ nghĩa** (qua đồ thị Abstract Meaning Representation — AMR) để xếp hạng theo ngữ cảnh. Kết quả: G-RAG tốt hơn các phương pháp hiện hành với bộ nhớ tính toán nhỏ hơn; thử PaLM 2 làm reranker thì **kém hơn đáng kể**, cho thấy reranker vẫn cần dù khi đã có LLM lớn.

## G-Retriever: truy xuất trên đồ thị chữ là Steiner Tree

^[g-retriever-retrieval-augmented-generation-for-textual-graph-understanding-and-question-answering#s0] Bài arXiv 2402.07630 (cs.LG), mã nguồn `XiaoxinHe/G-Retriever`.

^[g-retriever-retrieval-augmented-generation-for-textual-graph-understanding-and-question-answering#s1] Mục tiêu: cho người dùng "trò chuyện với đồ thị" — hỏi trên đồ thị có thuộc tính bản text, trả lời và nổi bật phần đồ thị liên quan. Trước đó các công trình chỉ làm task đồ thị thông thường hoặc trả lời trên đồ thị nhỏ/tổng hợp. Bài đề xuất **G-Retriever**, cách RAG đầu tiên cho textual graph tổng quát: dựng benchmark **GraphQA**, gọi truy xuất trên đồ thị thành bài toán **Prize-Collecting Steiner Tree**, và fine-tune bằng **soft prompting**. Đánh giá: tốt hơn baseline trên nhiều task, mở rộng được với đồ thị lớn, giảm hallucination.

## Liên kết

- [[#G-RAG: reranker GNN giữa retriever và reader]] **CONTRASTS_WITH** → [[#G-Retriever: truy xuất trên đồ thị chữ là Steiner Tree]] — một bên xếp hạng lại ứng viên, một bên chọn tập ứng viên bằng tối ưu trên đồ thị

## Key Takeaways

- Reranking là bước nằm giữa truy xuất và sinh, và bằng chứng cho thấy nó quan trọng ngay cả khi reader là LLM lớn.
- G-RAG dùng GNN + AMR; G-Retriever dùng Steiner Tree + soft prompting.
- Cả hai đều giải quyết đúng hiện tượng "truy xuất được nhưng kết quả không phải cái cần".

## Liên quan

- [[advanced-retriever-techniques]] — Contextual Compression Retriever (reranking bằng cross-encoder, không graph)
- [[graphrag-retrievers]] — các retriever lấy ứng viên trước khi reranking
- [[graphrag-surveys]] — khung chung Graph-Guided Retrieval / Graph-Enhanced Generation

## Nguồn

- [[don-t-forget-to-connect-improving-rag-with-graph-based-reranking]] (silver) — https://graphrag.com/appendices/research/2405.18414
- [[g-retriever-retrieval-augmented-generation-for-textual-graph-understanding-and-question-answering]] (silver) — https://graphrag.com/appendices/research/2402.07630
