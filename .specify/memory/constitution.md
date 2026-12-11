# research_space KB Constitution

Luật chung cho lệnh **compile** của vault (bronze → silver → gold) và các tool trong `tools/`.
Luật cách làm cụ thể (format silver, format bài gold, serving) vẫn ở `CLAUDE.md`. Luật của riêng một
tính năng nằm trong `specs/NNN-…/spec.md`. Câu luật viết theo EARS ubiquitous.

Nhãn: **[QUY ƯỚC]** = vault đang làm theo phần lớn, mọi thay đổi mới phải theo.
**[MỤC TIÊU]** = chưa làm đều, mọi thay đổi mới phải theo, phần cũ sửa dần (baseline > 0).

Mỗi luật ghi **Kiểm bởi** — công cụ đang chạy thật:
- tầng 1: `tools/kblib/` + `tools/kb_compile.py` (làm thay, mặc định dry-run);
- tầng 2: `python -I tools/kb_audit.py --baseline tools/kb_baseline.json` (mã luật trong thông báo);
- tầng 3: `python -I tools/verify_gold.py` (chỉ đọc, báo cáo `reports/verify-gold-<date>.md`);
- test: `python -I -m unittest discover -s tools/test` (fixture mỗi lỗi thật, `test_regression.py`);
- *phán đoán*: việc người hoặc LLM quyết.

Dẫn chứng lấy từ `reports/nightly-*.md` và `specs/001-kb-compile/research.md`.

## Core Principles

### I. Bronze là nguồn, không bị sửa

- **C1 [QUY ƯỚC] Bronze bất biến.** The compile shall never edit or delete a bronze file; the only allowed
  change is moving a superseded version to `bronze/_superseded/<doc_id>/`, keeping its file name
  (` (2)`, ` (3)` on collision).
  Kiểm bởi: tầng 1 `kblib.versions.move_superseded()` — hàm duy nhất ghi vào bronze, chỉ `os.replace`, từ chối
  file ngoài `bronze/`, trong `attachments/` hoặc `_superseded/`; test so sha1 toàn bronze trước/sau
  (`test_compile_cli`, `test_versions`); tầng 2 `silver_bronze_missing` (C1).
- **C2 [QUY ƯỚC] Hash bỏ CR.** The compile shall compute `bronze_sha1` as the first 12 hex of the sha1 of
  the file with every CR removed.
  Kiểm bởi: tầng 1 `kblib.ids.sha12()` — một chỗ duy nhất, `kb_audit` dùng lại; `test_ids`.
- **C3 [QUY ƯỚC] Phiên bản mới nhất.** The compile shall treat files with the same `source` (normalized:
  Confluence `pageId` and `/pages/N/` are one key) or the same doc_id as versions of one document, and compile
  only the one with the newest `created`, ties broken by newest mtime; two different silver doc_ids are never
  grouped.
  Kiểm bởi: tầng 1 `kblib.versions.group_versions()`, `pick_latest()`; `kb_compile pending|supersede`;
  tầng 2 `old_versions_outside_superseded`; `test_regression` 05, 06.
  Dẫn chứng: nightly 2026-11-26, GORIC-3378 có hai dạng URL; GORIC-3687 có 4 bản, hoà `created`.
- **C4 [MỤC TIÊU] Bronze rỗng không được compile.** The compile shall refuse a bronze file with no content
  and report it as an open issue.
  Kiểm bởi: tầng 1 `kb_compile silver` từ chối (mã thoát 1); tầng 2 `C4` (baseline 1);
  `test_regression` 07.
  Dẫn chứng: nightly 2026-11-30, một file 0 byte nằm trong `pending_bronze` nhiều ngày.

### II. Silver là chỉ mục đúng của bronze

