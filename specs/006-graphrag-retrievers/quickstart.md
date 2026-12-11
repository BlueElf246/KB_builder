# Quickstart: kiểm chứng kblib theo khung GraphRAG retrievers

Kịch bản chạy được để chứng minh US1–US3. Chi tiết hàm ở [contracts/kblib-api.md](contracts/kblib-api.md),
thực thể ở [data-model.md](data-model.md).

## Điều kiện

- Python 3.11 trên máy; `fastembed` và model MiniLM đã tải (giống spec 002).
- Đã dựng graph: `python -I tools/kb_graph.py build --apply` (schema v3).
- Chạy mọi lệnh từ gốc vault, `python -I` (nếu console lỗi mã hoá, thêm `-X utf8`).

## 0. Baseline trước khi đổi (ghi lại để so)

```powershell
python -I -X utf8 tools/kb_graph.py eval --strategy global --limit 50 --json | Out-File reports/baseline-006-before.json -Encoding utf8
```

Ghi nhận: recall bài tune/holdout (kỳ vọng 82,5/89,7) và recall TB (55,8%).

## 1. US1 — query processor

```powershell
python -I -X utf8 -m unittest tools.test.test_query
python -I -X utf8 tools/kb_graph.py query "logic bảng level" --limit 15
python -I -X utf8 tools/kb_graph.py query "toàn bộ kiến trúc data platform" --limit 15
```

Kỳ vọng:
- Dòng `QueryPlan` ghi `scope`/`strategy`/`kind` và nguồn (`auto` hoặc `caller`).
- Câu rộng → `global`; câu cụ thể → `default`.
- `--no-auto` cho kết quả như trước (thêm `--no-auto` vào lệnh trên để so).

## 2. US2 — tóm tắt topic cho `global`

```powershell
python -I -X utf8 -m unittest tools.test.test_summaries
python -I -X utf8 tools/kb_graph.py eval --strategy global --limit 50 --json | Out-File reports/baseline-006-after.json -Encoding utf8
```

Kỳ vọng: recall bài tune/holdout **không dưới** baseline bước 0.

## 3. US3 — organizer

```powershell
python -I -X utf8 -m unittest tools.test.test_organizer
python -I -X utf8 tools/kb_graph.py query "Auto Loader schema evolution" --organize --limit 25
python -I -X utf8 tools/kb_graph.py query "Auto Loader schema evolution" --limit 25
```

Kỳ vọng: có `--organize` thì hit trùng được gộp (ghi trong `merged`), đa dạng theo bài; không `--organize`
thì **y hệt** lệnh cũ.

## 4. Cổng chất lượng (tầng 3)

```powershell
python -I -X utf8 -m unittest discover -s tools/test
python -I -X utf8 tools/kb_audit.py --baseline tools/kb_baseline.json
python -I -X utf8 tools/kb_graph.py eval --set all --strategy global --limit 50 --json | Out-File reports/final-006.json -Encoding utf8
python -I -X utf8 tools/kb_graph.py check-serving serving/graphrag-retrievers-khi-nao-dung.md
```

Kỳ vọng:
- Toàn suite pass (trừ lỗi môi trường có sẵn `test_embed`).
- `kb_audit`: 0 vi phạm mới.
- recall bài không giảm so baseline bước 0.
- `check-serving` các trang serving giữ số vi phạm không tăng (C19).

## 5. Ghi bằng chứng

Tạo `checks/us1-query.md`, `checks/us2-summaries.md`, `checks/us3-organizer.md`, `checks/final.md` theo
khuôn spec 002/005: bảng trước/sau, lệnh chạy, số đo, kết luận trung thực (kể cả "đạt nhưng chưa thực sự
được kiểm" khi thiếu dữ liệu).

## Lỗi thường gặp

- Thiếu `fastembed`/model: `kb_retrieve` trả lỗi nêu lệnh `kb_graph.py model --download`.
- Graph cũ: `Result.stale` khác rỗng → chạy lại `build --apply`.
- Console lỗi `charmap`: thêm `-X utf8`.
