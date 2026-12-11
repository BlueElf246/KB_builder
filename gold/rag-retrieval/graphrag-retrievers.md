---
topic: rag-retrieval
sources: [hypothetical-question-retriever#s1-s10, graph-enhanced-vector-search#s1-s11, global-community-summary-retriever#s1-s10]
updated: 2026-12-09
---

# Các retriever trong GraphRAG: hypothetical question, graph-enhanced vector, global community summary

Ba retriever mở rộng vector search đơn thuầng: sinh câu hỏi giả định cho từng chunk rồi so với chúng (hypothetical question); vector search trên chunk rồi traversal lấy thêm ngữ cảnh entity/quan hệ (graph-enhanced vector search); và trả community summary cho câu hỏi toàn cục (global community summary).

## Hypothetical Question Retriever

### Bối cảnh và cách làm

^[hypothetical-question-retriever#s2] Vector similarity giữa embedding câu hỏi và embedding chunk thường thấp. Nếu có cặp question–chunk, so vector câu hỏi với các **question embedding** cho kết quả tốt hơn nhiều so với so với chunk gốc.

^[hypothetical-question-retriever#s3] Nhúng câu hỏi bằng cùng embedder dùng để nhúng câu hỏi giả định, vector search trên các câu hỏi đã sinh, lấy `k` câu hỏi giống nhất rồi trả chunk liên quan.

^[hypothetical-question-retriever#s1] Yêu cầu dạng **Lexical Graph with Hypothetical Questions**.

^[hypothetical-question-retriever#s7] Truy vấn Cypher mẫu:

```cypher
MATCH (node)<-[:HAS_QUESTION]-(chunk)
WITH chunk, max(score) AS score // deduplicate chunks
RETURN chunk.text AS text, score, {} AS metadata
```

^[hypothetical-question-retriever#s8] Implementation có sẵn: LangChain MultiVector Retriever (hypothetical queries).
^[hypothetical-question-retriever#s9] Ví dụ: LangChain Templates Neo4j Advanced RAG.
^[hypothetical-question-retriever#s7] Tài nguyên tham khảo: bài "Implementing advanced RAG strategies with Neo4j" (November 2023).

^[hypothetical-question-retriever#s10] Cách này giống HyDE: đưa câu hỏi và text về gần nhau trong không gian vector. Khác điểm: hypothetical question sinh **câu hỏi** giả định để khớp với câu hỏi người dùng; HyDE sinh **câu trả lời** giả định (không dùng dữ liệu nền) rồi so với chunk thật. HyDE thuộc pha preprocessing, không cần dạng graph riêng.

### Chi phí và cách dựng

^[hypothetical-question-retriever#s4] Kết quả vector search tốt hơn question-to-chunk (dùng trong Basic Retriever, Parent-Child Retriever) nhưng cần xử lý và chi phí LLM để sinh câu hỏi.

^[hypothetical-question-retriever#s5] Dựng: LLM sinh câu hỏi giả định mà chunk trả lời được; nhúng câu hỏi; lưu quan hệ giữa câu hỏi và chunk chứa câu trả lời.

## Graph-Enhanced Vector Search

### Bối cảnh và cách làm

^[graph-enhanced-vector-search#s3] Vấn đề lớn nhất của GraphRAG cơ bản là khó tìm đủ ngữ cảnh: ngữ cảnh nằm rải rác nhiều chunk không được tìm thấy. Nối các thực thể thật giữa các chunk rồi truy xuất quan hệ cùng vector search cho ngữ cảnh bổ sung, đồng thời nối được các chunk với nhau qua mạng entity.

^[graph-enhanced-vector-search#s4] Nhúng câu hỏi bằng cùng embedder dùng khi dựng embedding; vector similarity search trên chunk lấy `k` chunk giống nhất; từ đó **traversal** để lấy thêm ngữ cảnh.

^[graph-enhanced-vector-search#s2] Yêu cầu dạng **Lexical Graph with Extracted Entities**.
^[graph-enhanced-vector-search#s1] Tên gọi khác: Graph + Vector, Augmented Vector Search.

^[graph-enhanced-vector-search#s7] Truy vấn Cypher mẫu:

```cypher
MATCH (node)-[:PART_OF]->(d:Document)
CALL { WITH node
  MATCH (node)-[:HAS_ENTITY]->(e)
  MATCH path=(e)(()-[rels:!HAS_ENTITY&!PART_OF]-()){0,2}(:!Chunk&!Document)
  …
  RETURN …}
RETURN …
```

^[graph-enhanced-vector-search#s8] Bốn biến thể: (a) **entity disambiguation** — gộp entity cùng nghĩa thực tế bằng entity linking (ví dụ bài của Neo4j dùng **LlamaIndex** với Relik để entity linking và trích quan hệ); (b) **question-guided/schema-defined extraction** — hướng LLM trích theo schema hoặc bộ câu hỏi để giảm khối lượng (ví dụ thư viện schema **WhyHow.AI**); (c) **entity embeddings** — nhúng cả mô tả entity/quan hệ để dùng cho vector search và dẫn traversal; (d) **ontology-driven traversal** — traversal theo ontology thay vì hard-code.
^[graph-enhanced-vector-search#s9] Tham khảo thêm: video "Going Meta - Ep 23: Advanced RAG patterns with Knowledge Graphs" (December 2023).
^[graph-enhanced-vector-search#s6] Dựng: dùng LLM trích entity và quan hệ từ chunk, nạp triple vào graph.
^[graph-enhanced-vector-search#s11] Ví dụ implementation: Neo4j Knowledge Graph Builder.

^[graph-enhanced-vector-search#s5] Ích lợi: trả ngữ cảnh giàu hơn vector search đơn thuầng (Basic Retriever, Parent-Child Retriever) vì traversal lấy được tương tác giữa entity. Đánh đổi: preprocessing đắt; ngữ cảnh trả về có thể lớn hơn nhiều, LLM phải xử lý được.

## Global Community Summary Retriever

### Bối cảnh và cách làm

^[global-community-summary-retriever#s3] Một số câu hỏi về toàn bộ tập dữ liệu không chỉ liên quan đến vài chunk mà tìm thông điệp chung; các pattern cục bộ không phù hợp.

^[global-community-summary-retriever#s4] Cho một level cộng đồng, truy xuất **Community Summaries** và đưa cho LLM.
^[global-community-summary-retriever#s2] Yêu cầu dạng **Lexical Graph with Extracted Entities and Community Summaries**.
^[global-community-summary-retriever#s1] Tên gọi khác: Microsoft GraphRAG, Global Retriever, Query Focused Summarization.

^[global-community-summary-retriever#s7] Truy vấn mẫu:

```plaintext
MATCH (c:__Community__)
WHERE c.level = $level
RETURN c.full_content AS output
```

Mặc định **không** dùng vector search để chọn community — lấy hết level rồi đưa cho LLM (có thể theo lô).

^[global-community-summary-retriever#s8] Ba biến thể: (a) **local retriever** bắt đầu bằng vector search trên entity embeddings rồi traversal tới chunk/community; (b) vector search trên **community summary** trước để chọn subgraph rồi traversal xuống entity/chunk; (c) **DRIFT** — nhiều bước, đầu tiên tìm cộng đồng bằng vector/generic, rồi sinh thêm câu hỏi để tìm local, xếp hạng lại toàn bộ kết quả rồi dùng chung.
^[global-community-summary-retriever#s9] Đọc thêm: bài "From Local to Global" (arXiv 2404.16130, April 2024), Neo4j + LangChain dựng graph (July 2024), "Integrating Microsoft GraphRAG into Neo4j" (July 2024), blog DRIFT Search.
^[global-community-summary-retriever#s10] Implementation: Microsoft GraphRAG, Neo4j LLM Knowledge Graph Builder with GDS.

^[global-community-summary-retriever#s5] Ích lợi: cho câu hỏi tổng hợp/toàn cục. Đánh đổi: dựng pattern tốn công (entity & relationship extraction, community detection, community summarization); phải cân nhắc nhiệm vụ nào giao cho LLM để giữ chi phí preprocessing.

^[global-community-summary-retriever#s6] Dựng: ngoài trích entity/quan hệ, cần tạo cộng đồng phân cấp bằng **Louvain** hoặc **Leiden**; LLM tóm tắt entity và quan hệ của từng cộng đồng thành Community Summary.

## Liên kết

- [[#Hypothetical Question Retriever]] **CONTRASTS_WITH** → [[#Graph-Enhanced Vector Search]] — cùng sửa chỗ so khớp kém: một bên đổi vào trước vector, một bên mở rộng ngữ cảnh sau vector
- [[#Graph-Enhanced Vector Search]] **PREREQUISITE_OF** → [[#Global Community Summary Retriever]] — cùng dựng trên entity/quan hệ trích bằng LLM
- [[#Global Community Summary Retriever]] **CONTRASTS_WITH** → [[#Hypothetical Question Retriever]] — toàn cục (community summary) so với cục bộ (chunk/câu hỏi)
- [[#Graph-Enhanced Vector Search]] **USES** → [[#Hypothetical Question Retriever]] — entity embeddings là tín hiệu dẫn traversal

## Key Takeaways

- Vector search một mình không đủ: hypothetical question sửa **đầu vào**, graph-enhanced vector sửa **ngữ cảnh đầu ra**, community summary sửa **câu hỏi toàn cục**.
- Hypothetical question và HyDE cùng một ý tưởng "đưa về cùng vùng không gian vector", khác nhau ở thứ sinh ra (câu hỏi vs câu trả lời giả).
- Global retriever đòi preprocessing nặng (Louvain/Leiden + LLM tóm tắt) nhưng là cách duy nhất trong nhóm cho câu hỏi tổng hợp.
- Graph-enhanced vector traversal có thể trả về ngữ cảnh rất lớn — LLM phải xử lý được.

## Liên quan

- [[lexical-graph-patterns]] — dạng graph (Lexical Graph with Extracted Entities / with Hypothetical Questions / with Community Summaries)
- [[graphrag-global-questions]] — local + global kết hợp, StructRAG, LightRAG
- [[graphrag-reranking]] — khi đã có ứng viên, xếp hạng lại bằng graph
- [[advanced-retriever-techniques]] — retriever và reranking không graph (naive, parent document, self query, contextual compression)

## Nguồn

- [[hypothetical-question-retriever]] (silver) — https://graphrag.com/reference/graphrag/hypothetical-question-retriever
- [[graph-enhanced-vector-search]] (silver) — https://graphrag.com/reference/graphrag/graph-enhanced-vector-search
- [[global-community-summary-retriever]] (silver) — https://graphrag.com/reference/graphrag/global-community-summary-retriever