- **C5 [QUY ƯỚC] Một cách chia section.** The vault shall assign section ids with one shared parser used by
  every tool: `s0` for the text before the first heading (only when it has text), `s<N>` per heading outside
  code fences (```` ``` ```` and `~~~`), and the whole body as `s0` when the file has no heading.
  Kiểm bởi: tầng 1 `kblib.parse.parse()` — `kb_compile`, `kb_audit`, `verify_gold`, `compile_dbx_docs` cùng
  gọi; khớp 219/225 silver cũ (research R1b); `test_parse`, `test_regression` 08.
  Dẫn chứng: trước 2026-12-02 có ba bộ tách lệch nhau; bộ của `compile_dbx_docs.py` không nhận `~~~`.
  Trang không heading luôn là `s0`: người dùng chọn 2026-12-02 (R1b).
- **C6 [MỤC TIÊU] Khoảng dòng phủ kín.** The silver section table shall list every section in document
  order, and its line ranges shall cover every non-blank line of the bronze body.
  Kiểm bởi: tầng 1 `kb_compile silver` sinh bảng từ `parse()`; tầng 2 `C6` (baseline 5: GORIC-2968, 3378,
  3687, NSC-4653, data-engineering-with-databricks); `test_regression` 01.
  Dẫn chứng: nightly 2026-11-25, NSC-4653 s24 dừng ở L196, mất L197 khỏi silver và gold dù sha1 khớp.
- **C7 [MỤC TIÊU] Giá trị trong danh sách.** The silver front matter shall use a `topic` listed in
  `silver/_topics.md` and a `doc_type` from the allowed list in CLAUDE.md.
  Kiểm bởi: tầng 2 `C7` (baseline 1: `doc_type: design`); `test_regression` 02.
- **C8 [MỤC TIÊU] Mô tả bám section.** The silver description of a section shall name only things written
  in that section's own content, in at most two sentences.
  Kiểm bởi: phán đoán (LLM viết); tầng 2 `C8` độ dài / lặp heading (baseline 63, phần lớn mô tả máy sinh của
  databricks-docs); tầng 3 `verify_gold` mục "Mô tả silver lệch section"; `test_regression` 03.
  Dẫn chứng: nightly 2026-11-25, FoDE s705/s706 bị mô tả là phần index.
- **C9 [QUY ƯỚC] Danh sách bản cũ gọn.** The silver file shall record every superseded version once, in the
  compact `superseded:` list, with its path and `bronze_sha1`.
  Kiểm bởi: tầng 1 `kblib.silver` ghi khối gọn (`kb_compile supersede`); tầng 2 `silver_not_compacted` (C9).

### III. Gold phủ đủ, không bịa, mỗi section một nhà

- **C10 [MỤC TIÊU] Phủ đủ.** The gold home article of a section shall contain every rule, number,
  condition, column, example, table and code block of that section.
  Kiểm bởi: phán đoán (LLM viết); tầng 3 `verify_gold` mục "Thiếu" — không đạt, không có ngoại lệ.
  Dẫn chứng: FoDE 21/22 bài không đạt (verify 2026-12-02); người dùng quyết 2026-12-01: không có ngoại lệ
  "cô đọng", kể cả với sách — phải viết lại.
- **C11 [QUY ƯỚC] Một nhà.** Every non-skipped silver section shall be listed in the `sources` of exactly
  one gold article.
  Kiểm bởi: tầng 2 `section_claimed_twice`, `section_not_in_any_sources`, `sources_missing_section` (C11);
  `kb_compile bookkeep` không điền ô bị hai bài nhận (mã thoát 1).
- **C12 [MỤC TIÊU] Không bịa.** The gold article shall state only what its source sections state.
  Kiểm bởi: phán đoán; tầng 3 `verify_gold` mục "Có thể bịa" — không đạt.
- **C13 [QUY ƯỚC] Không trùng nội dung.** The same rule, table, column list or code shall be covered in
  full in one article only; others refer to it.
  Kiểm bởi: tầng 2 `dup_candidates` (lọc trước); người quyết.
  Dẫn chứng: nightly 2026-11-27, bảng cột GORIC-3687 nằm ở hai bài.

### IV. Liên kết và chỉ mục suy ra được thì máy làm

- **C14 [QUY ƯỚC] Cột gold và index.** The compile shall fill the silver `gold` column from the article
  `^[...]` citations, and add missing rows to `_index.md` and `_master-index.md`.
  Kiểm bởi: tầng 1 `kb_compile bookkeep`; tầng 2 `silver_empty_gold_cell`, `index_missing_row`; `test_bookkeep`.
- **C15 [MỤC TIÊU] Link đúng cấp.** Section links shall stay inside one article and use only the relation
  vocabulary; every `[[link]]` and `^[citation]` shall resolve; gold shall not contain relative Markdown links
  to files outside the vault.
  Kiểm bởi: tầng 2 `broken_links`, `broken_citations`, `bad_relation_name`, `lienket_outside_article` và
  `C15` link tương đối (baseline 23); `test_regression` 04.
  Dẫn chứng: nightly 2026-11-27, 25 link `](../data-model.md)` trong các bài SDD.
- **C18 [MỤC TIÊU] Bài gold có liên kết section.** Every gold article shall have a `## Liên kết` section whose
  lines link only relations its sources state; a content heading may stay unlinked when no source states a
  relation.
  Kiểm bởi: tầng 2 `C18` (baseline 1: `databricks-de-associate-doc-links`); tầng 3 `verify_gold` tỉ lệ heading
  được liên kết (số đo); `compile_dbx_docs.py` sinh `DETAILS` cha → con (174 bài, 855 dòng, 2026-12-02).
  Dẫn chứng: đo 2026-12-01, 174 bài `databricks-docs` và 1 bài `de-learning-resources` không có `## Liên kết`.

### V. Thay đổi đi đúng chỗ

- **C16 [QUY ƯỚC] Section đổi thì sửa bài nhà.** When a bronze section changes, the compile shall update
  that section's home article in place and not append a duplicate.
  Kiểm bởi: tầng 1 `silver/_state/<doc_id>.json` (hash từng section, 219 file) + `kb_compile changed` liệt kê
  bài nhà; `kb_compile silver` giữ mô tả section không đổi, gắn `⚠ changed` cho section đổi;
  `test_regression` 09.
  Dẫn chứng: nightly 2026-11-20, bronze đổi sha1 nhưng "no previous copy … to diff against".
