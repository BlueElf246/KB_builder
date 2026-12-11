# Implementation Plan: kb-compile — code hoá lệnh compile của vault

**Branch**: `001-kb-compile` | **Date**: 2026-12-01 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/001-kb-compile/spec.md`

## Summary

Dựng lệnh compile theo ba tầng của constitution 1.1.0:

- **Tầng 1 (`tools/kblib/`):** một thư viện Python stdlib, nguồn duy nhất cho tách section, hash, doc_id, phiên bản
  và đọc/ghi silver. Lệnh `tools/kb_compile.py` dùng thư viện này để sinh khung silver, chuyển bản cũ và điền sổ
  sách gold. Mặc định chỉ chạy thử (dry-run).
- **Tầng 2 (`tools/kb_audit.py`):** thêm luật C4, C6, C7, C8, C15, C18 và baseline chỉ được giảm.
- **Tầng 3 (`tools/verify_gold.py`):** so gold với bronze bằng các "mảnh cứng" (code, bảng, con số, định danh), chỉ đọc.

Phần phán đoán (topic, mô tả, viết bài, liên kết bài viết tay) vẫn do phiên Claude làm. Thăm dò cho thấy bộ tách
chung khớp 224/225 silver hiện có ([research.md](research.md) R1).

## Technical Context

**Language/Version**: Python 3.11 (đã có trên máy), chỉ dùng stdlib, chạy `python -I`

**Primary Dependencies**: không có (R3)

**Storage**: file Markdown trong vault; trạng thái máy ở `silver/_state/<doc_id>.json` (R4); baseline ở
`tools/kb_baseline.json`

**Testing**: `unittest` stdlib + fixture trong `tools/test/fixtures/` (R3)

**Target Platform**: Windows 11, Git Bash / PowerShell; task `kb-nightly-compile` gọi từ phiên Claude

**Project Type**: thư viện + CLI cho một vault Markdown

**Performance Goals**: lint toàn vault < 10 giây (SC-005); `kb_audit` hiện chạy dưới 1 giây

**Constraints**: offline ở tầng 1–2; không sửa bronze ngoài `move_superseded` (C1); mặc định dry-run (R5); không
gọi LLM

**Scale/Scope**: 226 bronze, 225 silver, 242 trang gold (174 `databricks-docs`), 21 serving

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Luật | Thiết kế đáp ứng thế nào | Đạt |
| --- | --- | --- |
| C1 Bronze bất biến | `kblib.versions.move_superseded()` là hàm duy nhất ghi vào `bronze/`; test so sha1 toàn bronze trước/sau | ✅ |
| C2 Hash bỏ CR | `kblib.ids.sha12()` thay 3 bản chép | ✅ |
| C3 Phiên bản mới nhất | `group_versions()`, `pick_latest()`, `source_key()` chuyển từ `kb_audit` | ✅ |
| C4 Bronze rỗng | `kb_compile` từ chối; lint `C4` | ✅ |
| C5 Một cách chia section | `kblib.parse.parse()`; `kb_audit`, `compile_dbx_docs` cùng gọi | ✅ |
| C6 Khoảng dòng phủ kín | khung silver sinh từ `parse()`; lint `C6` | ✅ |
| C7 Giá trị trong danh sách | lint `C7` đọc `_topics.md` và danh sách `doc_type` | ✅ |
| C8 Mô tả bám section | lint `C8` (độ dài, lặp heading); `verify_gold` (mảnh cứng) | ✅ |
| C9 Danh sách bản cũ gọn | `kblib.silver.write_superseded()` | ✅ |
| C10 Phủ đủ, không ngoại lệ | `verify_gold` coverage, không đạt với mọi topic (FR-021) | ✅ |
| C11 Một nhà | giữ check hiện có; `bookkeep` không điền ô bị hai bài nhận | ✅ |
| C12 Không bịa | `verify_gold` "có thể bịa" | ✅ |
| C13 Không trùng | giữ `dup_candidates`; ngoài phạm vi tự gộp | ✅ |
| C14 Cột gold, index | `kb_compile bookkeep` | ✅ |
| C15 Link đúng cấp | giữ check hiện có + lint link Markdown tương đối | ✅ |
| C16 Section đổi thì sửa bài nhà | `silver/_state/*.json` + `kb_compile changed` | ✅ |
| C17 Nightly chỉ sửa an toàn | dry-run mặc định; `--apply` chỉ cho các bước an toàn | ✅ |
| C18 Có `## Liên kết` | lint `C18` + baseline 175; `compile_dbx_docs` sinh `DETAILS` | ✅ |
| Quy trình | spec → plan → tasks → implement theo tầng, người duyệt ở ranh giới pha | ✅ |

Không có vi phạm, nên bỏ trống Complexity Tracking.

**Re-check sau Phase 1**: data-model và contracts không đưa vào phụ thuộc ngoài, không ghi vào bronze ngoài
`move_superseded`, không đổi định dạng bảng silver (hash nằm ở file riêng). Vẫn đạt.

## Project Structure

### Documentation (this feature)

```text
specs/001-kb-compile/
├── spec.md
├── plan.md              # file này
├── research.md          # R1–R7
├── data-model.md        # Doc, Section, SilverIndex, GoldArticle, Finding, Baseline, StateFile
├── quickstart.md        # kịch bản kiểm chứng
├── contracts/
│   ├── kblib-api.md     # hàm công khai của tầng 1
│   ├── cli.md           # lệnh kb_compile, kb_audit, verify_gold
│   └── files.md         # silver/_state/*.json, tools/kb_baseline.json, báo cáo verify
├── checklists/requirements.md
└── tasks.md             # /speckit-tasks
```

### Source Code (vault root)

```text
tools/
├── kblib/                    # TẦNG 1 — mọi tool import từ đây
│   ├── __init__.py
│   ├── ids.py                # sha12, slug, doc_id, source_key
│   ├── parse.py              # parse(text) -> Doc; kinds; section sha1
│   ├── versions.py           # group_versions, pick_latest, move_superseded
│   ├── silver.py             # đọc/ghi silver: front matter, bảng section, superseded, merge giữ mô tả
│   ├── gold.py               # đọc gold: sources, ^[...], heading, ## Liên kết
│   └── state.py              # silver/_state/<doc_id>.json
├── kb_compile.py             # CLI tầng 1: pending | silver | state | changed | bookkeep  (dry-run mặc định)
├── kb_audit.py               # TẦNG 2 — thêm C4, C6, C7, C8, C15-rel, C18 + --baseline / --update-baseline
├── kb_baseline.json          # baseline vi phạm cũ, chỉ được giảm
├── verify_gold.py            # TẦNG 3 — chỉ đọc; ghi reports/verify-gold-<date>.md
├── compile_dbx_docs.py       # đổi sang kblib.parse; sinh ## Liên kết (DETAILS)
└── test/
    ├── fixtures/             # mỗi lỗi thật một fixture nhỏ (bronze + silver + gold mẫu)
    ├── test_parse.py
    ├── test_versions.py
    ├── test_silver.py
    ├── test_audit_rules.py
    ├── test_verify_gold.py
    └── test_regression.py    # 9 lỗi trong SC-002
```

**Structure Decision**: giữ mọi tool trong `tools/` như hiện có; thêm gói `kblib/` làm tầng 1.
`implement_idea/drd_kg_spike/doctree.py` không đổi: đây là spike, bên ngoài phạm vi, và ghi trong research là bộ tách
thứ ba sẽ không dùng nữa cho compile.

## Thứ tự dựng (theo blueprint)

1. **Tầng 1 trước** (US1): `kblib` + `kb_compile pending|silver|state` + test. Xong khi: 224/225 silver khớp
   `parse()`, fixture NSC-4653 không mất L197, chạy hai lần không đổi gì.
2. **Tầng 2** (US2): luật mới trong `kb_audit` + baseline. Xong khi: 0 vi phạm mới trên vault, mỗi fixture lỗi cho
   đúng một vi phạm, toàn bộ < 10 giây.
3. **Tầng 3** (US3): `verify_gold`. Xong khi: bắt được 2 lỗi cài sẵn trong fixture, báo FoDE không đạt kèm danh sách thiếu.
4. **Sổ sách** (US4): `kb_compile bookkeep|changed`. Xong khi khôi phục đúng cột gold / dòng index đã xoá trong fixture.
5. **`compile_dbx_docs`**: dùng `parse()`, sinh `## Liên kết`. Baseline C18 giảm 174.
6. **Thu gọn `CLAUDE.md`**: bước tất định của compile/nightly thay bằng lệnh. Constitution MINOR: cập nhật "Kiểm bởi".
7. **Hook agent** (tầng 2, chỗ chạy có lợi nhất): `PostToolUse` sau Edit/Write file trong `silver/` hoặc `gold/` chạy
   `kb_audit --changed` và trả lỗi cho agent. Dựng **sau** khi baseline ổn định, ban đầu chỉ báo.

## Complexity Tracking

Không có vi phạm constitution cần biện minh.
