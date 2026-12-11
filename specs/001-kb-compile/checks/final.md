# Kiểm tra cuối — 001-kb-compile (T044)

- **Ngày:** 2026-12-02
- **Người chạy:** Claude (phiên Claude Code), người dùng duyệt T038, T041–T043 và quyết định R1b trong phiên
- **Cách chạy:** [quickstart.md](../quickstart.md) §0–§6 trên vault thật; §2 trên vault tạm

| § | Kiểm | Kết quả | Đạt? |
| --- | --- | --- | --- |
| 0 | `python -I -m unittest discover -s tools/test` | 81 test, OK (≈ 3–4 giây) | ✅ |
| 0 | Kiểm chứng test (SC-003) | gỡ 4 bản sửa → 3 / 11 / 2 / 3 test fail; đặt lại 81/81 pass (tasks.md "Kiểm chứng test") | ✅ |
| 1 | `kb_compile state --init` (SC-004) | khớp 219/225 (97,3%); 6 lệch ⊆ research R1 + R2 | ✅ |
| 2 | bronze mới trên vault tạm | `pending` → NEW; `silver --topic … --apply` → 5 section; lần hai "0 thay đổi" (FR-010) | ✅ |
| 3 | `kb_audit --baseline tools/kb_baseline.json` (SC-005) | 96 vi phạm có mã luật, 0 vi phạm mới, mã thoát 0, ≈ 2,5 giây | ✅ |
| 4 | `verify_gold --topic data-engineering-fundamentals` (SC-006, FR-021) | 22 bài, 21 KHÔNG ĐẠT (danh sách thiếu theo section); s705/s706 báo mô tả lệch | ✅ |
| 4 | `verify_gold` trên fixture | đúng 2 chỗ: code `make deploy` thiếu, số `45` có thể bịa | ✅ |
| 5 | `kb_compile changed` / `bookkeep` (dry-run) | không có section đổi; 0 thay đổi sổ sách | ✅ |
| 6 | databricks-docs có `## Liên kết` (SC-009) | 174 bài, 855 dòng `DETAILS`; 0 link gãy; baseline C18 175 → 1 | ✅ |
| — | `kb_compile pending` trên vault | chỉ còn EMPTY `Kỹ sư IT ngoài 40 tuổi…` (C4) | ✅ |
| — | Hook `PostToolUse` | file sạch: im lặng; file có lỗi: đưa C15 + C18 vào ngữ cảnh agent, không chặn | ✅ |

## Đã ghi vào vault

| Ở đâu | Gì |
| --- | --- |
| `tools/kblib/` (7 module), `tools/kb_compile.py`, `tools/verify_gold.py` | mới |
| `tools/kb_audit.py` | dùng `kblib`; thêm C4, C6, C7, C8, C15, C18; `--root/--baseline/--update-baseline/--init-baseline/--changed` |
| `tools/compile_dbx_docs.py` | dùng `kblib.parse`; sinh `## Liên kết`; `--out` |
| `tools/kb_baseline.json` | 94 khoá (C4 1, C6 5, C7 1, C8 63, C15 23, C18 1) |
| `tools/test/` | 81 test + fixture 9 lỗi thật |
| `silver/_state/*.json` | 219 file hash từng section |
| `gold/databricks-docs/*.md` | 174 bài thêm `## Liên kết` (bản cũ sao lưu ở `C:/Users/DatLM11/Downloads/backup-gold-databricks-docs-2026-12-02/`) |
| `reports/verify-gold-2026-12-02.md` | báo cáo tầng 3 đầu tiên: 232 bài, 48 không đạt |
| `.specify/memory/constitution.md` | 1.2.0 |
| `CLAUDE.md` | mục ids, silver, Commands, nightly dùng công cụ |
| `.claude/settings.json`, `.claude/hooks/lint-on-edit.py` | hook tầng 2 |

Không sửa bronze; không xoá trang gold/serving.

## Còn mở (cho người dùng)

1. **48 bài không đạt verify** (`reports/verify-gold-2026-12-02.md`): 21 bài FoDE cần viết lại cho đủ (C10); phần
   còn lại là thiếu thật lẫn một ít nhiễu sót (research R6b) — nhiễu đi theo vòng lặp fixture → sửa check.
2. **Baseline 94 khoá** cần sửa dần: 5 silver hở dòng (chạy `kb_compile silver` cho các doc đó rồi viết lại mô tả
   `⚠ changed`), `doc_type: design`, 23 link tương đối, 63 mô tả databricks-docs dài 3 câu, 1 bài thiếu `## Liên kết`,
   1 bronze rỗng (clip lại hoặc tự xoá).
3. 116 mô tả silver lệch section theo `verify_gold` — nhiều mục là mô tả tiếng Việt cho nguồn tiếng Anh (độ trùng
   từ thấp), cần xem trước khi coi là lỗi.
