# Tasks: kb-compile — code hoá lệnh compile của vault

**Input**: Design documents from `specs/001-kb-compile/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md),
[contracts/](contracts/), [quickstart.md](quickstart.md); constitution `.specify/memory/constitution.md` 1.1.0

**Tests**: Bắt buộc. Spec yêu cầu fixture và test hồi quy cho 9 lỗi thật (SC-002) và kiểm chứng test (SC-003);
blueprint yêu cầu mỗi task kết thúc bằng một phép kiểm. Test dùng `unittest` (research R3), chạy
`python -I -m unittest discover -s tools/test -v`.

**Organization**: Task chia theo user story. US1 là MVP (tầng 1).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: chạy song song được (khác file, không chờ task chưa xong)
- **[Story]**: US1–US4 theo spec

## Quy tắc chung cho mọi task

- Chỉ stdlib Python 3.11, chạy `python -I`. Không gọi mạng, không gọi LLM.
- Không ghi vào `bronze/` ngoài `kblib.versions.move_superseded()` (C1). Lệnh ghi file mặc định dry-run (R5).
- Test đọc fixture trong `tools/test/fixtures/`, không đọc vault thật. Riêng test "khớp silver cũ" (T020) chỉ đọc vault.
- Mỗi task xong khi test của nó pass. Task có hậu tố **(kiểm: …)** ghi phép kiểm nghiệm thu.

---

## Phase 1: Setup

**Purpose**: khung thư mục và bộ chạy test

- [x] T001 Tạo gói `tools/kblib/__init__.py` (khai báo `ROOT` = gốc vault, `__all__`) và thư mục `tools/test/fixtures/` theo cây trong plan.md (kiểm: `python -I -c "import sys; sys.path.insert(0,'tools'); import kblib"` chạy được)
- [x] T002 [P] Tạo `tools/test/helpers.py` (không dùng `__init__.py`: `python -I` bỏ cwd khỏi sys.path, nên test chạy bằng `discover -s tools/test`) (đường dẫn fixture, hàm tạo thư mục vault tạm `tempfile.TemporaryDirectory()` có `bronze/ silver/ gold/`, hàm sha1 toàn thư mục để kiểm C1) (kiểm: `python -I -m unittest discover -s tools/test` chạy, 0 test)

---

## Phase 2: Foundational (dùng chung cho mọi story)

**Purpose**: `ids` và `parse` là nguồn duy nhất cho hash và section id; mọi story phụ thuộc

**⚠️ CRITICAL**: chưa xong phase này thì chưa làm story nào

- [x] T003 [P] Viết test `tools/test/test_ids.py`: `sha12` giống nhau cho bản CRLF và LF (C2); `doc_id` lấy `GORIC-3378` từ tên file / title, còn không thì slug; `source_key` gộp `viewpage.action?pageId=341382952` và `/spaces/GOR/pages/341382952/…`; bỏ `&t=12s` của YouTube — theo contracts/kblib-api.md `kblib.ids`
- [x] T004 [P] Viết test `tools/test/test_parse.py` theo "Hợp đồng hành vi" trong contracts/kblib-api.md `kblib.parse`: heading trong ```` ``` ```` và `~~~` bị bỏ qua, ```` ``` ```` bên trong `~~~` không đóng khối, fence có tiền tố `>`, heading rỗng bỏ qua, khoảng dòng liên tiếp phủ tới cuối file, file không heading thành `p<N>` ~300 từ, `sha1` không đổi khi section khác thêm dòng, chạy hai lần cùng kết quả
- [x] T005 [P] Implement `tools/kblib/ids.py`: `sha12` (trả đúng 12 hex — data-model.md `Doc.sha1`), `slug`, `doc_id`, `source_key` (chuyển logic `source_key` từ `tools/kb_audit.py:245`) (kiểm: T003 pass)
- [x] T006 Implement `tools/kblib/parse.py`: `parse(text, *, layout)` trả `Doc` và `Section` đúng data-model.md (`Doc.n_lines`, `Doc.body_start`, `Doc.empty`, `Doc.sha1`, `Section.id`, `Section.level` (0–6), `Section.path`, `Section.start`, `Section.end`, `Section.kinds`, `Section.sha1`, `Section.children`); hằng `PARSER_VERSION = 1`; `kinds` chuyển từ `tools/compile_dbx_docs.py:106` và nhận cả `~~~` (kiểm: T004 pass)
- [x] T007 [P] Implement `tools/kblib/gold.py`: `read(path) -> GoldArticle` (`GoldArticle.sources` mở rộng `s1-s3+s5`, `GoldArticle.headings` kèm `cites`, `GoldArticle.lienket`, `GoldArticle.updated` theo data-model.md), `content_headings()`; chuyển `expand_ids`/`parse_refs` từ `tools/kb_audit.py:128-156`; test trong `tools/test/test_gold.py` (kiểm: test pass trên 2 bài gold mẫu trong fixture)

**Checkpoint**: `kblib.ids`, `kblib.parse`, `kblib.gold` dùng được

---

## Phase 3: User Story 1 — Khung silver tất định (P1) 🎯 MVP

**Goal**: bronze mới hoặc đổi → silver khung đầy đủ phần tất định, bản cũ vào `_superseded`, có hash từng section

**Independent Test**: quickstart.md §1–§2. Chạy trên fixture có file mới, file đổi, hai phiên bản; silver đúng khung,
chạy lại không đổi gì, sha1 bronze không đổi

### Fixtures và test cho US1

- [x] T008 [P] [US1] Tạo fixture `tools/test/fixtures/nsc4653_tail/`: bronze rút gọn giữ cấu trúc heading cuối và dòng cuối "Release mục tiêu …" (L197 tương đối), silver cũ dừng trước dòng cuối (lỗi nightly 2026-11-25)
- [x] T009 [P] [US1] Tạo fixture `tools/test/fixtures/versions/`: 4 bản GORIC-3687 cùng `source`, hai bản cùng `created` (khác mtime, đặt bằng `os.utime` trong test); 2 bản GORIC-3378 khác dạng URL; 2 file cùng video YouTube nhưng doc_id silver khác (transcript / slide)
- [x] T010 [P] [US1] Tạo fixture `tools/test/fixtures/empty_bronze/` (file 0 byte) và `tools/test/fixtures/new_doc/` (một bronze có front matter, preamble, heading lồng, bảng, khối `~~~`)
- [x] T011 [P] [US1] Viết test `tools/test/test_versions.py`: nhóm và chọn bản mới nhất (C3, data-model.md `VersionGroup.key`, `VersionGroup.latest`, quy tắc "doc_id silver khác thì không cùng nhóm"); `superseded_target` thêm ` (2)` khi trùng; `move_superseded` từ chối file ngoài `bronze/` và trong `bronze/attachments/`, `apply=False` không đụng file
- [x] T012 [P] [US1] Viết test `tools/test/test_silver.py`: `skeleton` điền đủ trường tất định, `TODO` cho `topic/doc_type/language/description` (data-model.md `SilverIndex` front matter, `SilverRow.description`); `render`→`read` vòng tròn không mất dữ liệu; `merge` giữ `description`/`gold` của section có sha1 không đổi và gắn `⚠ changed` cho section đổi (data-model.md `SilverRow` "Merge khi refresh"); đọc đúng `layout` `preamble_in_s1` (data-model.md `SilverIndex.layout`); khối `superseded:` gọn (C9)
- [x] T013 [P] [US1] Viết test `tools/test/test_compile_cli.py` cho `kb_compile pending|silver|supersede|state` trên vault tạm: NEW/CHANGED/EMPTY/VERSIONS đúng như ví dụ trong contracts/cli.md; dry-run không ghi file; `--apply` hai lần thì lần hai `0 thay đổi` (FR-010); sha1 toàn `bronze/` trước/sau bằng nhau trừ file đã chuyển (C1, SC-007); fixture nsc4653_tail ra section cuối phủ tới dòng cuối (C6)

### Implementation cho US1

- [x] T014 [P] [US1] Implement `tools/kblib/versions.py`: `group_versions` (data-model.md `VersionGroup.key`, `VersionGroup.members`, `VersionGroup.latest`, `VersionGroup.older`), `pick_latest`, `superseded_target(root, …)`, `move_superseded(root, …, apply)` theo contracts/kblib-api.md `kblib.versions` (dùng `os.replace`, không đọc-ghi nội dung) (kiểm: T011 pass)
- [x] T015 [P] [US1] Implement `tools/kblib/state.py`: `build`, `load`, `save(apply)`, `diff` theo data-model.md `StateFile.bronze_sha1`, `StateFile.parser_version`, `StateFile.sections` và contracts/files.md (kiểm: test `tools/test/test_state.py` — diff chỉ ra đúng section đổi / thêm / mất)
- [x] T016 [US1] Implement `tools/kblib/silver.py`: `read`, `skeleton(topic=…)`, `merge`, `render`, `write(apply)` (data-model.md `SilverRow.lines` dạng `L<a>-<b>`, `SilverRow.gold` giữ nguyên khi merge, `SilverIndex.layout`) (đọc bảng như `tools/kb_audit.py:176-180`; ghi đúng format silver trong CLAUDE.md; đường dẫn heading nối ` › `) (kiểm: T012 pass)
- [x] T017 [US1] Implement `tools/kb_compile.py` lệnh `pending` và `silver` với `--bronze/--out/--topic/--apply/--json`: bronze mới cần `--topic` (thiếu thì chỉ in kế hoạch, ghi vào `silver/<topic>/`); bronze CHANGED thì `merge` với silver cũ + StateFile (FR-008); từ chối bronze rỗng (C4, data-model.md `Doc.empty`) theo contracts/cli.md
- [x] T018 [US1] Thêm lệnh `supersede` vào `tools/kb_compile.py`: chỉ chuyển bản cũ khi bản mới nhất đã có silver, rồi cập nhật khối `superseded:` của silver (C1, C3, C9) (kiểm: T013 phần versions pass)
- [x] T019 [US1] Thêm lệnh `state --init` vào `tools/kb_compile.py`: sinh `silver/_state/<doc_id>.json` cho silver chưa có, in số silver khớp/lệch với `parse()` (kiểm: T013 pass)
- [x] T020 [US1] Viết test `tools/test/test_vault_compat.py` (chỉ đọc vault thật, bỏ qua nếu không có `silver/`): `parse()` khớp id + khoảng dòng (đầu và cuối) với ≥ 95% silver hiện có, và danh sách lệch chỉ gồm file đã biết ở research.md R1 + R2 (SC-004) (kiểm: tỉ lệ ≥ 95%, file lệch ⊆ R1 ∪ R2)

**Checkpoint**: US1 chạy độc lập; `python -I tools/kb_compile.py pending` dùng được ngay trên vault thật

---

## Phase 4: User Story 2 — Lint chặn lỗi cơ học, có baseline (P2)

**Goal**: `kb_audit` thêm C4, C6, C7, C8, C15, C18; vi phạm cũ vào baseline chỉ được giảm

**Independent Test**: quickstart.md §3. Mỗi fixture lỗi cho đúng một vi phạm mới; vault thật 0 vi phạm mới, < 10 giây

### Fixtures và test cho US2

- [x] T021 [P] [US2] Tạo fixture `tools/test/fixtures/lint/`: silver `doc_type: design`; silver hở khoảng dòng; mô tả 4 câu và mô tả trùng heading; bài gold có `[data-model.md](../data-model.md#x)` (lỗi nightly 2026-11-27); bài gold không có `## Liên kết`; bronze rỗng chờ compile
- [x] T022 [P] [US2] Viết test `tools/test/test_audit_rules.py`: mỗi fixture ra đúng một Finding với `rule`, `file`, `line`, `message` có cách sửa (FR-012, data-model.md `Finding.rule`, `Finding.message`, `Finding.line` có thể rỗng, `Finding.severity` = `fail` cho mọi luật lint); `Finding.key` không chứa số dòng (data-model.md `Finding.key`)
- [x] T023 [P] [US2] Viết test `tools/test/test_baseline.py`: vi phạm có khoá trong baseline không làm fail; `--update-baseline` từ chối khi có khoá mới, chấp nhận khi chỉ xoá; `--init-baseline` từ chối khi file đã có (data-model.md `Baseline.keys` chỉ được xoá, FR-013); chạy `--baseline` không ghi file nào — sha1 toàn vault tạm trước/sau bằng nhau (FR-014)

### Implementation cho US2

- [x] T024 [US2] Đổi `tools/kb_audit.py` sang dùng `kblib.ids.sha12`, `kblib.ids.source_key`, `kblib.gold`, `kblib.silver.read` thay hàm tự viết (giữ nguyên tên và số đếm của các check cũ) (kiểm: bảng đếm của `kb_audit` trước/sau đổi giống hệt trên vault thật)
- [x] T025 [US2] Thêm luật C4, C6 (hở giữa + thiếu đuôi, bỏ dòng trống cuối file — research.md R2), C7 (`topic` trong `_topics.md`, `doc_type` trong danh sách CLAUDE.md) vào `tools/kb_audit.py` (kiểm: phần tương ứng của T022 pass)
- [x] T026 [US2] Thêm luật C8 (mô tả > 2 câu, trùng heading), C15-relative (link Markdown tương đối ngoài code), C18 (thiếu `## Liên kết`; chỉ bài viết, bỏ `_index.md` và `_master-index.md`) vào `tools/kb_audit.py` (kiểm: T022 pass)
- [x] T027 [US2] Thêm `--baseline`, `--update-baseline`, `--init-baseline`, `--changed`, mã thoát 0/1/2 vào `tools/kb_audit.py` theo contracts/cli.md (kiểm: T023 pass)
- [x] T028 [US2] Lập `tools/kb_baseline.json` bằng `--init-baseline` trên vault thật; ghi số khoá từng luật vào mục "Baseline lúc lập" cuối tasks.md này (kỳ vọng C18 = 175, C6 = các file ở research.md R2) (kiểm: chạy lại `--baseline` ra mã thoát 0, dưới 10 giây — SC-005)

**Checkpoint**: US1 + US2 chạy độc lập

---

## Phase 5: User Story 3 — Đối chiếu gold với bronze (P3)

**Goal**: `verify_gold.py` chỉ đọc, báo thiếu / có thể bịa / mô tả lệch / tỉ lệ heading được liên kết

**Independent Test**: quickstart.md §4. Fixture có 1 khối code thiếu + 1 con số lạ → báo đúng 2 chỗ

### Fixtures và test cho US3

- [x] T029 [P] [US3] Tạo fixture `tools/test/fixtures/verify/`: bronze 2 section (3 khối code, 1 bảng, vài con số, định danh backtick), bài gold tiếng Việt thiếu 1 khối code và thêm 1 con số không có trong nguồn; silver có mô tả của s705/s706 kiểu FoDE (nói về "alphabetical index" trong khi section là tiểu sử tác giả / colophon)
- [x] T030 [P] [US3] Viết test `tools/test/test_verify_gold.py`: đúng 1 `missing` loại code và 1 `maybe_invented` loại number (data-model.md `VerifyReport.missing`, `VerifyReport.maybe_invented`); 2 `desc_drift` cho s705/s706 (data-model.md `VerifyReport.desc_drift`); `link_ratio` đúng (data-model.md `VerifyReport.link_ratio`, FR-023); "3,000" và "3.000" coi là cùng số (research.md R6); không ghi file nào ngoài báo cáo

### Implementation cho US3

- [x] T031 [US3] Implement trích "mảnh cứng" trong `tools/verify_gold.py`: khối code chuẩn hoá khoảng trắng, ô đầu mỗi dòng bảng, con số (≥ 2 chữ số, %, ngày, phiên bản, chuẩn hoá dấu phân cách), định danh (backtick, snake_case, CamelCase, mã ticket) theo research.md R6
- [x] T032 [US3] Implement so sánh từng bài gold với section trong `sources` (dùng `kblib.gold`, `kblib.silver`, `kblib.parse`) → `missing` (fail, không ngoại lệ topic — FR-021), `maybe_invented` (fail), `desc_drift`, `link_ratio` (data-model.md `Finding.severity` = `metric`) (kiểm: T030 pass)
- [x] T033 [US3] Implement CLI `--article/--topic/--json` và báo cáo `reports/verify-gold-<date>.md` đúng contracts/files.md (kiểm: chạy `--topic data-engineering-fundamentals` trên vault thật ra báo cáo, mọi bài FoDE thiếu có danh sách theo section)

**Checkpoint**: US1–US3 chạy độc lập

---

## Phase 6: User Story 4 — Sổ sách gold tự điền (P4)

**Goal**: điền cột gold, dòng index; liệt kê bài nhà của section đã đổi (C14, C16)

**Independent Test**: quickstart.md §5. Xoá ô gold + dòng index trong fixture → `bookkeep --apply` khôi phục; đổi
section s8 → `changed` liệt kê đúng một bài nhà

- [x] T034 [P] [US4] Tạo fixture `tools/test/fixtures/bookkeep/` (silver 10 section, 2 bài gold nhận s1–s5 và s6–s10, một section bị cả hai bài nhận, `_index.md` thiếu một dòng) và viết test `tools/test/test_bookkeep.py`
- [x] T035 [US4] Implement lệnh `bookkeep` trong `tools/kb_compile.py`: điền ô gold khi đúng một bài nhận, bỏ qua và báo ô bị hai bài nhận (C11); thêm dòng thiếu vào `_index.md`/`_master-index.md` lấy câu đầu tóm tắt bài (kiểm: T034 phần bookkeep pass)
- [x] T036 [US4] Implement lệnh `changed` trong `tools/kb_compile.py`: `kblib.state.diff` + tra bài nhà qua `GoldArticle.sources`; báo "cần `state --init` lại" khi `StateFile.parser_version` khác (data-model.md `StateFile.parser_version`, contracts/files.md) (kiểm: T034 phần changed pass — lỗi nightly 2026-11-20 "không biết section nào đổi")

**Checkpoint**: cả 4 story chạy độc lập

---

## Phase 7: Polish & cross-cutting

- [x] T037 Đổi `tools/compile_dbx_docs.py` sang `kblib.parse` và sinh `## Liên kết` dòng `[[#cha]] **DETAILS** → [[#con]]` cho mỗi heading con trực tiếp (`Section.children`), `**EXPLAINS**` khi đoạn có link `#anchor` trong cùng trang (FR-024, research.md R7). Chạy vào thư mục tạm, so với `gold/databricks-docs/` hiện có: chỉ khác ở mục `## Liên kết` (kiểm: `kb_audit` 0 link gãy trên bản tạm)
- [x] T038 Sau khi người dùng duyệt diff của T037: kiểm tập tên file mới trùng hệt 174 tên cũ (không mất bài — luật không xoá gold), rồi thay 174 bài `gold/databricks-docs/`, chạy `kb_audit --update-baseline` (C18 giảm 174 — SC-009)
- [x] T039 [P] Viết `tools/test/test_regression.py`: 9 test hồi quy của SC-002, mỗi test gọi lại fixture tương ứng (T008–T010, T021, T029, T034); lỗi "ba bộ tách lệch nhau" có fixture riêng `tools/test/fixtures/three_parsers/` (khối `~~~` chứa heading) và test `kb_audit`, `kb_compile`, `compile_dbx_docs` ra cùng một bộ section id và ghi tên lỗi + ngày báo cáo nightly trong docstring
- [x] T040 Kiểm chứng test (SC-003): lần lượt gỡ từng bản sửa (fence `~~~`, phủ đuôi, gộp URL, hoà `created`) và xác nhận test tương ứng fail rồi pass lại; ghi kết quả vào mục "Kiểm chứng test" cuối tasks.md
- [x] T041 Cập nhật constitution `.specify/memory/constitution.md` (MINOR): "Kiểm bởi — hiện tại" cho từng luật đã có máy kiểm; chuyển sang QUY ƯỚC những luật có kiểm tra và baseline = 0; bỏ Sync Impact Report khi người dùng duyệt
- [x] T042 Thu gọn phần compile / nightly trong `CLAUDE.md`: thay bước tất định bằng lệnh `kb_compile`/`kb_audit --baseline`/`verify_gold`, giữ việc cần phán đoán, thêm dòng trỏ tới constitution và spec (SC-008). Chỉ sửa sau khi người dùng duyệt nội dung đề xuất
- [x] T043 Hook agent: thêm `PostToolUse` (Edit/Write trong `silver/`, `gold/`) chạy `kb_audit --changed <file> --baseline tools/kb_baseline.json` vào `.claude/settings.json`, ban đầu chỉ báo (plan bước 7). Người dùng duyệt trước khi bật
- [x] T044 Chạy toàn bộ quickstart.md §0–§6 trên vault thật; ghi kết quả từng bước vào `specs/001-kb-compile/checks/final.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1) → Foundational (Phase 2) → các story
- US1 (P1) không phụ thuộc story khác
- US2 (P2) phụ thuộc Phase 2; dùng `kblib.silver.read` (T016) cho C6 → làm sau T016
- US3 (P3) phụ thuộc Phase 2 và `kblib.silver.read` (T016)
- US4 (P4) phụ thuộc US1 (`kblib.state`, T015, T019)
- Polish: T037 sau Phase 2; T038 sau T028 + người duyệt; T039–T040 sau mọi story; T041–T043 cần người duyệt

### Trong mỗi story

- Fixture và test viết trước, chạy fail, rồi mới implement
- Thư viện `kblib` trước CLI

### Parallel Opportunities

- T003, T004, T005, T007 song song (khác file); T006 sau T004
- US1: T008–T013 song song; T014, T015 song song; T016 → T017 → T018 → T019
- Sau T016: US2 và US3 làm song song được (file khác nhau: `kb_audit.py` / `verify_gold.py`)

## Parallel Example: User Story 1

```text
T008 fixture nsc4653_tail   T009 fixture versions   T010 fixture empty/new_doc
T011 test_versions.py       T012 test_silver.py     T013 test_compile_cli.py
→ T014 versions.py  ||  T015 state.py
→ T016 silver.py → T017 pending/silver → T018 supersede → T019 state --init → T020 vault compat
```

## Implementation Strategy

### MVP (US1)

1. Phase 1 + Phase 2
2. Phase 3 (US1)
3. **Dừng, kiểm**: quickstart §1–§2; người dùng duyệt `kb_compile pending` và một silver khung sinh thử
4. Dùng ngay cho bronze mới (phiên Claude điền phần TODO)

### Tăng dần

US2 (lint + baseline) → US3 (verify; báo cáo FoDE để viết lại) → US4 (sổ sách) → Polish (databricks-docs liên kết,
CLAUDE.md, hook). Mỗi bước có checkpoint và người duyệt.

## Baseline lúc lập

Lập 2026-12-02 bằng `kb_audit --baseline tools/kb_baseline.json --init-baseline` (270 vi phạm, 268 khoá):

| Luật | Khoá | Ghi chú |
| --- | --- | --- |
| C4 | 1 | `bronze/Kỹ sư IT ngoài 40 tuổi giảm lương để bám nghề.md` (0 byte) |
| C6 | 5 | GORIC-2968, GORIC-3378, GORIC-3687, NSC-4653, data-engineering-with-databricks (research R2) |
| C7 | 1 | `doc_type: design` |
| C8 | 63 | 62 mô tả databricks-docs do script sinh ("… Table columns: … Code: …"), 1 de-learning-resources |
| C15 | 23 | 25 link tương đối (2 trùng đích trong cùng file) — khớp nightly 2026-11-27 |
| C18 | 175 | 174 databricks-docs + `databricks-de-associate-doc-links` |

Check cũ: số đếm trước/sau khi chuyển sang `kblib` giống hệt (T024). Lint toàn vault: 2,3 giây.
Báo động giả đã sửa trong check (không nới luật): C8 đếm "D. J. Patil" thành nhiều câu.

## Kiểm chứng test

2026-12-02, script gỡ từng bản sửa → chạy toàn bộ test → đặt lại (81 test):

| Bản sửa bị gỡ | Test fail | Gồm |
| --- | --- | --- |
| Nhận fence `~~~` (C5) | 3 | test_parse tilde, test_regression 08 ba bộ tách, test_silver skeleton |
| Section cuối phủ tới dòng có chữ cuối (C6) | 11 | test_regression 01 NSC-4653, 09, test_parse, test_bookkeep, test_vault_compat… |
| Gộp hai dạng URL Confluence (C3) | 2 | test_ids, test_regression 05 |
| Hoà `created` thì xét mtime (C3) | 3 | test_versions, test_compile_cli supersede, test_regression 06 |

Đặt lại: 81/81 pass.
