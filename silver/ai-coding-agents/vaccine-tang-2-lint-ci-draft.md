---
doc_id: vaccine-tang-2-lint-ci-draft
title: "Tầng 2 — lint và CI chặn đi đường vòng (DRAFT)"
bronze: "bronze/sdd-wms-audit-trail/vaccine-tang-2-lint-ci-draft.md"
bronze_sha1: beff34fb4407
source_url: "file:///C:/Users/DatLM11/Documents/poc/docs/tang-2-lint-ci.draft.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-27
---

# Tầng 2 — lint và CI chặn đi đường vòng (DRAFT)

Draft thiết kế tầng 2 (static analysis) cho repo vaccine_dataplatform: 11 luật lint L01–L11 gắn với constitution 1.1.0, số vi phạm hiện có đếm bằng grep, cơ chế ratchet theo baseline, công cụ (script stdlib, ruff nhóm F, gitleaks), ba chỗ chạy (Jenkins, pre-commit, hook agent), ranh giới với tầng 3, lộ trình và câu hỏi. Viết 2026-11-27, chưa duyệt.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Tầng 2 — lint và CI chặn đi đường vòng (DRAFT) | L1-16 | table, prose | Trạng thái, số đo bằng `grep` gần đúng; mục tiêu tầng 2 chặn đường vòng quanh hàm tầng 1; 3 nguyên tắc: ratchet theo baseline, thông báo lỗi chỉ cách sửa, chạy nhanh không cần Databricks. | [[vaccine-tang-2-lint-ci#Mục tiêu và nguyên tắc]] |
| s2 | 1. Hiện trạng | L17-25 | table | CI chỉ Checkout → `bundle validate` → `bundle deploy`; không cấu hình lint; `unit_test/`, `automation_tests/` không được CI gọi; Python 3.11 với `pyspark` trong `.venv`. | [[vaccine-tang-2-lint-ci#1. Hiện trạng CI]] |
| s3 | 2. Bộ luật lint | L26-46 | table, prose | Bảng L01–L11 (catalog cứng, đọc sai tầng, `<=` toDate, `datetime.now()`, gọi `upsert` trực tiếp, join dim, F811 che tên import, secret, `run_as`/`is_paused`, `reset.allowed`, YAML config) với luật, phạm vi, số hiện có, mức chặn; phần bỏ ngoài tầng 2 (DDL, C2 `config_table`, C11). | [[vaccine-tang-2-lint-ci#2. Bộ luật lint]] |
| s4 | 2. Bộ luật lint > Thông báo lỗi mẫu | L47-55 | code:text | Mẫu thông báo L03: file:dòng, mã luật, câu luật `[fromDate, toDate)`, cách sửa bằng `filter_window`, cách ghi ngoại lệ `# noqa: L03 <lý do>` kèm spec. | [[vaccine-tang-2-lint-ci#Thông báo lỗi mẫu]] |
| s5 | 3. Công cụ | L56-79 | table, code:toml, prose | `tools/constitution_lint.py` (stdlib, regex + ast) cho luật riêng; `ruff` nhóm F (F811, F821); `gitleaks` hoặc regex cho secret; baseline JSON; `ruff.toml` với builtins `spark`, `dbutils`…, ignore F401/F403/F405; `noqa` phải có lý do. | [[vaccine-tang-2-lint-ci#3. Công cụ lint]] |
| s6 | 4. Ba chỗ chạy cùng một bộ luật | L80-106 | table, code:groovy, prose | Jenkins stage `Lint` trước `Validate Bundle`, pre-commit, hook `PostToolUse` cho Claude Code / Kiro; hook agent có lợi nhất; mã stage Jenkins cài `ruff` + `pyyaml` rồi chạy hai lệnh. | [[vaccine-tang-2-lint-ci#4. Ba chỗ chạy]] |
| s7 | 5. Ranh giới với tầng 3 | L107-117 | table | Job `VAC_CONSTITUTION_CHECK.yml` hằng ngày trên UAT cho kiểm tra cần Databricks: C2 `config_table`, C9 trùng `primary_checksum`, C10 khóa dim, C11 chạy lại. | [[vaccine-tang-2-lint-ci#5. Ranh giới với tầng 3]] |
| s8 | 6. Lộ trình | L118-131 | table, prose | 7 bước: script + baseline, sửa token và `run_as` uat, stage Lint chỉ báo 1 tuần, chặn thật, hook agent, bật L05/L06 khi có tầng 1, constitution "Kiểm bởi" và chuyển MỤC TIÊU → QUY ƯỚC; số đo theo dõi. | [[vaccine-tang-2-lint-ci#6. Lộ trình tầng 2]] |
| s9 | 7. Câu hỏi cho người duyệt | L132-138 | prose | 4 câu hỏi: Jenkins agent có Python/pip/Docker, lint chặn target nào, `automation_tests/` thuộc L01 không, có cho `# noqa` không. | [[vaccine-tang-2-lint-ci#7. Câu hỏi cho người duyệt]] |
