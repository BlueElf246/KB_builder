# Contract: `tools/kb_graph.py`

Chạy từ gốc vault: `python -I tools/kb_graph.py <lệnh> [tuỳ chọn]`. Mặc định chỉ đọc; chỉ `build --apply` ghi (cache)
và `eval` ghi báo cáo (trừ khi `--json`).

| Lệnh | Việc | Ghi |
| --- | --- | --- |
| `model [--download] [--status] [--model NAME]` | Tải (cần mạng, lệnh duy nhất cần mạng) hoặc xem trạng thái model embedding | thư mục cache của model, ngoài vault |
| `build [--apply] [--hub-degree N] [--hub <topic/slug>]... [--model NAME]` | Dựng graph và chỉ mục chữ; tính vector cho section mới hoặc đổi; in báo cáo dựng | `tools/_cache/kbgraph/kbgraph.db` khi `--apply` |
| `stats [--from-gold] [--hash]` | Số node, cạnh theo kiểu, hub, cạnh bị bỏ kèm lý do, bài không có cạnh, bài đổi từ lần dựng, số section có vector; `--hash` in mã băm cấu trúc. `--from-gold` dựng trong bộ nhớ từ gold, không cần file `.db`, không cần embedding (dùng để kiểm cấu trúc graph độc lập, US1) | không |
| `query "<câu hỏi>" [--kind K] [--seeds N] [--depth N] [--limit N] [--include-hubs] [--strategy S] [--max-chars N] [--json]` | Truy xuất | không |
| `eval [--page serving/x.md] [--limit N] [--strategy S] [--json]` | Đo recall trên trang serving | `reports/kbgraph-eval-<ngày>.md` trừ khi `--json` |
| `check-serving serving/x.md [--limit N] [--strategy S] [--json]` | Kiểm `## Dựa trên` nằm trong kết quả | không |

## Ghi đè tham số và kiểm thử

- `query` và `eval` nhận `--param <tên>=<giá trị>` (lặp được) để ghi đè hằng số xếp hạng mà không sửa code, phục vụ
  vòng tuning (R7). Tên hợp lệ: `fts_w_heading`, `fts_w_desc`, `fts_w_title`, `rrf_k`, `min_cos`, `max_seeds_per_article`,
  `neighbor_sections`, `ppr_restart`, `ppr_iters`, `w_section_edge`, `w_article_edge`, `w_has_section`, `blend_ppr`.
  Tên lạ hoặc giá trị ngoài khoảng: mã thoát 2. Báo cáo `eval` ghi mọi tham số đã ghi đè.
- Hàm vào của CLI là `main(argv: list[str], *, embedder_factory=embed.get_embedder) -> int`, để test tiêm
  `FakeEmbedder` mà không cần model thật. Không có biến môi trường hay cờ nào đổi embedder khi chạy thật.

## Mã thoát

| Mã | Nghĩa |
| --- | --- |
| 0 | thành công (kể cả `status: no_entry_point`) |
| 1 | `check-serving` có heading ngoài kết quả; hoặc `build` có cạnh bị bỏ (báo cáo, không phải lỗi dựng) |
| 2 | tham số sai (ngoài giới hạn, `--kind` lạ, file không có) |
| 3 | thiếu thứ cần có: không có file `.db`, thiếu `fastembed` hoặc model, thiếu vector trong `.db`, hoặc SQLite không có FTS5 |

## `build`

Không có `--apply`: in kế hoạch (số node, cạnh, hub, cạnh bị bỏ kèm lý do, số vector sẽ tính, và "sẽ ghi vào …"), không
ghi và không tính vector. Có `--apply`: ghi `kbgraph.db` trong một giao dịch, tính vector còn thiếu, in lại báo cáo.
Chạy lại khi gold không đổi cho cùng mã băm cấu trúc và không tính lại vector nào. Chưa có `fastembed` hoặc model: dừng
ngay, mã thoát 3, nêu lệnh cài hoặc `model --download`; không dựng nửa chừng.

## `model`

`--status` không cần mạng. `--download` là việc duy nhất của công cụ gọi mạng; in tên model, dung lượng và nơi lưu.
Không có `fastembed`: in lệnh cài và thoát mã 3.

## `query`

- Dùng file `.db`. Vắng file: thoát mã 3 và nêu `build --apply` (không dựng ngầm, vì còn phải tính vector). File cũ hơn
  gold: vẫn truy vấn, `stale` liệt kê bài đổi.
- Thiếu `fastembed`, model hoặc vector: dừng, mã thoát 3, nêu lệnh sửa. Không có kết quả thay thế bằng từ khoá.
- Không `--json`: in bảng `# | điểm | bài#heading | đường đi`, rồi từng đoạn nội dung.
- `--json`: in `Result` (xem `data-model.md`) một đối tượng JSON, UTF-8.
- Không có điểm vào: in `status: no_entry_point` và gợi ý đổi từ khoá; mã thoát 0.

## `eval`

Lấy `question` và `based_on` từ front matter mỗi `serving/*.md` (trừ `_index.md`). Dòng `based_on` có dạng
`topic/slug#heading  (YYYY-MM-DD)`; bỏ phần ngày. In từng trang `recall` (heading), `recall bài` (số bài cần tìm được /
số bài cần — thước đo SC-001), `missing`, `invalid_refs`, và trung bình
cho từng nửa `tune` / `holdout` (nửa theo thứ tự tên file: chỉ số chẵn là `tune`). Mỗi heading chuẩn bị bỏ sót có
`cause` (xem `research.md` R5) và cuối báo cáo có số bỏ sót theo từng nguyên nhân, để chọn nấc tuning. `--half tune`
chỉ chạy nửa `tune` (dùng trong vòng tuning); không có `--half` chạy cả hai và ghi rõ. Không bao giờ ghi vào `serving/`.

## `check-serving`

Chạy `retrieve` với `question` của trang, tham số mặc định (kể cả `--strategy`, mặc định `default`). Với mỗi heading trong `## Dựa trên` (dạng
`[[slug#heading]]`), tìm xem có trong `Result.hits` không. Báo từng heading thiếu kèm điểm vào gần nhất. Dòng `## Dựa
trên` có `slug` trùng ở hai topic: báo "mơ hồ", không đoán.
