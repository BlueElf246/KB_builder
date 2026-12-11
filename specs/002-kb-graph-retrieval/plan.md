# Implementation Plan: kb-graph-retrieval — truy xuất gold bằng graph dựng từ mục liên kết

**Branch**: `002-kb-graph-retrieval` | **Date**: 2026-12-07 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/002-kb-graph-retrieval/spec.md`

## Summary

Thêm một lớp truy xuất chỉ đọc lên gold, theo ba tầng của constitution 1.2.0:

- **Tầng 1 (`tools/kblib/`):** bốn mô-đun mới. `textindex` chuẩn hoá chữ không dấu. `embed` bọc model embedding cục bộ
  (bắt buộc). `store` đọc/ghi một file SQLite chứa graph, chỉ mục chữ FTS5 và vector. `graph` dựng graph từ gold bằng
  `kblib.gold` và đọc silver cho mô tả section. `retrieve` chọn điểm vào (từ khoá + vector, gộp bằng RRF), mở rộng
  trong giới hạn độ sâu, xếp hạng bằng Personalized PageRank và đọc nội dung nguyên văn. CLI `tools/kb_graph.py` có
  `model | build | query | stats | eval | check-serving`; `build` mặc định chạy thử.
- **Tầng 2:** không thêm luật vào `kb_audit` (link hỏng, link sai cấp, tên quan hệ đã có luật). Thêm một test tĩnh kiểm
  mô-đun mới chỉ import stdlib, `kblib`, và `fastembed` (nạp lười), và chỉ ghi vào thư mục cache.
- **Tầng 3 (`kb_graph.py eval`):** chạy truy xuất thật trên các trang `serving/` đã lưu, lấy `based_on` làm đáp án
  chuẩn, đo tỉ lệ có mặt trong kết quả và nguyên nhân bỏ sót. `check-serving` kiểm `## Dựa trên` ⊆ kết quả truy xuất.
  Chỉ đọc. Khi chưa đạt ngưỡng, chạy vòng tuning (R7 trong [research.md](research.md)).

Phần phán đoán (phân loại dạng câu hỏi, viết câu trả lời) vẫn do phiên Claude làm; công cụ nhận `kind` do Claude
truyền vào và không tự đoán. Lưu trữ theo yêu cầu của bạn: một file SQLite, không Docker, không dịch vụ (R2). Điểm vào
kết hợp từ khoá và embedding cục bộ; embedding là bắt buộc, không có phương án lùi (R3).

## Technical Context

**Language/Version**: Python 3.11; lõi chỉ stdlib (`sqlite3`, `array`, `unicodedata`), chạy `python -I`

**Primary Dependencies**: `fastembed` (ONNX Runtime, không PyTorch), bắt buộc cho `build`/`query`/`eval`, ghim trong
`tools/requirements-kbgraph.txt`. MCP wrapper dùng `mcp~=1.0` như `kb_mcp.py` hiện tại

**Storage**: một file `tools/_cache/kbgraph/kbgraph.db` (SQLite: bảng graph, FTS5, vector); xoá được, dựng lại được.
Model embedding nằm trong thư mục cache của model do `fastembed` quản lý, ngoài vault

**Testing**: `unittest` stdlib, fixture trong `tools/test/fixtures/kbgraph/`, embedder giả (xác định, không cần model)
cho test tầng 1; tầng 3 là `kb_graph.py eval` với model thật

**Target Platform**: Windows 11 + WSL; MCP server `kb-tools` chạy qua WSL

**Project Type**: thư viện + CLI + tool MCP cho một vault Markdown

**Performance Goals**: theo SC-002 đã sửa; chưa có số đo nền cho tải model, tính 3.208 vector, so cosine

**Constraints**: offline sau lần tải model (FR-007); không ghi vào `bronze/ silver/ gold/ serving/ raw/ *_bk/`
(FR-006); không gọi LLM; một bộ đọc gold duy nhất là `kblib.gold` (FR-002, C5); văn bản gold không lưu trong file SQLite

