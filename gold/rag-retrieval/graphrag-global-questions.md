---
topic: rag-retrieval
sources: [from-local-to-global-a-graph-rag-approach-to-query-focused-summarization#s0-s1, structrag-boosting-knowledge-intensive-reasoning-of-llms-via-inference-time-hybrid-information-structurization#s0-s1, lightrag-simple-and-fast-retrieval-augmented-generation#s0-s1]
updated: 2026-12-09
---

# GraphRAG cho câu hỏi tổng hợp và thông tin phân tán: From Local to Global, StructRAG, LightRAG

Ba bài cho hai tình huống mà retrieval cục bộ thông thường kém: câu hỏi gắn với toàn bộ tập dữ liệu (tổng hợp chủ đề) và thông tin hữu ích bị phân tán rải rác. Cách tiếp cận: dựng cấu trúc (cộng đồng + summary, cấu trúc theo task, graph hai cấp) rồi truy xuất theo cấu trúc đó.

## From Local to Global (Microsoft GraphRAG)

^[from-local-to-global-a-graph-rag-approach-to-query-focused-summarization#s0] Bài arXiv 2404.16130 (cs.CL, cs.AI, cs.IR, H.3.3; I.2.7), mã nguồn `microsoft/graphrag`.

^[from-local-to-global-a-graph-rag-approach-to-query-focused-summarization#s1] RAG thất bại với **câu hỏi toàn cục** như "chủ đề chính trong tập dữ liệu là gì", vì đó là nhiệm vụ query-focused summarization (QFS), không phải truy xuất dữ liệu cụ thể; còn các phương pháp QFS trước đó không mở rộng được cho khối lượng văn bản của RAG. GraphRAG dùng LLM dựng **chỉ mục đồ thị** hai bước: (1) suy ra entity knowledge graph từ tài liệu nguồn, (2) **pregenerate community summaries** cho các nhóm entity gắn kết. Với mỗi câu hỏi, mỗi community summary sinh một **partial response**, rồi tất cả partial responses được tổng hợp thành câu trả lời cuối. Với câu hỏi "sensemaking" toàn cục trên dữ liệu khoảng **1 triệu token**, GraphRAG cho kết quả tốt hơn đáng kể so với RAG thông thường về **độ toàn diện** và **độ đa dạng** của câu trả lời.

## StructRAG

^[structrag-boosting-knowledge-intensive-reasoning-of-llms-via-inference-time-hybrid-information-structurization#s0] Bài arXiv 2410.08815 (cs.CL, cs.AI), mã nguồn `Li-Z-Q/StructRAG`.

^[structrag-boosting-knowledge-intensive-reasoning-of-llms-via-inference-time-hybrid-information-structurization#s1] RAG hiện có kém với task cần **lập luận nhiều kiến thức** vì thông tin hữu ích bị **phân tán**, khó xác định và lập luận chung quanh bản augmentation nhiễu. StructRAG mô phỏng cách người chuyển thông tin thô thành các **kiến thức có cấu trúc**: chọn **loại cấu trúc tối ưu** cho task, tái cấu trúc tài liệu gốc thành cấu trúc đó, rồi suy luận theo cấu trúc. Thử nghiệm nhiều task cho thấy StructRAG đạt SOTA, mạnh nhất ở các tình huống khó.

## LightRAG

^[lightrag-simple-and-fast-retrieval-augmented-generation#s0] Bài arXiv 2410.05779 (cs.IR, cs.AI), mã nguồn `HKUDS/LightRAG`.

^[lightrag-simple-and-fast-retrieval-augmented-generation#s1] Hệ RAG hiện có dựa vào biểu diễn phẳng và thiếu nhận thức ngữ cảnh nên đưa ra câu trả lời rời rạc, bỏ sót quan hệ phức tạp. LightRAG **nhúng cấu trúc đồ thị** vào indexing và retrieval với **truy xuất hai cấp** (low-level và high-level), kết hợp **graph với vector**, và có thuật toán **cập nhật incremental** để hệ thống hiệu quả trong môi trường dữ liệu thay đổi nhanh. Thử nghiệm cho thấy cải thiện đáng kể về độ chính xác và tốc độ.

## Liên kết

- [[#From Local to Global (Microsoft GraphRAG)]] **PREREQUISITE_OF** → [[#LightRAG]] — cùng kết hợp graph vào indexing/retrieval, LightRAG thêm cấp truy xuất và cập nhật incremental
- [[#StructRAG]] **CONTRASTS_WITH** → [[#From Local to Global (Microsoft GraphRAG)]] — StructRAG tái cấu trúc theo task, GraphRAG theo cộng đồng + summary
- [[#LightRAG]] **USES** → [[#From Local to Global (Microsoft GraphRAG)]] — truy xuất hai cấp gần giống local + global

## Key Takeaways

- Câu hỏi toàn cục là QFS: cần pregenerate summary theo cộng đồng (Louvain/Leiden) rồi tổng hợp partial responses.
- Thông tin phân tán thì tái cấu trúc theo task (StructRAG) thay vì tăng kích thước đoạn.
- Graph + vector kết hợp, có cập nhật incremental (LightRAG) để giữ hiệu quả khi dữ liệu đổi.

## Liên quan

- [[graphrag-retrievers]] — retriever cụ thể cho chế độ global (từ cùng bộ nguồn)
- [[graphrag-retrievers]] — các retriever cục bộ
- [[graphrag-reranking]] — xếp hạng lại ứng viên
- [[graphrag-surveys]] — hai bài khảo sát cho bức tranh chung

## Nguồn

- [[from-local-to-global-a-graph-rag-approach-to-query-focused-summarization]] (silver) — https://graphrag.com/appendices/research/2404.16130
- [[structrag-boosting-knowledge-intensive-reasoning-of-llms-via-inference-time-hybrid-information-structurization]] (silver) — https://graphrag.com/appendices/research/2410.08815
- [[lightrag-simple-and-fast-retrieval-augmented-generation]] (silver) — https://graphrag.com/appendices/research/2410.05779
