---
doc_id: deepwiki-treesearch-overview
title: "shibing624/TreeSearch"
bronze: "bronze/DeepWiki TreeSearch — Overview.md"
bronze_sha1: f6916c92f95b
source_url: https://deepwiki.com/shibing624/TreeSearch/1-overview
doc_type: repo
topic: rag-retrieval
topics_secondary: []
language: en
indexed: 2026-12-10
---

# shibing624/TreeSearch

Trang Overview của wiki DeepWiki sinh từ code repo shibing624/TreeSearch (last indexed 13 March 2026, cad5eb): TreeSearch là hệ thống retrieval **structure-aware** — index tài liệu thành cây phân cấp theo cấu trúc tự nhiên (heading Markdown, class/function code, XML) và truy xuất bằng **SQLite FTS5 keyword matching (BM25)** thay vì vector embedding. Zero dependency (Python stdlib + SQLite), async-first, benchmark QASPER/CodeSearchNet cho thấy recall@5 cao hơn embedding trên tài liệu (+29,5%) với query nhanh 217x.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L13-67 | prose, list | Khung trang DeepWiki: link repo, "Last indexed: 13 March 2026 (cad5eb)", và mục lục 47 trang wiki (Overview → Getting Started → Core Concepts → API Reference → … → FAQ). | [[treesearch-overview]] |
| s1 | Overview | L68-74 | prose, list | Heading trang + khung "Relevant source files": README.md, README_ZH.md, pyproject.toml. | [[treesearch-overview]] |
| s2 | Purpose and Scope | L75-82 | prose | TreeSearch = hệ thống retrieval structure-aware: index tài liệu thành cây phân cấp, truy xuất bằng SQLite FTS5 keyword matching; trang này giới thiệu kiến trúc, nguyên tắc thiết kế và bài toán nó giải. | [[treesearch-overview]] |
| s3 | The Problem: Context Loss in Traditional RAG | L83-99 | prose, table | Traditional RAG cắt tài liệu thành chunk cỡ cố định → phá cấu trúc, mất phân cấp heading, ngữ cảnh đứt gãy; bảng 6 dòng so Traditional RAG vs TreeSearch (preprocessing, retrieval, structure, dependencies, multi-document, API costs). | [[treesearch-overview#Bài toán: RAG chunk truyền thống làm mất ngữ cảnh]] |
| s4 | Core Approach: Trees + FTS5 | L100-110 | prose, list | Hai nguyên tắc: Structure Preservation (parse theo cấu trúc tự nhiên) và Keyword-Based Retrieval (FTS5 BM25, không embedding) — cho phép search độ trễ mili-giây trên hàng nghìn tài liệu kèm ngữ cảnh cấu trúc đầy đủ. | [[treesearch-overview#Cách tiếp cận: cây + FTS5]] |
| s5 | System Architecture | L111-124 | image, prose, list | Sơ đồ 1 (System Architecture) + 3 subsystem: Indexing Pipeline (parsers → trees → FTS5), Search Pipeline (pre-filters → score → merge), Storage Layer (document persistence + FTS5 indexing). | [[treesearch-overview#Kiến trúc hệ thống]] |
| s6 | Key Components | L125-126 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-overview#Các thành phần chính]] |
| s7 | Key Components › TreeSearch Class | L127-136 | prose, code:text | Class API chính cho người dùng: gộp indexing + search, khởi tạo lười và cập nhật incremental; kèm ví dụ khởi tạo TreeSearch trên project root + docs rồi search bằng câu hỏi tự nhiên. | [[treesearch-overview#Các thành phần chính]] |
| s8 | Key Components › FTS5Index | L137-153 | prose, list | Bọc SQLite FTS5, quản cả document persistence và full-text search; 2 chế độ persistent (ghi đĩa, dùng lại giữa các phiên) và in-memory; schema có các cột structure-aware với trọng số 5.0/10.0/2.0/1.0/2.0. | [[treesearch-overview#Các thành phần chính]] |
| s9 | Key Components › ParserRegistry and Parsers | L154-173 | prose, list | ParserRegistry điều phối đuôi file → parser theo định dạng; mọi parser xuất cùng cây: title, level, text, line_start/line_end, quan hệ cha-con; gồm MarkdownParser (H1-H6), PythonParser (AST), TreeSitterParser (tree-sitter 40+ ngôn ngữ), JSONParser/CSVParser/XMLParser và các parser binary tùy chọn. | [[treesearch-overview#Các thành phần chính]] |
| s10 | Key Components › PreFilter Protocol | L174-196 | prose, list, image | Protocol chấm điểm node khi search: FTS5 scorer (BM25), GrepFilter (literal/regex + ripgrep), CombinedScorer (gộp nhiều pre-filter); routing theo kiểu file tự chọn pre-filter (code dùng GrepFilter + FTS5); kèm sơ đồ 2 (Indexing and Search Data Flow với tên hàm). | [[treesearch-overview#Các thành phần chính]] |
| s11 | Design Principles | L197-198 | (chỉ có mục con) | Chỉ có mục con; heading không có nội dung riêng. | [[treesearch-overview#Nguyên tắc thiết kế]] |
| s12 | Design Principles › Zero Required Dependencies | L199-210 | prose, code:text | Zero runtime dependency — `dependencies = []` (pyproject.toml dòng 29); mọi tính năng dựa Python stdlib + SQLite; dependency tùy chọn nạp lười khi cần. | [[treesearch-overview#Nguyên tắc thiết kế]] |
| s13 | Design Principles › Async-First Design | L211-220 | prose, code:text | Hàm lõi (`build_index`, `search`) đều async với concurrency cấu hình được; có wrapper đồng bộ cho tiện, gọi bản async bên trong. | [[treesearch-overview#Nguyên tắc thiết kế]] |
| s14 | Design Principles › Structure-Aware Columns | L221-233 | prose, list | Khác FTS5 index phẳng: các cột tách lúc parse — front matter (YAML/TOML), code block, body text, title/summary — cho phép query nhắm vùng tài liệu cụ thể. | [[treesearch-overview#Nguyên tắc thiết kế]] |
| s15 | Design Principles › Incremental Indexing | L234-239 | prose | Bảng theo dõi hash file (mtime + size) để bỏ qua file không đổi; chỉ file sửa lại được re-parse ở lần gọi sau. | [[treesearch-overview#Nguyên tắc thiết kế]] |
| s16 | Performance Characteristics | L240-258 | prose, list | Nguồn hiệu năng: FTS5 inverted index (O(log N) so O(N) vector), ripgrep (10–100x nhanh hơn regex Python), async concurrency, in-memory mode; số điển hình: index 5.000 tài liệu < 10 giây, query < 10 ms, ~50–100 MB bộ nhớ cho 1.000 tài liệu in-memory. | [[treesearch-overview#Hiệu năng]] |
| s17 | Comparison with Vector Embedding RAG | L259-275 | table, prose | Bảng so 8 chỉ số: index 22.8s vs 0.1s (228x), query 199.7ms vs 0.9ms (217x), MRR tài liệu 0,4235 vs 0,3863, Recall@5 0,4259 vs 0,5514, MRR code 0,8483 vs 0,8433, Precision@1 code 0,7800 vs 0,8000; insight: code search ngang ngửa embedding, tài liệu thiên văn thì recall thắng nhờ giữ cấu trúc. | [[treesearch-overview#So với vector embedding RAG]] |
| s18 | Supported File Formats | L276-293 | prose, table | 40+ định dạng qua parser registry: Markdown, plain text (multi-pattern: ALL CAPS, số, số La Mã, chương Trung), Python (AST + regex), tree-sitter 40+ ngôn ngữ, data, web (BeautifulSoup4), documents (pageindex, python-docx); mọi parser xuất cùng schema cây. | [[treesearch-overview#Định dạng hỗ trợ]] |
| s19 | Use Cases | L294-305 | prose, list | Ba kịch bản tối ưu: Technical Documentation QA (cần nguyên section kèm ngữ cảnh heading), Codebase Search (tìm class/function có cấu trúc, không chỉ dòng grep), Long Document QA (sách, bài nghiên cứu — vị trí chương/mục quan trọng). | [[treesearch-overview#Use cases]] |
| s20 | Configuration System | L306-331 | prose, list | Config singleton toàn cục, ưu tiên: programmatic overrides > biến môi trường (prefix riêng) > built-in defaults; tham số chính: `max_nodes_per_doc` (5), `top_k_docs` (3), `max_concurrency` (5), tokenizer (jieba → bigram → char), trọng số cột FTS5. | [[treesearch-overview#Hệ thống cấu hình]] |
| s21 | Configuration System › On this page | L332-355 | list | Mục lục "On this page" của trang (anchor) + Next Steps link sang Installation, Quick Start, API Reference, Document Tree Structure, Indexing/Search System. | [[treesearch-overview]] |
