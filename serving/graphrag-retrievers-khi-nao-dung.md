---
question: "GraphRAG có những retriever nào và khi nào dùng cái nào?"
asked: 2026-12-10
topics: [rag-retrieval, knowledge-graphs]
based_on:
  - rag-retrieval/graphrag-retrievers#Hypothetical Question Retriever  (2026-12-09)
  - rag-retrieval/graphrag-retrievers#Graph-Enhanced Vector Search  (2026-12-09)
  - rag-retrieval/graphrag-retrievers#Global Community Summary Retriever  (2026-12-09)
  - rag-retrieval/graphrag-reranking#G-RAG: reranker GNN giữa retriever và reader  (2026-12-09)
  - rag-retrieval/graphrag-reranking#G-Retriever: truy xuất trên đồ thị chữ là Steiner Tree  (2026-12-09)
  - rag-retrieval/graphrag-global-questions#From Local to Global (Microsoft GraphRAG)  (2026-12-09)
  - rag-retrieval/graphrag-global-questions#LightRAG  (2026-12-09)
  - rag-retrieval/graphrag-global-questions#StructRAG  (2026-12-09)
  - rag-retrieval/graphrag-surveys#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)  (2026-12-09)
  - knowledge-graphs/graphrag-tong-quan#Cách GraphRAG hoạt động  (2026-12-10)
---

# GraphRAG: các retriever và khi nào dùng cái nào?

GraphRAG có ba nhóm retriever chính — **hypothetical question** (sửa đầu vào so khớp), **graph-enhanced vector search** (mở rộng ngữ cảnh sau khi tìm), **global community summary** (cho câu hỏi toàn cục) — cộng bước **xếp hạng lại** (reranking) sau truy xuất; chọn cái nào theo dạng câu hỏi và chi phí dựng graph.

## Bảng chọn

| Retriever | Yêu cầu graph | Dùng khi | Đánh đổi |
| --- | --- | --- | --- |
| Basic / Parent-Child | Lexical Graph (parent-child) | câu hỏi trỏ tới nội dung rõ ràng trong chunk | đơn giản nhất; ngữ cảnh có thể thiếu |
| **Hypothetical Question** | Lexical Graph with Hypothetical Questions | vector similarity giữa câu hỏi và chunk thấp | cần LLM sinh câu hỏi cho từng chunk |
| **Graph-Enhanced Vector Search** | Lexical Graph with Extracted Entities | cần ngữ cảnh rải rác nhiều chunk, nối qua entity | preprocessing đắt; ngữ cảnh trả về có thể rất lớn |
| **Global Community Summary** | Lexical Graph + community summaries | câu hỏi **toàn cục** (tổng hợp chủ đề cả tập dữ liệu) | dựng tốn công nhất (entity + Louvain/Leiden + LLM tóm tắt) |
| Reranking (G-RAG / G-Retriever) | graph + AMR / Steiner Tree | truy xuất được nhưng kết quả chưa phải cái cần | thêm một bước tính toán giữa retriever và reader |

## Chi tiết từng retriever

- **Hypothetical Question Retriever**: sinh sẵn câu hỏi giả định cho từng chunk (LLM), nhúng, lưu quan hệ chunk–câu hỏi; lúc truy xuất nhúng câu hỏi người dùng, so với các câu hỏi giả định, lấy `k` câu hỏi giống nhất rồi trả chunk tương ứng (Cypher: `MATCH (node)<-[:HAS_QUESTION]-(chunk)`, dedup chunk theo `max(score)`).
- **Graph-Enhanced Vector Search**: nhúng câu hỏi, vector search trên chunk lấy `k` chunk, rồi **traversal** từ các chunk qua entity để lấy thêm ngữ cảnh; có 4 biến thể: entity disambiguation, question-guided/schema-defined extraction, entity embeddings, ontology-driven traversal.
- **Global Community Summary Retriever**: dựng cộng đồng phân cấp bằng Louvain/Leiden, LLM tóm tắt từng cộng đồng; lúc truy xuất lấy mọi community của một level đưa cho LLM (mặc định không vector search); có biến thể DRIFT — global rồi sinh câu hỏi local, xếp hạng lại.
- **Reranking**: G-RAG (GNN + AMR) đặt giữa retriever và reader; G-Retriever coi truy xuất trên đồ thị là bài toán Prize-Collecting Steiner Tree.

## Khung chung

Theo khảo sát 2025: GraphRAG gồm **query processor, retriever, organizer, generator, data source** — reranking nằm ở bước "organizer". Bài 2024 định nghĩa ba pha: Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation.

