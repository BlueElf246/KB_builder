# Quickstart: kiểm chứng kb-graph-retrieval

Chạy từ gốc vault. Các lệnh dưới đây chỉ đúng sau khi tasks tương ứng xong.

## 1. Dựng graph (US1)

Mọi lệnh `kb_graph.py` chạy qua uv để có `fastembed` đã ghim (Python hệ thống bị khoá theo PEP 668). Đặt tạm:

```
KBG="uv run --no-project --with-requirements tools/requirements-kbgraph.txt python3 -I tools/kb_graph.py"
$KBG model --download      # một lần, cần mạng, tải model embedding
$KBG build                 # in kế hoạch, không ghi
$KBG build --apply         # ghi tools/_cache/kbgraph/kbgraph.db
$KBG stats --hash
```

Các lệnh `python -I tools/kb_graph.py …` ở dưới hiểu là `$KBG …`.

Kỳ vọng: 266 bài, 3.316 section, 1.604 cạnh section, 981 cạnh bài ↔ bài, hub
`de-learning-resources/databricks-de-associate-doc-links`, 0 cạnh bị bỏ âm thầm (mọi cạnh bỏ đều có lý do).
Chạy `build --apply` lần hai: cùng mã băm cấu trúc, không tính lại vector nào. So sha1 của `bronze/ silver/ gold/
serving/` trước và sau: không đổi. Chưa cài `fastembed` hoặc chưa tải model thì `build` dừng ngay, mã thoát 3, và nêu
lệnh cần chạy.

## 2. Truy xuất (US2)

```
python -I tools/kb_graph.py query "Mỗi khi dev tính năng mới thì làm theo kế hoạch nào"
python -I tools/kb_graph.py query "SDD khac thap niem tin the nao" --kind comparison
python -I tools/kb_graph.py query "zzzz khong co trong vault"
```

Tuỳ chọn — app thử US2 trên trình duyệt (giao diện, so sánh `default` vs `global`, xem nội dung nguyên văn):

```
uv run --no-project --with-requirements tools/requirements-kbgraph.txt python -X utf8 -I tools/kbgraph_test_app.py
```

Kỳ vọng: câu 1 trả các heading của `spec-driven-development`, `vaccine-tang-*`, `case-study-kb-clipper-vong-lap`; mỗi
heading có đường đi và văn bản nguyên văn; câu 2 (không dấu) vẫn tìm được heading có dấu; câu 3 trả
`status: no_entry_point`, mã thoát 0. Chạy câu 1 hai lần: kết quả giống hệt.

## 3. Đo chất lượng (tầng 3)

```
python -I tools/kb_graph.py eval
python -I tools/kb_graph.py check-serving serving/blueprint-dev-tinh-nang-moi.md
```

Kỳ vọng: báo cáo `reports/kbgraph-eval-<ngày>.md` có recall từng trang, nguyên nhân bỏ sót, và trung bình `tune` /
`holdout`. Đối chiếu với SC-001. `check-serving` liệt kê heading trong `## Dựa trên` không có trong kết quả (nếu có).
Nếu `tune` chưa đạt ngưỡng: chạy vòng tuning theo `research.md` R7, mỗi lần một nấc, ghi `reports/kbgraph-tuning-<ngày>.md`.

## 4. Tầng 2 và test

```
python -I -m unittest discover -s tools/test
python -I tools/kb_audit.py --baseline tools/kb_baseline.json
```

Kỳ vọng: mọi test qua, kể cả `test_kbgraph_static.py`; `kb_audit` 0 vi phạm mới.

## 5. Qua MCP (US3)

Gọi `kb_graph_build`, `kb_retrieve` với câu hỏi ở bước 2, `kb_graph_eval`. Kết quả giống lệnh CLI tương ứng.
