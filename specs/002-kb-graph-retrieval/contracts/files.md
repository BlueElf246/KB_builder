# Contract: file dẫn xuất

## `tools/_cache/kbgraph/kbgraph.db`

Một file SQLite, schema ở `data-model.md`. Xoá được; dựng lại bằng `kb_graph.py build --apply`. Mở bằng `sqlite3`
của stdlib; cần FTS5 (kiểm khi mở). Không có file `-wal` hay `-shm` được giữ lại sau khi đóng (dùng
`journal_mode = DELETE`), để chỉ có một file duy nhất.

Ghi trong **một giao dịch**: nếu `build` bị ngắt giữa chừng thì file cũ vẫn dùng được.

## Model embedding

Nằm trong thư mục cache của `fastembed` (ngoài vault), do `kb_graph.py model --download` tạo. Vault không chứa model.
`kb_graph.py model --status` in tên model, nơi lưu, và đã tải hay chưa.

## `reports/kbgraph-eval-<YYYY-MM-DD>.md`

Một bảng theo trang: `page | recall | gold_set | missing (kèm cause) | invalid_refs | split`; rồi trung bình `tune` và
`holdout`; rồi tham số đã dùng, `retrieval_mode`, model. Chạy lần hai trong ngày ghi đè báo cáo của ngày đó; không
đụng báo cáo ngày trước.

## `reports/kbgraph-tuning-<YYYY-MM-DD>.md`

Một dòng cho mỗi lần thử trong vòng tuning (R7): số thứ tự, nấc, tham số cũ → mới, recall `tune` trước và sau,
số bỏ sót theo nguyên nhân trước và sau, giữ hay hoàn lại. Cuối báo cáo có số `holdout` mỗi lần đo.

## `tools/requirements-kbgraph.txt`

Một dòng `fastembed==<phiên bản>`; phiên bản ghim ở bước 1 của tasks sau khi chạy thử.

## Không có file nào khác

Công cụ không tạo, sửa hay xoá file trong `bronze/`, `silver/`, `gold/`, `serving/`, `raw/`, `*_bk/`.