**Scale/Scope**: 251 bài gold, 3.208 section, 1.523 cạnh section, 950 cạnh bài ↔ bài, 28 trang serving làm đáp án chuẩn

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Luật | Thiết kế đáp ứng thế nào | Đạt |
| --- | --- | --- |
| C1 Bronze bất biến | Công cụ không có đường ghi vào `bronze/`; test so sha1 toàn vault trước/sau (SC-006) | ✅ |
| C5 Một cách chia section | Đọc gold qua `kblib.gold.read`; đọc silver qua `kblib.silver.read`; không viết bộ tách mới | ✅ |
| C11 Một nhà | Mỗi section gold là một node, nhận từ `sources`/`^[...]` của đúng bài nhà; không đổi | ✅ |
| C13 Không trùng | Công cụ không sao chép văn bản gold vào file nào; file SQLite chỉ giữ cấu trúc, mô tả silver và vector; văn bản đọc lại từ gold lúc truy vấn | ✅ |
| C15 Link đúng cấp | Không đổi luật; cạnh section chỉ trong một bài như hiện tại; link hỏng bị bỏ và báo cáo (FR-015) | ✅ |
| C12 Không bịa | Không tạo cạnh nào gold không ghi (FR-001); không suy kiểu cạnh bài ↔ bài (Assumptions) | ✅ |
| C17 Nightly chỉ sửa an toàn | `build` mặc định dry-run; chỉ ghi cache | ✅ |
| Quy trình | `python -I`; mạng chỉ ở lệnh `model --download` (không thuộc tầng 1–2 chạy bình thường); spec → plan → tasks → implement theo tầng, người duyệt mỗi pha | ✅ |
| Không xoá gold/serving, không ghi `raw`/`*_bk` | Không có đường ghi; test tĩnh kiểm | ✅ |

C2, C3, C4, C6–C10, C14, C16, C18 không bị tính năng này chạm tới.

**Sửa constitution đã được người dùng đồng ý (2026-12-07), áp ở bước cuối:** thêm **C19 [MỤC TIÊU]** — "When a serving
page is written from retrieval, every heading in its `## Dựa trên` shall appear in the retrieval result for its
question." Kiểm bởi: tầng 3 `kb_graph.py check-serving`. Dẫn chứng: lấy từ lần chạy `eval` đầu tiên và số vi phạm
`check-serving` trên 28 trang hiện có (chưa có số). Thay đổi MINOR (1.3.0). Lý do để cuối: Governance yêu cầu dẫn
chứng, chưa có cho tới khi công cụ chạy.

**Re-check sau Phase 1**: data-model và contracts không ghi ra ngoài `tools/_cache/` và
`reports/kbgraph-{eval,tuning}-<date>.md`. Vẫn đạt.

## Project Structure

### Documentation (this feature)

```text
specs/002-kb-graph-retrieval/
├── spec.md
├── plan.md              # file này
├── research.md          # R1–R7
├── data-model.md        # Node, Edge, bảng SQLite, Query, Hit, Result, EvalRow
├── quickstart.md        # kịch bản kiểm chứng
├── contracts/
│   ├── kblib-api.md     # hàm công khai của textindex, embed, store, graph, retrieve
│   ├── cli.md           # kb_graph.py model | build | query | stats | eval | check-serving
│   ├── mcp.md           # kb_graph_build, kb_retrieve, kb_graph_eval
│   └── files.md         # kbgraph.db, báo cáo eval và tuning
└── tasks.md             # /speckit-tasks
```

### Source Code (vault root)

```text
tools/
├── kblib/
│   ├── textindex.py      # TẦNG 1 — normalize, tokens, fts_query
│   ├── embed.py          # TẦNG 1 — Embedder, FastEmbedEmbedder (nạp lười), pack/unpack vector, cosine
│   ├── store.py          # TẦNG 1 — mở/tạo kbgraph.db, ghi/đọc graph, FTS5, vector
│   ├── graph.py          # TẦNG 1 — Graph, build(), stale()
│   └── retrieve.py       # TẦNG 1 — retrieve(), seeds_rrf(), ppr(), section_text()
├── kb_graph.py           # CLI (eval, check-serving là TẦNG 3)
├── kb_mcp.py             # thêm 3 tool: kb_graph_build, kb_retrieve, kb_graph_eval
├── requirements-kbgraph.txt   # fastembed==<phiên bản ghim ở bước 1>
├── _cache/
│   └── kbgraph/kbgraph.db     # dẫn xuất, xoá được
└── test/
    ├── fixtures/kbgraph/      # gold + silver + serving mẫu rất nhỏ
    ├── test_textindex.py
    ├── test_store.py
    ├── test_graph.py
    ├── test_retrieve.py       # dùng embedder giả
    ├── test_kb_graph_cli.py
    └── test_kbgraph_static.py # TẦNG 2: import cho phép, chỉ ghi vào _cache và reports
```

