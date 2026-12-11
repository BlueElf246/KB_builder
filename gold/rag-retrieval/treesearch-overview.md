---
topic: rag-retrieval
sources: [deepwiki-treesearch-overview#s0-s21]
updated: 2026-12-10
---

# TreeSearch — truy xuất structure-aware bằng cây tài liệu + SQLite FTS5

TreeSearch (repo `shibing624/TreeSearch`) là hệ thống retrieval **structure-aware**: index tài liệu thành **cây phân cấp theo cấu trúc tự nhiên** (heading Markdown, class/function code, phần tử XML) và truy xuất bằng **SQLite FTS5 keyword matching (BM25)** — không embedding. Zero dependency (Python stdlib + SQLite), async-first, và benchmark cho thấy recall@5 trên tài liệu cao hơn embedding 29,5% với query nhanh 217x. Trang này là Overview của wiki DeepWiki sinh từ code repo (last indexed 13 March 2026, commit `cad5eb`; nguồn chính: README.md, README_ZH.md, pyproject.toml).

## Bài toán: RAG chunk truyền thống làm mất ngữ cảnh   ^[deepwiki-treesearch-overview#s3]

RAG truyền thống cắt tài liệu thành **chunk cỡ cố định** trước khi truy xuất — cách làm này phá cấu trúc tài liệu, mất phân cấp heading, và cắt ngữ cảnh tại ranh giới tùy ý. Hỏi "How does authentication work?" thì hệ chunk có thể trả về các mảnh từ nhiều section khác nhau mà không giữ cấu trúc tổ chức gốc.

| Aspect | Traditional RAG | TreeSearch |
| --- | --- | --- |
| Preprocessing | Cắt chunk cỡ cố định + embed | Parse cấu trúc → dựng cây |
| Retrieval | Vector similarity search | FTS5 keyword matching |
| Structure | Mất sau khi chunk | Giữ nguyên thành phân cấp cây |
| Dependencies | Vector DB + embedding model | Chỉ SQLite |
| Multi-document | Cần vector DB routing | FTS5 chấm điểm xuyên tài liệu |
| API costs | Cần embedding API | Không gọi API |

## Cách tiếp cận: cây + FTS5   ^[deepwiki-treesearch-overview#s4]

Hai nguyên tắc: (1) **Structure Preservation** — tài liệu được parse thành cây phân cấp theo cấu trúc tự nhiên; (2) **Keyword-Based Retrieval** — inverted index SQLite FTS5 chấm điểm BM25, không embedding. Kết hợp cho phép search độ trễ mili-giây trên hàng nghìn tài liệu mà vẫn giữ nguyên ngữ cảnh cấu trúc.

## Kiến trúc hệ thống   ^[deepwiki-treesearch-overview#s5]

![[bronze/attachments/DeepWiki TreeSearch — Overview-1.svg]]

Ba subsystem: **Indexing Pipeline** (file qua parsers → dựng cây → lưu vào FTS5), **Search Pipeline** (pre-filters → chấm điểm node → gộp kết quả), **Storage Layer** (quản document persistence + FTS5 indexing).

## Các thành phần chính   ^[deepwiki-treesearch-overview#s6] ^[deepwiki-treesearch-overview#s7] ^[deepwiki-treesearch-overview#s8] ^[deepwiki-treesearch-overview#s9] ^[deepwiki-treesearch-overview#s10]

**Class `TreeSearch`** — API chính: gộp indexing + search, khởi tạo lười và cập nhật incremental:

```
from treesearch import TreeSearch
ts = TreeSearch("project_root/", "docs/")
results = ts.search("How does auth work?")
```

**`FTS5Index`** — bọc SQLite FTS5, quản cả document persistence lẫn full-text search; hai chế độ: **persistent** (`db_path="file.db"` — index ghi đĩa, dùng lại giữa các phiên) và **in-memory** (`db_path=None` — giữ trong RAM, mất khi thoát). Schema có các cột structure-aware chấm điểm có trọng số: `title` (5.0), `body` (10.0), `summary` (2.0), `code_blocks` (1.0), `front_matter` (2.0).

**`ParserRegistry` và parsers** — điều phối đuôi file sang parser theo định dạng; mọi parser xuất **cùng cấu trúc cây**: `title` (tên section/node), `level` (độ sâu), `text` (nội dung), `line_start`/`line_end` (vị trí nguồn), quan hệ cha–con:

- `MarkdownParser`: trích H1–H6
- `PythonParser`: class/function qua module AST (kèm signature)
- `TreeSitterParser`: 40+ ngôn ngữ qua tree-sitter
- `JSONParser`, `CSVParser`, `XMLParser`: parse theo cấu trúc
- `PDFParser`, `DOCXParser`, `HTMLParser`: hỗ trợ định dạng binary tùy chọn

**PreFilter Protocol** — interface chấm điểm node khi search; ba hiện thực: **FTS5 scorer** (BM25 cho keyword), **GrepFilter** (literal/regex tăng tốc bằng ripgrep), **CombinedScorer** (gộp nhiều pre-filter). Routing theo kiểu file tự chọn pre-filter — file code dùng `GrepFilter` + FTS5.

![[bronze/attachments/DeepWiki TreeSearch — Overview-2.svg]]

Sơ đồ data flow: đường **indexing** (trái): Files → Parser → Tree → FTS5Index → SQLite; đường **search** (phải): Query → Pre-filter → BM25 ranking → Merge → Results.

## Nguyên tắc thiết kế   ^[deepwiki-treesearch-overview#s11] ^[deepwiki-treesearch-overview#s12] ^[deepwiki-treesearch-overview#s13] ^[deepwiki-treesearch-overview#s14] ^[deepwiki-treesearch-overview#s15]

- **Zero runtime dependency**: `dependencies = []` (pyproject.toml dòng 29) — mọi thứ dựa Python stdlib + SQLite (có sẵn trong Python); dependency tùy chọn (`jieba`, `pageindex`, `python-docx`, `beautifulsoup4`, `tree-sitter-languages`, `pathspec`) nạp lười chỉ khi dùng:

```
dependencies = []  # pyproject.toml line 29
```

- **Async-first**: hàm lõi (`build_index`, `search`) đều async với concurrency cấu hình được; có wrapper đồng bộ cho tiện:

```
# Async (preferred)
docs = await build_index(paths=["src/"])
results = await search(query="auth", documents=docs)
# Sync wrapper
ts = TreeSearch("src/")
results = ts.search("auth")  # internally calls async version
```

- **Structure-aware columns**: khác FTS5 index phẳng — các cột tách lúc parse: **front matter** (YAML/TOML của Markdown), **code blocks** (phần fence), **body text** (nội dung không tính code/metadata), **title/summary** (rút từ cấu trúc) — cho phép query nhắm đúng vùng tài liệu, ví dụ `title:authentication AND body:config`.
- **Incremental indexing**: bảng `index_meta` theo dõi hash file (mtime + size) bỏ qua file không đổi; chỉ file sửa lại được re-parse ở lần `build_index()` sau.

## Hiệu năng   ^[deepwiki-treesearch-overview#s16]

Nguồn tốc độ: FTS5 inverted index tra **O(log N)** thay vì quét vector O(N); **ripgrep** tăng tốc khớp dòng (10–100x nhanh hơn regex Python); async concurrency xử lý song song; in-memory mode tránh disk I/O. Số điển hình trên máy thường: **index 5.000 tài liệu trong < 10 giây**, **query < 10 ms trên 5.000 tài liệu**, **~50–100 MB bộ nhớ** cho 1.000 tài liệu in-memory.

## So với vector embedding RAG   ^[deepwiki-treesearch-overview#s17]

| Aspect | Vector Embedding RAG | TreeSearch FTS5 |
| --- | --- | --- |
| Indexing speed | 22.8s (QASPER) | 0.1s (228x nhanh hơn) |
| Query latency | 199.7ms (QASPER) | 0.9ms (217x) |
| MRR (documents) | 0,4235 | 0,3863 (−9%) |
| Recall@5 (documents) | 0,4259 | **0,5514 (+29%)** |
| MRR (code) | 0,8483 | 0,8433 (−0,6%) |
| Precision@1 (code) | 0,7800 | **0,8000 (+2,6%)** |
| Dependencies | Embedding model + vector DB | Chỉ SQLite |
| API costs | Tính theo embedding | 0 |

Key insight: trên code search (trùng từ vựng cao) TreeSearch ngang ngửa hoặc hơn embedding với query nhanh 100–200x; trên tài liệu ngôn ngữ tự nhiên, embedding nhỉnh hơn về precision còn TreeSearch thắng recall nhờ giữ cấu trúc. (Chi tiết benchmark: [[treesearch-fts5-vs-embeddings]].)

## Định dạng hỗ trợ   ^[deepwiki-treesearch-overview#s18]

40+ định dạng qua parser registry, tất cả xuất cùng schema cây:

| Category | Formats | Parser |
| --- | --- | --- |
| Markdown | `.md`, `.markdown` | `MarkdownParser` |
| Plain Text | `.txt` | `TextParser` (multi-pattern: ALL CAPS, số, số La Mã, chương tiếng Trung) |
| Python | `.py` | `PythonParser` (AST + regex fallback) |
| Code (Tree-sitter) | `.java`, `.go`, `.js`, `.ts`, `.cpp`, `.c`, `.php`, `.rb`, `.rs`… | `TreeSitterParser` (40+ ngôn ngữ) |
| Data | `.json`, `.csv`, `.xml` | `JSONParser`, `CSVParser`, `XMLParser` |
| Web | `.html` | `HTMLParser` (BeautifulSoup4) |
| Documents | `.pdf`, `.docx` | `PDFParser` (pageindex), `DOCXParser` (python-docx) |

## Use cases   ^[deepwiki-treesearch-overview#s19]

Ba kịch bản tối ưu: **Technical Documentation QA** (API docs, design docs, RFC — cần nguyên section kèm ngữ cảnh heading, không mảnh vụn); **Codebase Search** (tìm class/function với kết quả có cấu trúc, không chỉ dòng grep); **Long Document QA** (bài nghiên cứu, sách — vị trí chương/mục quan trọng).

## Hệ thống cấu hình   ^[deepwiki-treesearch-overview#s20]

Config singleton toàn cục, truy cập qua `get_config()` và sửa qua `set_config()`; thứ tự ưu tiên: **programmatic overrides** (`set_config()`) > **biến môi trường** (prefix `TREESEARCH_*`) > **built-in defaults** (định nghĩa trong `TreeSearchConfig`). Tham số chính: `max_nodes_per_doc` (mặc định 5), `top_k_docs` (3), `max_concurrency` (5), `cjk_tokenizer` (`"auto"` — thử jieba → bigram → char), và trọng số cột FTS5.

## Liên kết

- [[#Bài toán: RAG chunk truyền thống làm mất ngữ cảnh]] **DETAILS** → [[#Cách tiếp cận: cây + FTS5]] — bảng vấn đề chunking dẫn tới hai nguyên tắc của TreeSearch
- [[#Kiến trúc hệ thống]] **DETAILS** → [[#Các thành phần chính]] — ba subsystem được hiện thực bởi TreeSearch class, FTS5Index, ParserRegistry, PreFilter
- [[#Nguyên tắc thiết kế]] **USES** → [[#Cách tiếp cận: cây + FTS5]] — zero dependency/async/incremental phục vụ việc dựng cây và tra FTS5
- [[#Hiệu năng]] **VERIFIES** → [[#So với vector embedding RAG]] — nguồn tốc độ giải thích con số 0.9ms vs 199.7ms
- [[#Định dạng hỗ trợ]] **DETAILS** → [[#Các thành phần chính]] — bảng parser là chi tiết của ParserRegistry
- [[#Use cases]] **APPLIES_RULE** → [[#Định dạng hỗ trợ]] — ba kịch bản ứng với nhóm định dạng mà các parser phủ
- [[#Hệ thống cấu hình]] **DETAILS** → [[#Hiệu năng]] — max_concurrency/cjk_tokenizer là các tham số đằng sau hiệu năng
- [[#So với vector embedding RAG]] **EXPLAINS** → [[#Bài toán: RAG chunk truyền thống làm mất ngữ cảnh]] — các con số benchmark chốt trade-off precision/recall đã nêu ở bài toán chunking
- [[#Các thành phần chính]] **USES** → [[#Cách tiếp cận: cây + FTS5]] — FTS5Index/ParserRegistry/PreFilter là hiện thực của hai nguyên tắc cây + FTS5

## Key Takeaways

- TreeSearch = tài liệu thành **cây phân cấp** + truy xuất **SQLite FTS5 (BM25)**: giữ cấu trúc nơi RAG chunk phá nó.
- Zero dependency (`dependencies = []`), async-first, incremental indexing theo hash file.
- Parser registry 40+ định dạng, mọi parser ra cùng schema cây (title/level/text/line/parent).
- Hiệu năng: index 5.000 docs < 10 s, query < 10 ms; Recall@5 tài liệu +29% so embedding, code search ngang ngửa, nhanh 217x.

## Liên quan

- [[treesearch-fts5-vs-embeddings]] — trang benchmark chi tiết QASPER/CodeSearchNet và bảng chọn FTS5 vs embedding của cùng wiki
- [[graphrag-retrievers]] — các retriever mẫu trong GraphRAG (nhánh embedding/khác); TreeSearch là hướng thuần từ khoá không cần embedding
- [[advanced-retriever-techniques]] — các kỹ thuật retriever không graph (naive, parent document, self query) để đối chiếu

## Nguồn

- [[deepwiki-treesearch-overview]] (silver) — https://deepwiki.com/shibing624/TreeSearch/1-overview
