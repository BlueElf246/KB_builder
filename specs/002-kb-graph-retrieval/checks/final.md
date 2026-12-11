# `checks/final.md` — tổng kết kb-graph-retrieval (T049)

Chạy ngày 2026-12-10, Windows + `uv` + fastembed 0.9.1, model MiniLM + thân bài 500 ký tự (T034),
`limit` mặc định 25, `strategy` hiện có: `default` | `traverse` | `rerank` | `global`.

## Tổng kết theo tiêu chí

| SC | Trạng thái | Số / lý do |
| --- | --- | --- |
| SC-001 | **CHƯA ĐẠT** (chọn phương án 3: ghi nhận, không nới điều kiện) | SC-001 mới (đo **mức bài**, người dùng đổi 2026-12-09): trung bình recall bài **83,6% (tune) / 89,1% (holdout)** với `strategy="global"`, `limit=50` — vượt ngưỡng 60%; nhưng **3 trang < 30%**: `on-tap-module-2-lakeflow-jobs` 28,6% (cần 14 bài), `on-tap-module-3-spark-declarative-pipelines` 16,7% (cần 12), `use-case-lakeflow-connect-postgresql-free-edition` 25,0% (cần 12). Các bài cần **không nối được** từ điểm vào (BFS ≤ 3 bước giữa các bài) — giới hạn kết nối của `## Liên quan` trong gold (spec để out of scope: không sửa link gold). Recall mức heading: 49,4% / 59,4% (báo cáo `reports/kbgraph-eval-2026-12-10.md`). |
| SC-002 | **ĐẠT** (môi trường chạy thật) | mỗi truy vấn **0,23–0,28 s** < 2 s; nạp model 2,58 s và nạp graph+vector 0,19 s (1 lần/tiến trình). Số 2,2–3,3 s trong `checks/us2-query.md` là đo trong WSL qua `/mnt/c` (2026-12-08). |
| SC-003 | **ĐẠT** | build `--apply` hai lần liên tiếp ngày 2026-12-10: cùng `structure_hash` `7e402549722e…`, **0** vector tính lại (3.316 dùng lại). |
| SC-004 | **ĐẠT** | test T019 kiểm nội dung nguyên văn + `^[doc_id#sN]`; `verify_gold` **pass** cho 6 bài gold mới (2026-12-09). |
| SC-005 | **ĐẠT** | 0 cạnh bị bỏ âm thầm — báo cáo dựng nêu đủ (2026-12-10: 0 cạnh bị bỏ). |
| SC-006 | **ĐẠT** | `checks/us2-build.md` ghi sha1 `bronze/ silver/ gold/ serving/` không đổi; các lần chạy 2026-12-09/10 không sửa nguồn. |

## Test và audit (T049)

- `python -X utf8 -I -m unittest discover -s tools/test`: **275 test, 1 lỗi môi trường có sẵn** (một dòng trước thay đổi của spec này; `test_embed.TestGetEmbedder.test_cache_dir_env_override_and_default` — `mock` xoá `HOME` khiến `Path.home()` ném lỗi trên Python 3.14), 6 bỏ qua.
- `kb_audit --baseline tools/kb_baseline.json`: **0 vi phạm mới** (1 vi phạm nằm trong baseline từ trước).
- Báo cáo eval cuối: `reports/kbgraph-eval-2026-12-10.md` (`strategy="global"`, `limit=50`, cả hai nửa).
- Báo cáo tuning: `reports/kbgraph-tuning-2026-12-09.md` (T034 thân bài 500, T035 model, T052 `traverse`, T053 `rerank`, T055 `global`).

## Việc còn mở

- ~~T042 (US3): test MCP end-to-end~~ — **xong** 2026-12-10 (`checks/us3-mcp.md`); T041 (người dùng thêm
  `--with fastembed` cho môi trường chưa có fastembed) **còn lại**.
- ~~T046 (US4): walkthrough~~ — **xong** 2026-12-10 (`checks/us4-walkthrough.md`; trang
  `serving/graphrag-retrievers-khi-nao-dung.md` đã lưu, check-serving 10/10 ref).
- ~~T047 (US4): constitution 1.3.0 (C19)~~ — **xong** 2026-12-10 (`.specify/memory/constitution.md`).
- ~~T048 (Polish): test-verification 7 hành vi~~ — **xong** 2026-12-10 (7/7 PASS, `checks/test-verification.md`).
- ~~T050 (Polish): đối chiếu tài liệu + `Status` spec → "Implemented"~~ — **xong** 2026-12-10.
- **T051 (DỪNG)**: người dùng nghiệm thu — **còn lại**.
- SC-001 còn **3 trang < 30%** (xem bảng trên) — người dùng đã chọn **ghi nhận** thay vì nới điều kiện
  (2026-12-10); không phải việc cần làm, chỉ mở khi sau này muốn đạt đủ (thêm cạnh giữa các bài trong gold,
  cần đổi spec + duyệt).

