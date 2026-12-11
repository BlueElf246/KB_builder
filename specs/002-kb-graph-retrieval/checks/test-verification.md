# `checks/test-verification.md` — kiểm chứng test (T048)

Chạy ngày 2026-12-10. Phương pháp: với từng hành vi trọng yếu, **gỡ bản sửa** trong code, chạy test liên quan,
xác nhận **FAIL**, rồi **hoàn lại** và xác nhận **PASS**. Script: chạy từng mutation bằng replace đúng một chỗ.

| # | Hành vi | Bản sửa gỡ | Test | Gỡ → | Hoàn lại → |
| --- | --- | --- | --- | --- | --- |
| a | Bỏ qua cạnh hub (FR-005) | `retrieve`: 2 chỗ `include_hubs=include_hubs` → `False` (duyệt section + cạnh bài của `retrieve`) | `test_include_hubs_traverses_hub_edges` | FAIL | PASS |
| b | Cờ `truncated` + `text_chars` (FR-008) | `section_text`: trả `(text, False, full)` | `test_truncation_flag_and_full_length` | FAIL | PASS |
| c | `đ` → `d` trong `normalize` | `textindex.normalize`: bỏ `.replace("đ","d")…` | `test_d_stroke` | FAIL | PASS |
| d | Hoà điểm RRF theo id | `seeds_rrf`: bỏ `, kv[0]` khỏi key sort | `test_rrf_tie_broken_by_id_and_top` | FAIL | PASS |
| e | Dùng lại vector theo `embed_sha1` (FR-021) | `kb_graph.build`: `needed = sorted(g.sections)` thay `plan_vectors` | `test_second_build_same_hash_and_no_embedding` | FAIL | PASS |
| f | `save_graph` trong một giao dịch (FR-019) | `store.save_graph`: bỏ `with con:` | `test_interrupted_save_keeps_old_content` | FAIL | PASS |
| g | `fts_query` nháy token (FTS5 an toàn) | `textindex.fts_query`: trả token không nháy | `test_operator_words_are_plain_terms` (từ `and`/`or`/`near` thành toán tử FTS5) | FAIL | PASS |

Ghi chú: hai lượt đầu của (a) dùng mutation chỉ 1 chỗ (duyệt section) — `alpha/hubby` vẫn tới được qua cạnh
bài↔bài của `retrieve`, nên phải gỡ cả **hai** chỗ (duyệt section + duyệt bài); (g) lượt đầu dùng test
`test_special_characters_never_break_match` — vẫn PASS vì `normalize` đã loại ký tự đặc biệt trước khi vào
FTS5, nháy token là phòng thủ; test đúng phải là bài có từ `and`/`or`/`near`.

Tất cả 7 hành vi đều được test bảo vệ.