**Structure Decision**: giữ mọi tool trong `tools/`, thêm các mô-đun vào gói `kblib/` như spec 001 đã làm. Không đụng
`gold.py`, `silver.py`, `parse.py`. `kb_mcp.py` chỉ thêm tool, không sửa tool cũ.

**Khác biệt có chủ ý với tool cũ:** `kb_retrieve` gọi `kblib.retrieve` **trong chính tiến trình MCP** thay vì chạy
một tiến trình con như các tool khác (`_run`). Lý do: giữ model và kết nối SQLite trong bộ nhớ giữa các lần gọi, để
không phải tải model ở mỗi truy vấn. `kb_graph_build` và `kb_graph_eval` vẫn chạy qua tiến trình con.

## Thứ tự dựng (theo blueprint)

1. **Tầng 1a — nền tảng và đo nền:** kiểm FTS5 có trong Python của WSL; ghim phiên bản `fastembed`; `textindex`, `store`,
   `graph.build`, `kb_graph.py build|stats`. Đo và ghi lại: thời gian dựng cấu trúc, thời gian `gold.read` và
   `silver.read`, phân bố độ dài heading. Xong khi: số node và cạnh khớp bảng "Bối cảnh" của spec (251 / 3.208 / 1.523 /
   950); dựng hai lần cho cùng mã băm cấu trúc (SC-003); sha1 mọi file nguồn không đổi (SC-006).
2. **Tầng 1b — embedding và truy xuất:** `embed` (kèm tải model bằng lệnh tường minh, tính vector tăng dần theo `sha1`),
   `retrieve`, `kb_graph.py query`. Đo: thời gian tải model, thời gian tính 3.208 vector, thời gian so cosine. Xong
   khi: fixture cho đúng heading kỳ vọng với embedder giả; chạy hai lần cho cùng kết quả (FR-009); câu hỏi không khớp
   trả `no_entry_point` (FR-012); không dấu vẫn khớp (FR-011); thiếu model thì dừng với thông báo nêu lệnh sửa (FR-020).
3. **Tầng 2:** `test_kbgraph_static.py`; chạy `kb_audit --baseline` thấy 0 vi phạm mới.
4. **Tầng 3 — đo rồi tuning:** `kb_graph.py eval` với tham số mặc định để có **số đo nền**; người dùng xác nhận ngưỡng
   SC-001 và SC-002. Nếu `tune` chưa đạt: chạy vòng tuning R7 (một nấc mỗi lần, ghi `reports/kbgraph-tuning-<ngày>.md`).
   Báo cáo `holdout` hai lần. Thêm `check-serving`.
5. **MCP (US3):** thêm ba tool vào `kb_mcp.py`; hướng dẫn người dùng thêm `--with fastembed` vào `mcp.json`.
6. **Quy trình trả lời (US4) và constitution:** sửa "Answering questions" trong `CLAUDE.md`; áp C19 vào constitution
   (1.3.0) kèm số đo từ `eval` và `check-serving`.

Người dùng duyệt ở cuối mỗi bước 1, 2, 4 và 6 (các điểm có số đo hoặc đổi luật).

## Complexity Tracking

| Điểm lệch | Vì sao cần | Phương án đơn giản hơn bị bỏ vì |
| --- | --- | --- |
| Thêm phụ thuộc bắt buộc `fastembed` (spec 001 không có phụ thuộc nào) | Người dùng muốn embedding; ONNX không cần PyTorch | Chỉ từ khoá không bắt được câu hỏi dùng từ khác heading. Phụ thuộc chỉ cần ở `build`/`query`/`eval`; unit test và `kb_audit` vẫn chạy chỉ bằng stdlib nhờ embedder giả |
| `kb_retrieve` chạy trong tiến trình MCP, không qua tiến trình con | Giữ model nóng giữa các lần gọi | Tiến trình con mỗi lần phải tải model lại; chưa đo bao lâu, nhưng thêm thời gian vào mỗi truy vấn |
| Một lệnh cần mạng (`model --download`) | Phải tải model một lần | Đóng gói sẵn model vào repo làm vault nặng thêm khoảng 0,22 GB hoặc hơn, và model nằm ngoài tầm kiểm soát phiên bản |
