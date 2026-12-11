# Implementation Plan: kblib theo khung GraphRAG retrievers

**Branch**: `006-graphrag-retrievers` | **Date**: 2026-12-11 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/006-graphrag-retrievers/spec.md`

## Summary

Kblib hiện là retriever thuần (graph-enhanced vector search). Plan này hoá thêm hai tầng còn thiếu theo
khung GraphRAG — **query processor** (US1) và **organizer** (US3) — và mở rộng **tầng tóm tắt** cho
`global` (US2). Cả ba đều tất định, offline, không gọi LLM, không ghi vào `bronze/silver/gold/serving`,
không đổi schema SQLite.

- **US1**: module `tools/kblib/query.py` phân loại câu hỏi (cụ thể ↔ rộng) và chọn `strategy`/`kind`;
  `retrieve.retrieve` nhận `auto`, người gọi ghi đè được; `Result` ghi `QueryPlan`.
- **US2**: module `tools/kblib/summaries.py` dựng tóm tắt mức **topic** (từ `gold/<topic>/_index.md`)
  bên cạnh tóm tắt bài; `global` dùng cả hai, gate theo recall bài.
- **US3**: module `tools/kblib/organizer.py` đóng gói kết quả (gộp trùng, đa dạng, cha/con), mặc định
  **tắt** để không đổi kết quả hiện có; bật phải không làm giảm recall bài.

## Technical Context

**Language/Version**: Python 3.11 (đã có trên máy), chỉ stdlib ở tầng 1–2; `fastembed` (ONNX) cho
embedding; `numpy` tuỳ chọn (nạp lười).

**Primary Dependencies**: `sqlite3` (stdlib), `fastembed` ghim trong `tools/requirements-kbgraph.txt`.
Không thêm dependency mới.

**Storage**: file Markdown trong vault + một file `tools/_cache/kbgraph/kbgraph.db` (graph, FTS5,
vector). US1–US3 là tầng runtime, **không đổi schema**.

**Testing**: `unittest` stdlib, chạy `python -I -m unittest discover -s tools/test`; fixture mỗi hành vi.

**Target Platform**: Windows 11, Git Bash / PowerShell; task `kb-nightly-compile` và server MCP `kb-tools`.

**Project Type**: thư viện (`tools/kblib/`) + CLI (`tools/kb_graph.py`) + tool MCP (`tools/kb_mcp.py`).

**Performance Goals**: truy vấn giữ < 2 s; query processor và organizer tốn không đáng kể; tóm tắt topic
thêm ~30 chuỗi nhỏ, cache trong tiến trình như tóm tắt bài.

**Constraints**: offline ở tầng 1–2; không gọi LLM; tất định (cùng đầu vào → cùng đầu ra); mặc định dry-run
không đổi (không ghi file nguồn); không ghi `bronze/`, `silver/`, `gold/`, `serving/`, `raw/`, `*_bk/`.

**Scale/Scope**: 270 bài, 3.355 section, 1.637 cạnh section, 992 cạnh bài ↔ bài; eval 34 trang.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Luật | Thiết kế đáp ứng thế nào | Đạt |
| --- | --- | --- |
| C1 Bronze bất biến | US1–US3 chỉ đọc; không ghi `bronze/` | ✅ |
| C2 Hash bỏ CR | không đổi `kblib.ids.sha12` | ✅ |
| C3 Phiên bản mới nhất | không đụng | ✅ |
| C4 Bronze rỗng | không đụng | ✅ |
| C5 Một cách chia section | query processor dùng lại `kblib.textindex`, không tự tách heading | ✅ |
| C6 Khoảng dòng phủ kín | không đụng | ✅ |
| C7 Giá trị trong danh sách | `kind`/`strategy` vẫn nằm trong danh sách hiện có | ✅ |
| C8 Mô tả bám section | không đụng (tóm tắt topic chỉ để chọn bài, không dùng làm nội dung trả về) | ✅ |
| C9 Danh sách bản cũ gọn | không đụng | ✅ |
| C10 Phủ đủ | nội dung trả về vẫn đọc nguyên văn từ gold | ✅ |
| C11 Một nhà | không đụng | ✅ |
| C12 Không bịa | organizer không thêm nội dung, chỉ gộp/đóng gói hit sẵn có | ✅ |
| C13 Không trùng | organizer gộp hit trùng nội dung, không tạo nội dung mới | ✅ |
| C14 Cột gold, index | không đụng | ✅ |
| C15 Link đúng cấp | không sửa gold; đường đi giữ nguyên | ✅ |
| C16 Section đổi thì sửa bài nhà | không đụng | ✅ |
| C17 Nightly chỉ sửa an toàn | không ghi file nguồn; mọi thay đổi là runtime | ✅ |
| C18 Bài gold có liên kết | không đụng | ✅ |
| C19 Trang serving phải lấy được | cải thiện truy xuất, giữ `check-serving`; mọi thay đổi phải giữ ngưỡng recall bài | ✅ |
| Quy trình | spec → plan → tasks → implement theo tầng, người duyệt ở ranh giới pha | ✅ |

Không có vi phạm, nên bỏ trống Complexity Tracking.

**Re-check sau Phase 1**: data-model và contracts không đưa phụ thuộc ngoài, không ghi file nguồn, không
đổi schema DB, không đổi nghĩa `kind`/`strategy` hiện có. Vẫn đạt.

## Project Structure

### Documentation (this feature)

```text
specs/006-graphrag-retrievers/
├── spec.md
├── plan.md              # file này
├── research.md          # R1–R8 (quyết định + lý do + phương án bỏ)
├── data-model.md        # QueryPlan, SummaryLayer, OrganizerOutput
├── quickstart.md        # kịch bản kiểm chứng
├── contracts/
│   ├── kblib-api.md     # hàm công khai query / summaries / organizer
│   └── cli.md           # CLI + MCP: auto, organize, eval
└── checklists/
    └── requirements.md