- **C17 [QUY ƯỚC] Nightly chỉ tự sửa phần an toàn.** The nightly run shall apply only the safe fixes listed
  in CLAUDE.md and report everything else.
  Kiểm bởi: phán đoán; mọi lệnh ghi của `kb_compile` mặc định dry-run; báo cáo `reports/nightly-*.md`.

### VI. Truy xuất bằng graph

- **C19 [MỤC TIÊU] Trang serving phải lấy được bằng công cụ truy xuất.** Khi viết hay làm mới một trang
  `serving/`, the answer shall be retrievable by `kb_graph.py query` / `kb_retrieve`: every `[[slug#heading]]`
  in `## Dựa trên` must appear in the retrieval result for the page's `question`, or the page must say why
  the heading was added by hand.
  Kiểm bởi: `python -I tools/kb_graph.py check-serving serving/<slug>.md`; dẫn chứng: `checks/us2-check-serving.md`
  (471 ref, 363 ngoài kết quả ở `limit` 15 trên 28 trang — trạng thái khi Luật thêm vào) và `checks/final.md`.
  Ghi chú: `limit` dùng khi kiểm là `limit` mặc định của tool (25, 2026-12-09); trang dẫn nhiều heading hơn
  `limit` không thể đạt 0 vi phạm bằng một lượt truy xuất.

## Phân tầng kiểm tra

| Tầng | Ở đâu | Chạy khi | Làm gì |
| --- | --- | --- | --- |
| 1. Codebase | `tools/kblib/`, `tools/kb_compile.py` | mỗi lần compile | `parse`, `sha12`, `doc_id`, `group_versions`, `move_superseded`, khung silver, `bookkeep`, `changed` |
| 2. Lint | `tools/kb_audit.py` + `tools/kb_baseline.json` | sau mỗi lần compile, nightly, hook sau Edit/Write | kiểm cơ học, chỉ đọc; vi phạm cũ trong baseline, chỉ được giảm |
| 3. Verification | `tools/verify_gold.py` | sau một đợt compile, nightly | so gold với bronze: phủ đủ, không bịa, mô tả bám section; chỉ đọc |
| Phán đoán | LLM + người | khi compile | chọn topic, viết mô tả, cắt và viết bài, đặt link, quyết trùng lặp |

Bug tìm được: lưu bronze gây lỗi vào `tools/test/fixtures/`, viết test tái hiện, sửa ở tầng rẻ nhất, thêm
"Kiểm bởi". Bộ kiểm báo động giả thì sửa check, không nới luật (ví dụ research R6b). Kiểm chứng test bằng cách
gỡ bản sửa và xem test fail (tasks.md "Kiểm chứng test").

## Quy trình phát triển

- Tính năng mới cho tool đi theo `serving/blueprint-dev-tinh-nang-moi.md`: spec → plan → tasks →
  implement theo tầng, người dùng duyệt ở mỗi ranh giới pha.
- Mỗi tính năng một thư mục `specs/NNN-ten/`. Script chạy bằng `python -I`, không gọi mạng trong tầng 1–2.
- Tool không bao giờ ghi vào `bronze/` (trừ C1), `raw/`, `*_bk/`, và không xoá trang gold/serving.
- Trả lời câu hỏi từ gold dùng công cụ truy xuất (`kb_graph.py query` / `kb_retrieve`) theo
  `serving/blueprint-dev-tinh-nang-moi.md` và skill `answering-from-gold`; kiểm bằng `check-serving` (C19).

## Governance

- Constitution này đứng trên mọi thực hành khác của tool; khi lệch với CLAUDE.md thì sửa một trong hai
  trong cùng một thay đổi.
- Thêm luật mới phải kèm dẫn chứng (lỗi trong báo cáo nightly, hoặc số đo trên vault) và ghi "Kiểm bởi",
  hoặc ghi rõ là việc cần phán đoán.
- Tăng phiên bản: **MAJOR** = bỏ luật hoặc đổi nghĩa làm phần đang đúng thành sai; **MINOR** = thêm luật,
  hoặc chuyển MỤC TIÊU → QUY ƯỚC (khi luật có kiểm tra và baseline về 0); **PATCH** = sửa câu chữ.
- Mọi thay đổi constitution do người dùng duyệt.

## Lịch sử

| Phiên bản | Ngày | Nội dung |
| --- | --- | --- |
| 1.0.0 | 2026-12-01 | C1–C17 |
| 1.1.0 | 2026-12-01 | thêm C18; C10 không có ngoại lệ cô đọng |
| 1.2.0 | 2026-12-02 | "Kiểm bởi" theo công cụ đã chạy (spec 001-kb-compile); C5 → QUY ƯỚC (một bộ tách, trang không heading là `s0`); C14, C16 → QUY ƯỚC; C4, C7 → MỤC TIÊU (còn baseline) |
| 1.3.0 | 2026-12-10 | thêm C19 [MỤC TIÊU] — trang serving phải lấy được bằng công cụ truy xuất, kiểm bởi `kb_graph.py check-serving` (spec 002-kb-graph-retrieval); "Quy trình phát triển" nhắc công cụ truy xuất |

**Version**: 1.3.0 | **Ratified**: 2026-12-01 | **Last Amended**: 2026-12-10
