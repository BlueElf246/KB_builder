# Build trên vault thật (T018, T025)

Chạy ngày 2026-12-08 qua `uv run --no-project --with-requirements tools/requirements-kbgraph.txt python3 -I tools/kb_graph.py`
(Python 3.14.4, fastembed 0.9.1, WSL 10 nhân, vault đọc qua `/mnt/c`).

## Tải model (T018, người dùng cho phép 2026-12-08)

| Mục | Kết quả |
| --- | --- |
| Model | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, 384 chiều |
| Nơi lưu | `~/.cache/kbgraph/models` (ngoài vault) |
| Dung lượng | 241 MB |
| Thời gian tải | 12,5 s (5 file từ Hugging Face Hub, không token) |
| `model --status` sau khi tải | đã tải, số chiều 384; không gọi mạng |

## Build

| Lần | Vector tính / dùng lại | Thời gian | RAM tối đa | `structure_hash` |
| --- | --- | --- | --- | --- |
| `build` (kế hoạch, không ghi) | sẽ tính 3.208/3.208 | 5,13 s | 78 MB | — |
| `build --apply` lần 1 | 3.208 / 0 | **229,95 s** | 1,15 GB | `755da138cb81ee7d95889a24a16a3319f11d03a8` |
| `build --apply` lần 2 | **0 / 3.208** | 37,21 s | 684 MB | `755da138cb81ee7d95889a24a16a3319f11d03a8` |

- File `tools/_cache/kbgraph/kbgraph.db`: 11,4 MB, một file duy nhất (không `-wal`/`-shm`).
- `structure_hash` trùng với mã băm dựng trong bộ nhớ ở US1 (`checks/us1-vault.md`) và giữa hai lần build: SC-003 ✅.
- Lần 2 không nhúng lại vector nào: FR-021 ✅.
- Báo cáo dựng giống US1: 251 bài, 3.208 section, 1.523 cạnh section, 950 cạnh bài ↔ bài (190 cạnh hub), 0 cạnh bị bỏ.
- `stats`: 3.208/3.208 section có vector, 0 bài đổi từ lần dựng.

### sha1 nguồn trước / sau (SC-006 ✅)

| Thư mục | Trước | Sau |
| --- | --- | --- |
| `bronze/` | `5b75a768a48a` | `5b75a768a48a` |
| `silver/` | `b36a67ed1dad` | `b36a67ed1dad` |
| `gold/` | `5f9e87c70666` | `5f9e87c70666` |
| `serving/` | `612787a18fbb` | `612787a18fbb` |

(Cách băm khác `checks/us1-vault.md` nên giá trị khác; so trước/sau trong cùng lần chạy.)

## Nhận xét

- Lần 2 mất 37 s dù không nhúng gì: `build --apply` luôn nạp model (khoảng 2 s) và ghi lại toàn bộ bảng cấu trúc qua
  `/mnt/c`. Chưa đo tách từng phần. Có thể bỏ nạp model khi không có vector cần tính; chưa sửa, chờ người dùng quyết.
- Nhúng 3.208 section trên CPU mất khoảng 3,8 phút và dùng 1,15 GB RAM; chỉ xảy ra khi dựng lần đầu hoặc đổi model.