```

### Source Code (vault root)

```text
tools/
├── kblib/
│   ├── query.py          # US1: classify(question) -> QueryPlan (thuần, không I/O)
│   ├── summaries.py      # US2: tóm tắt topic + bài (LevelSummary)
│   ├── organizer.py      # US3: organize(result, graph, ...) -> OrganizerOutput (thuần)
│   ├── retrieve.py       # tích hợp auto plan, tóm tắt topic, organizer
│   ├── graph.py          # không đổi (chỉ đọc)
│   └── store.py          # không đổi schema
├── kb_graph.py           # CLI: --no-auto, --organize, --eval-set; in QueryPlan
├── kb_mcp.py             # MCP: kb_retrieve(auto, organize), kb_graph_eval
└── test/
    ├── test_query.py
    ├── test_summaries.py
    ├── test_organizer.py
    ├── fixtures/eval_query/   # FR-013: câu hỏi cô lập query processor
    └── test_retrieve.py       # mở rộng: auto/topic/organizer
```

**Structure Decision**: giữ mọi thứ trong `tools/`; ba module mới nằm trong `kblib/` (tầng 1), CLI/MCP
là tầng gọi. Không thêm package, không thêm schema.

## Thứ tự dựng (theo blueprint)

1. **US1 — query processor** (tầng 1): `kblib.query.classify` + unit test; tích hợp `retrieve` (cờ
   `auto`), CLI/MCP; thêm fixture eval_query; đo recall bài. Xong khi: phân loại tất định, đường đi cũ
   không đổi, recall bài không giảm.
2. **US2 — tóm tắt topic** (tầng 1): `kblib.summaries` + unit test; tích hợp `global`; đo recall bài.
   Xong khi: `global` giữ ≥ 82,5/89,7.
3. **US3 — organizer** (tầng 1): `kblib.organizer` + unit test; cờ `--organize`; đo bật/tắt. Xong khi:
   tắt = y hệt hiện tại; bật không giảm recall bài.
4. **Tầng 2**: lint/check cho tham số mới (nếu cần), cập nhật docstring MCP/CLI, `checklist`.
5. **Tầng 3**: chạy eval trước/sau trên 34 trang + fixture mới; ghi `checks/*.md`; đo `check-serving`.
6. **Tài liệu**: cập nhật `CLAUDE.md`, `AGENTS.md` và skill `answering-from-gold` nếu hành vi mặc định đổi (chỉ khi cần).

## Complexity Tracking

Không có vi phạm constitution cần biện minh.
