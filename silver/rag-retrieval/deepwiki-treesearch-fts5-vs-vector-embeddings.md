---
doc_id: deepwiki-treesearch-fts5-vs-vector-embeddings
title: "FTS5 vs Vector Embeddings"
bronze: "bronze/DeepWiki TreeSearch — FTS5 vs Vector Embeddings.md"
bronze_sha1: ddd856dae763
source_url: https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings
doc_type: repo
topic: rag-retrieval
topics_secondary: []
language: en
indexed: 2026-12-10
---

# FTS5 vs Vector Embeddings

Trang 3.2 của wiki DeepWiki TreeSearch: so sánh retrieval **FTS5 keyword-based** với vector embedding RAG truyền thống — khác biệt kiến trúc (cây giữ cấu trúc vs chunk phá cấu trúc), cơ chế truy xuất (BM25 vs cosine similarity), benchmark QASPER + CodeSearchNet và khuyến nghị dùng cái nào. Kết luận: FTS5 nhanh 74–217x, recall@5 tài liệu cao hơn (+29,5%), ngang ngửa trên code; embedding thắng precision câu hỏi tự nhiên.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L13-67 | prose, list | Khung trang: link repo, "Last indexed: 13 March 2026 (cad5eb)" và mục lục 47 trang wiki TreeSearch. | [[treesearch-fts5-vs-embeddings]] |
| s1 | FTS5 vs Vector Embeddings | L68-75 | prose, list | Heading trang + khung "Relevant source files": README.md, README_ZH.md, examples/benchmark/codesearchnet_benchmark.py, examples/benchmark/qasper_benchmark.py. | [[treesearch-fts5-vs-embeddings]] |
| s2 | Purpose and Scope | L76-85 | prose | Trang so sánh FTS5 keyword retrieval của TreeSearch với vector embedding RAG: khác biệt kiến trúc, hiệu năng, trade-off, benchmark QASPER (QA bài nghiên cứu) + CodeSearchNet (code search). | [[treesearch-fts5-vs-embeddings#Mục đích và phạm vi]] |
| s3 | Architectural Differences | L86-89 | prose | Khác biệt căn bản hai hướng nằm ở cách tài liệu được preprocessed và represented (dựng cây giữ cấu trúc so với chunking cỡ cố định). | [[treesearch-fts5-vs-embeddings#Khác biệt kiến trúc: tiền xử lý và biểu diễn]] |
| s4 | Architectural Differences › Document Preprocessing Pipeline Comparison | L90-107 | image, prose, table | Sơ đồ 1 (hai pipeline: Raw Document → Parser Registry → Hierarchical Tree → FTS5Index vs Raw Document → Chunk Splitter → Embedding Model → Vector Index) + bảng 5 khía cạnh: preprocessing, representation (dense vector vs inverted index), storage, dependencies, indexing cost. | [[treesearch-fts5-vs-embeddings#Khác biệt kiến trúc: tiền xử lý và biểu diễn]] |
| s5 | Chunking vs Structure Preservation | L108-109 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-fts5-vs-embeddings]] |
| s6 | Chunking vs Structure Preservation › Traditional RAG Chunking Approach | L110-124 | prose, image, list | ⚠ changed: `chunk_document_by_paragraph` cắt theo đoạn, tối đa 512 token: mất phân cấp heading, cắt dài section thành mảnh tùy ý, không di chuyển giữa section liên quan, phải gắn metadata giữ ngữ cảnh tối thiểu; kèm sơ đồ 2. | [[treesearch-fts5-vs-embeddings#Chunking phá cấu trúc — TreeSearch giữ cấu trúc]] |
| s7 | Chunking vs Structure Preservation › TreeSearch Structure Preservation | L125-148 | prose, image, list | ⚠ changed: `build_index` dùng parser theo định dạng (MarkdownParser H1-H6, PythonParser AST class/function, CodeParser regex Java/Go/JS/C++); mỗi node giữ title, level, text, line_start/line_end, parent_node_id; kèm sơ đồ 3. | [[treesearch-fts5-vs-embeddings#Chunking phá cấu trúc — TreeSearch giữ cấu trúc]] |
| s8 | Retrieval Mechanisms | L149-173 | prose, image, list | ⚠ changed: EmbeddingIndex.search: query → vector 512 chiều qua API call, cosine với mọi chunk, sort lấy top-K; ưu: bắt ngữ nghĩa (synonym, paraphrase); nhược: API call đắt mỗi query, mất khớp từ chính xác (tên biến), latency 100–200 ms; kèm sơ đồ 4. | [[treesearch-fts5-vs-embeddings#Cơ chế truy xuất]] |
| s9 | Retrieval Mechanisms › FTS5 Keyword Matching | L174-205 | prose, image, list | ⚠ changed: FTS5Index.search: tokenization (CJK jieba/bigram, English regex+stem) → FTS5 query với column weighting → BM25 (TF, IDF, chuẩn hoá độ dài, trọng số cột title 5.0, body 10.0, summary 2.0); ưu: 0,9 ms/query, khớp từ chính xác, không API; nhược: lệch từ vựng ("car" vs "automobile"); kèm sơ đồ 5. | [[treesearch-fts5-vs-embeddings#Cơ chế truy xuất]] |
| s10 | Benchmark Results | L206-207 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-fts5-vs-embeddings]] |
| s11 | Benchmark Results › QASPER: Academic Paper QA | L208-229 | prose, table, list | 50 câu hỏi × 18 bài nghiên cứu: MRR 0.4235 vs 0.3863 (embedding +9,6%), Precision@1 0.2553 vs 0.1915 (+33,3%), Recall@5 0.4259 vs 0.5514 (FTS5 +29,5%), index 22.8s vs 0.1s (228x), query 199.7ms vs 0.9ms (217x); trade-off precision vs recall: FTS5 lấy được mọi section chứa từ khoá, embedding khớp chính xác nhất. | [[treesearch-fts5-vs-embeddings#Benchmark QASPER: QA bài nghiên cứu]] |
| s12 | Benchmark Results › CodeSearchNet: Code Retrieval | L230-253 | prose, table, list | 50 query × 500 hàm Python: gần như ngang — MRR 0.8483 vs 0.8433, Precision@1 0.7800 vs **0.8000** (FTS5 +2,6%), Recall@5 0.9400 vs 0.9000; FTS5 nhanh 74x query, 10x index; lý do: query và code dùng chung từ vựng (tên hàm, comment), BM25 hiệu quả. | [[treesearch-fts5-vs-embeddings#Benchmark CodeSearchNet: code retrieval]] |
| s13 | Performance Characteristics | L254-255 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-fts5-vs-embeddings]] |
| s14 | Performance Characteristics › Query Latency Comparison | L256-267 | image, prose, list | ⚠ changed: Nguồn chênh lệch: network latency (API call 100–200 ms vs cục bộ), tính toán (inverted index dựng sẵn vs quét mọi vector), scale (FTS5 log N vs embedding O(N)); kèm sơ đồ 6. | [[treesearch-fts5-vs-embeddings#Đặc tính hiệu năng]] |
| s15 | Performance Characteristics › Indexing Cost Comparison | L268-284 | image, prose, table | ⚠ changed: Chi phí index: API ~$0,10–0,50/1M token vs $0; thời gian 10–30 s vs 1–5 s mỗi 1.000 docs; lưu trữ 10–50 MB vector vs 5–20 MB inverted index; cập nhật: re-embed chunk đổi vs insert FTS5 incremental; kèm sơ đồ 7. | [[treesearch-fts5-vs-embeddings#Đặc tính hiệu năng]] |
| s16 | Trade-offs and Use Cases | L285-286 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-fts5-vs-embeddings]] |
| s17 | Trade-offs and Use Cases › When to Use FTS5 | L287-312 | prose, list, code:text | ⚠ changed: Dùng FTS5 khi: code search (trùng từ vựng cao — "parse JSON config" khớp `def parse_json_config`), technical docs (thuật ngữ chính xác), zero-cost, query volume lớn (sub-ms), cập nhật incremental; hạn chế: lệch từ vựng, khoảng trống ngữ nghĩa, câu hỏi hội thoại. | [[treesearch-fts5-vs-embeddings#Khi nào dùng cái nào]] |
| s18 | Trade-offs and Use Cases › When to Use Vector Embeddings | L313-338 | prose, list, code:text | ⚠ changed: Dùng embedding khi: semantic search (từ khác văn bản — "How to speed up training?" khớp "accelerating model convergence"), câu hỏi tự nhiên, đa ngôn ngữ, domain fine-tuned; hạn chế: chi phí API, latency 100–200 ms, lỡ exact match, cần vector DB khi scale. | [[treesearch-fts5-vs-embeddings#Khi nào dùng cái nào]] |
| s19 | Trade-offs and Use Cases › Hybrid Approach: CombinedScorer | L339-357 | prose, code:text, list | ⚠ changed: `CombinedScorer` (treesearch/search.py) gộp GrepFilter (literal/regex cho symbol chính xác) + FTS5 scorer (BM25 ngữ cảnh rộng) — có cả precision (exact match) lẫn recall (biến thể từ khoá). | [[treesearch-fts5-vs-embeddings#Khi nào dùng cái nào]] |
| s20 | Implementation Details | L358-359 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-fts5-vs-embeddings]] |
| s21 | Implementation Details › Embedding Index Implementation | L360-369 | prose, code:text | ⚠ changed: Class `EmbeddingIndex` (qasper_benchmark.py 229-330) minh hoạ cách embedding: chunk embedding mảng numpy + cosine similarity khi search. | [[treesearch-fts5-vs-embeddings#Chi tiết hiện thực]] |
| s22 | Implementation Details › FTS5 Index Implementation | L370-381 | prose, code:text | ⚠ changed: Class `FTS5Index` (treesearch/fts.py): keyword search trên SQLite FTS5 virtual tables. | [[treesearch-fts5-vs-embeddings#Chi tiết hiện thực]] |
| s23 | Summary | L382-408 | prose, list | FTS5 mạnh về: tốc độ (74–217x query, 10–228x index), chi phí 0, code search ngang ngửa (MRR 0.84 vs 0.85), recall tài liệu (+29% QASPER), exact match; embedding mạnh về: precision câu hỏi tự nhiên (+9,6% MRR), đồng nghĩa/paraphrase, đa ngôn ngữ, fine-tune; khuyến nghị: FTS5 cho code/docs/ Khối lượng lớn, embedding cho semantic NL; với docs + codebase, FTS5 cho độ chính xác tương đương với hiệu năng 100x+ và zero dependency. | [[treesearch-fts5-vs-embeddings#Tổng kết]] |
| s24 | Summary › On this page | L409-434 | list | Mục lục "On this page" của trang (anchor). | [[treesearch-fts5-vs-embeddings]] |