```mermaid
flowchart LR
    U["Câu hỏi<br/>người dùng"] --> QP["① Query processor<br/>trích thực thể & quan hệ<br/>từ câu hỏi, khớp với node"]
    DS[("⑤ Data source<br/>knowledge graph<br/>(Neo4j, Neptune…)")] --> R["② Retriever<br/>graph traversal<br/>lấy ra subgraph"]
    QP --> R
    R --> O["③ Organizer<br/>sắp xếp lại ngữ cảnh —<br/>reranking nằm ở đây"]
    O --> G["④ Generator<br/>ngữ cảnh vào prompt<br/>→ sinh câu trả lời"]
    G --> A["Câu trả lời"]
```

| Thành phần | Vai trò |
| --- | --- |
| ① Query processor | LLM trích thực thể & quan hệ từ câu hỏi, khớp với node trên graph (bước *query processing*) |
| ② Retriever | graph traversal lấy ra **subgraph** kèm ngữ cảnh cạnh (bước *graph retrieval*); các biến thể ở bảng trên |
| ③ Organizer | sắp xếp lại kết quả truy xuất — **reranking** nằm giữa truy xuất và sinh (G-RAG đặt "giữa retriever và reader") |
| ④ Generator | ngữ cảnh đưa vào prompt (*context augmentation*) rồi LLM sinh câu trả lời (*response generation*) |
| ⑤ Data source | knowledge graph đã dựng — khác RAG thường: retriever/generator/dữ liệu **không** chung không gian embedding, phải thiết kế theo domain |

(Bài 2024 nhìn cùng thứ tự theo 3 pha: Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation.)

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

**Bài toán.** Khi hỏi một câu hỏi trên kho tài liệu đã dựng thành "đồ thị kiến thức", hệ thống cần quyết định **tìm bằng cách nào** để lấy đúng ngữ cảnh đưa cho AI trả lời.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Retriever | Cách hệ thống tìm thông tin để trả lời |
| Chunk | Một mảnh văn bản nhỏ cắt ra từ tài liệu |
| Entity / quan hệ | Sự vật, tổ chức, người… và mối liên hệ giữa chúng, được trích tự động |
| Community summary | Bản tóm tắt cho một nhóm các sự vật liên quan chặt với nhau |
| HyDE | Sinh sẵn câu hỏi/câu trả lời giả để làm khớp phép so sánh |
| Reranking | Xếp lại thứ hạng kết quả sau khi truy xuất |

### Từng bước bằng lời thường

1. Câu hỏi đơn giản, nội dung nằm gọn trong một đoạn: dùng tìm kiếm vector thường (hoặc parent-child để có ngữ cảnh đủ).
2. Câu hỏi mà so trực tiếp với đoạn văn không khớp: sinh trước các **câu hỏi** mà mỗi đoạn trả lời được, rồi so câu hỏi với câu hỏi.
3. Câu hỏi cần bối cảnh rải rác: tìm đoạn bằng vector rồi **đi theo đồ thị** xem những sự vật trong đoạn liên hệ với ai.
4. Câu hỏi về **toàn bộ** kho: dùng bản tóm tắt theo nhóm (cộng đồng), mỗi nhóm đưa một phần trả lời rồi gộp lại.
5. Kết quả tìm được nhiều nhưng lộn xộn: **xếp hạng lại** bằng đồ thị (hoặc LLM) trước khi trả lời.

## Dựa trên

- [[graphrag-retrievers#Hypothetical Question Retriever]] — cách làm, Cypher, chi phí, so với HyDE
- [[graphrag-retrievers#Graph-Enhanced Vector Search]] — traversal sau vector, 4 biến thể, Cypher
- [[graphrag-retrievers#Global Community Summary Retriever]] — Louvain/Leiden, truy vấn, DRIFT
- [[graphrag-reranking#G-RAG: reranker GNN giữa retriever và reader]] — reranker giữa retriever và reader
- [[graphrag-reranking#G-Retriever: truy xuất trên đồ thị chữ là Steiner Tree]] — Steiner Tree + GraphQA
- [[graphrag-global-questions#From Local to Global (Microsoft GraphRAG)]] — community summary cho câu hỏi toàn cục
- [[graphrag-global-questions#LightRAG]] — truy xuất hai cấp, cập nhật incremental
- [[graphrag-global-questions#StructRAG]] — tái cấu trúc theo task
- [[graphrag-surveys#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)]] — khung query processor/retriever/organizer/generator
- [[graphrag-tong-quan#Cách GraphRAG hoạt động]] — bối cảnh tổng quan

## Câu hỏi liên quan

- [[lineage-serv-supplier-leadtime-baseline]] — ví dụ lineage một pipeline GraphRAG trong dự án
