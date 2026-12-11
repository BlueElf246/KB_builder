---
topic: ai-coding-agents
sources: [vaccine-tang-2-lint-ci-draft#s1-s9]
updated: 2026-11-27
---

# Tầng 2 cho vaccine_dataplatform: lint và CI (draft)

Draft thiết kế tầng 2 (static analysis) cho repo vaccine_dataplatform: 11 luật lint L01–L11 gắn với constitution 1.1.0, kèm số vi phạm đang có (đếm bằng grep, gần đúng). Draft chọn cách ratchet theo baseline: CI chỉ fail khi có vi phạm mới. Công cụ là một script Python stdlib, `ruff` nhóm F và `gitleaks`, cùng bộ luật chạy ở ba chỗ: Jenkins, pre-commit và hook của agent. Draft cũng vạch ranh giới với tầng 3, lộ trình 7 bước và 4 câu hỏi cho người duyệt. Trạng thái: draft, chưa duyệt (2026-11-27).

## Mục tiêu và nguyên tắc   ^[vaccine-tang-2-lint-ci-draft#s1]

| Mục | Nội dung |
| --- | --- |
| Trạng thái | Draft, chưa duyệt |
| Đi kèm | `.specify/memory/constitution.md` 1.1.0, `docs/tang-1-codebase.draft.md` |
| Ngày | 2026-11-27 |
| Số đo | Đếm bằng `grep` trên working tree nhánh `feature/ssd-constitution` (bỏ dòng comment `#`), nên chỉ gần đúng |

**Mục tiêu tầng 2:** máy đọc code và chặn vi phạm trước khi deploy, lần nào cũng cho cùng kết quả. Tầng 1 đưa ra đường đúng (`save_table`, `get_window`, `join_dim`…). Tầng 2 bắt những chỗ đi vòng qua đường đó.

Nguyên tắc:
- **Ratchet, không big-bang.** Vi phạm cũ ghi vào baseline; CI chỉ fail khi có vi phạm *mới*. Baseline chỉ được giảm.
- **Thông báo lỗi chỉ thẳng cách sửa:** mã luật, file:dòng, câu luật, hàm tầng 1 cần dùng. Agent đọc thông báo là sửa được, không cần đọc constitution.
- **Nhanh và không cần Databricks:** chạy trên Jenkins agent bằng Python stdlib, dưới 10 giây. Kiểm tra nào cần dữ liệu thật thì sang tầng 3.

## 1. Hiện trạng CI   ^[vaccine-tang-2-lint-ci-draft#s2]

| Hạng mục | Hiện trạng |
| --- | --- |
| CI | `Jenkinsfile`: Checkout → `bundle validate` → `bundle deploy`. Không lint, không test |
| Lint, format | Không có cấu hình |
| Test | `unit_test/`, `automation_tests/` có nhưng CI không gọi |
| Python local | 3.11, `.venv` có `pyspark` (databricks-connect) |

## 2. Bộ luật lint   ^[vaccine-tang-2-lint-ci-draft#s3]

| Mã | Luật | Bắt gì | Phạm vi | Hiện có | Mức |
| --- | --- | --- | --- | --- | --- |
| L01 | C1 | Chuỗi `frt_(prod\|uat\|ci)_dataplatform_catalog` | `transform/`, `ingest/`, `serving/`, `notification/` | 4 file (1 platinum stream, 1 notification, 2 `serving/data_base`); thêm 33 file ở `automation_tests/`, `unit_test/` (ngoài phạm vi) | Chặn mới |
| L02 | C3 | `vac_lnd.` trong `transform/gold/`; `vac_lnd.` / `vac_stg.` trong `transform/platinum/` | theo thư mục | 1 gold, 4 platinum (đúng danh sách ngoại lệ trong evidence) | Chặn mới |
| L03 | C5 | `<=` so với `toDate` / `to_date` / `end_date` | `transform/` | 15 file | Chặn mới |
| L04 | C8 | `datetime.now()` không có múi giờ; chuỗi `+00:00` | `transform/`, `ingest/`, `serving/` | 46 chỗ `datetime.now()` (nhiều chỗ chỉ đo thời gian chạy); 0 chỗ `+00:00` | Chặn mới |
| L05 | C4, C9 | Gọi trực tiếp `upsert(`, `full_refresh(`, `scd_type_*(` ngoài `common/guardrails.py` | notebook bảng `dim_/fact_/agg_/serv_` | 232 file | **Chỉ bật khi `save_table` có thật** (tầng 1). Chặn file mới; file cũ cảnh báo |
| L06 | C10 | `.join(` với DataFrame đọc từ `dim_*` mà không qua `join_dim` | notebook bảng | chưa đo (cần AST) | Cảnh báo, sau đó chặn mới |
| L07 | — | Biến che tên đã import (`from pyspark... import to_date` rồi `to_date = ...`) | mọi `.py` | 155 file gán `to_date =`; 0 file vừa gán vừa gọi `to_date(` — trừ lần lỗi đã sửa ở `fact_wms_audit_log` | Chặn (ruff `F811`) |
| L08 | C7 | Secret ghi cứng: token, password, connection string | toàn repo | 1 chỗ đã biết `dim_voucher_code_series_map.py:51` | **Chặn tất cả**, không baseline |
| L09 | C7 | Job yml không có `run_as` hiệu lực (ở job hoặc target); lịch chạy không dùng `${var.is_paused}` | `resources/jobs/*.yml`, `databricks.yml` | 6 file không có `run_as`, gồm cả `VAC_WAREHOUSE_WMS_AUDIT.yml` mới tạo; target `uat` không có `run_as` | Chặn mới; hết lỗi khi thêm `run_as` cho target `uat` |
| L10 | C6 | Pipeline có bảng `vac_lnd` từ Kafka mà thiếu `pipelines.reset.allowed = false` | `ingest/streaming/`, `resources/pipelines/` | chưa đo | Chặn mới |
| L11 | C2 | `config/*_config_table_data.yaml`: trùng `table_name`, thiếu `primary_key` / `load_type` | `config/` | gold 1 thiếu `load_type`; platinum 3 thiếu `primary_key`, 2 tên trùng (evidence #4, #5) | Cảnh báo. Từ 1.1.0 YAML không phải nguồn sự thật, nhưng YAML sai vẫn làm script nạp config dừng giữa chừng |

**Bỏ ngoài tầng 2:**
- DDL ngoài `schema_manager/`: C4 1.1.0 đã bỏ yêu cầu này; "Chưa quy định" #8.
- C2 "có dòng trong `config_table`": bảng nằm trên Databricks → tầng 3 (mục 5).
- C11 chạy lại cho cùng kết quả → tầng 3.

### Thông báo lỗi mẫu   ^[vaccine-tang-2-lint-ci-draft#s4]

```
transform/platinum/sales/agg_x.py:58  L03 [C5] so sánh '<=' với toDate.
  Luật: khoảng ngày là [fromDate, toDate) — điều kiện phải là '< toDate'.
  Sửa: dùng filter_window(df, "<cột ngày>", get_window(dbutils)) ở common/guardrails.py.
  Ngoại lệ: thêm '# noqa: L03 <lý do>' và ghi luật bị vượt vào spec (constitution, Thứ tự ưu tiên #2).
```

## 3. Công cụ lint   ^[vaccine-tang-2-lint-ci-draft#s5]

| Phần | Công cụ | Lý do |
| --- | --- | --- |
| L01–L06, L09–L11 | `tools/constitution_lint.py`: một script Python stdlib (regex + `ast`, đọc yml bằng `yaml` nếu có sẵn) | Luật riêng của repo; ruff không cho viết rule tùy biến |
| L07 + lỗi Python chung | `ruff check`, chỉ bật nhóm `F` (pyflakes) | Bắt `F811` (định nghĩa lại tên đã import), `F821` (tên chưa định nghĩa) |
| L08 | `gitleaks` (Docker image) hoặc nhóm regex trong script nếu Jenkins không chạy được Docker | Quét secret chuẩn |
| Baseline | `tools/constitution_baseline.json`: `{rule, file, count}` | Chỉ fail khi `count` của file tăng, hoặc file mới có vi phạm |

Cấu hình ruff cho notebook Databricks (biến có sẵn `spark`, `dbutils`, `display`; file có `# MAGIC`, `%run`):

```toml
# ruff.toml
target-version = "py311"
extend-exclude = [".venv", "backups", "migration"]

[lint]
select = ["F"]
ignore = ["F401", "F403", "F405"]        # import * từ shared_udf đang dùng ở 25 file
builtins = ["spark", "dbutils", "display", "displayHTML", "sc"]
```

Ngoại lệ trong code: `# noqa: L03 <lý do>`. Script từ chối `noqa` không có lý do.

## 4. Ba chỗ chạy   ^[vaccine-tang-2-lint-ci-draft#s6]

| Chỗ | Khi nào | Ai thấy |
| --- | --- | --- |
| Jenkins stage `Lint` | Mỗi build, trước `Validate Bundle` | Fail build, không deploy |
| `pre-commit` (tùy chọn) | Trước mỗi commit local | Người viết |
| Hook của Claude Code / Kiro (`PostToolUse` sau Edit/Write file `.py` / `.yml`) | Ngay sau khi agent sửa file | Agent: đọc thông báo lỗi rồi tự sửa trong cùng phiên |

Hook agent là chỗ có lợi nhất: agent nhận lỗi ngay khi viết, không phải đợi CI.

Stage Jenkins đề xuất:

```groovy
stage('Lint') {
    steps {
        sh """#!/bin/bash
          set -euo pipefail
          python3 -m pip install --quiet ruff==0.8.4 pyyaml
          python3 -m ruff check .
          python3 tools/constitution_lint.py --baseline tools/constitution_baseline.json
        """
    }
}
```

Thêm vào giữa `Checkout` và `Validate Bundle`. Bản pin `ruff` lấy theo bản team chọn.

## 5. Ranh giới với tầng 3   ^[vaccine-tang-2-lint-ci-draft#s7]

Các kiểm tra cần Databricks gom thành một job riêng (`resources/jobs/VAC_CONSTITUTION_CHECK.yml`), chạy hằng ngày trên UAT. Không chạy trong Jenkins.

| Kiểm tra | Luật |
| --- | --- |
| Mỗi task `load_table` trong job yml có dòng trong `config_table` | C2 (1.1.0) |
| Bảng gold / serving không trùng `primary_checksum` | C9 |
| Dim dùng để join có khóa duy nhất, không khóa rỗng | C10 |
| Chạy lại một khoảng ngày, so `record_checksum` trước / sau | C11 |

## 6. Lộ trình tầng 2   ^[vaccine-tang-2-lint-ci-draft#s8]

| Bước | Việc | Xong khi |
| --- | --- | --- |
| 1 | Viết `tools/constitution_lint.py` cho L01–L04, L07–L09, L11 (các luật không phụ thuộc tầng 1) + tạo baseline | Chạy local < 10 giây; baseline khớp số ở mục 2 |
| 2 | Sửa ngay hai lỗi không cần baseline: token ở `dim_voucher_code_series_map.py:51` (L08), `run_as` cho target `uat` (L09) | L08, L09 = 0 |
| 3 | Thêm stage `Lint` vào `Jenkinsfile`, ban đầu `|| true` (chỉ báo) trong 1 tuần | Không có build bị chặn sai |
| 4 | Bỏ `|| true`: chặn thật | Build fail khi có vi phạm mới |
| 5 | Hook agent trong `.claude/settings.json` (và cấu hình tương đương cho Kiro) | Agent sửa file vi phạm thì nhận lỗi ngay |
| 6 | Bật L05, L06 khi tầng 1 có `save_table`, `join_dim` | File mới không gọi `upsert(` trực tiếp |
| 7 | Constitution (MINOR): mỗi luật ghi **"Kiểm bởi: L0x"**; luật có lint + baseline giảm về 0 thì chuyển MỤC TIÊU → QUY ƯỚC | C5, C8 có "Kiểm bởi" |

Số đo theo dõi: tổng baseline theo từng luật (chỉ được giảm), số build bị chặn, số `noqa` có lý do.

## 7. Câu hỏi cho người duyệt   ^[vaccine-tang-2-lint-ci-draft#s9]

1. Jenkins agent `azure-jenkins-agent` có Python 3 và cài được package (`pip`) không? Có chạy được Docker cho `gitleaks` không?
2. Lint fail có chặn deploy cho mọi target, hay chỉ `uat` / `prod`?
3. `automation_tests/` (24 file ghi cứng catalog) có thuộc phạm vi L01 không? Draft đang để ngoài.
4. Có cho phép `# noqa` không, hay mọi ngoại lệ phải nằm trong baseline do tech lead duyệt?

## Liên kết
- [[#1. Hiện trạng CI]] **EXPLAINS** → [[#2. Bộ luật lint]] — CI chưa có lint/test nên cần bộ luật
- [[#Thông báo lỗi mẫu]] **EXAMPLE_OF** → [[#2. Bộ luật lint]] — thông báo của L03
- [[#3. Công cụ lint]] **DETAILS** → [[#2. Bộ luật lint]] — script nào chạy luật nào
- [[#4. Ba chỗ chạy]] **USES** → [[#3. Công cụ lint]] — Jenkins, pre-commit, hook cùng gọi một bộ công cụ
- [[#2. Bộ luật lint]] **CONTRASTS_WITH** → [[#5. Ranh giới với tầng 3]] — kiểm tra đọc code vs kiểm tra cần Databricks
- [[#6. Lộ trình tầng 2]] **SCHEDULES** → [[#4. Ba chỗ chạy]] — stage Lint chỉ báo 1 tuần rồi chặn thật

## Key Takeaways
- Ratchet: vi phạm cũ vào baseline, CI chỉ fail khi vi phạm mới, baseline chỉ được giảm.
- Thông báo lỗi ghi mã luật, câu luật và hàm tầng 1 cần dùng, để agent tự sửa được.
- `ruff` `F811` bắt đúng loại lỗi biến `to_date` che hàm Spark; secret ghi cứng bị chặn ngay, không baseline.
- Hook agent sau mỗi lần sửa file là chỗ có lợi nhất: agent nhận lỗi ngay, không đợi CI.
- Thứ cần Databricks (C2 `config_table`, C9, C10, C11) để cho tầng 3.

## Liên quan
- [[vaccine-tang-1-codebase]] — các hàm tầng 1 mà lint chặn đi vòng (L05, L06)
- [[vaccine-tang-3-verification]] — tầng 3 nhận các kiểm tra cần dữ liệu thật
- [[vaccine-dataplatform-constitution]] — luật C1–C11 và guardrail hiện có (CI chỉ validate + deploy)
- [[trusted-agent-environment]] — tầng static analysis; lint rule thay comment, thông báo lỗi chỉ nguyên nhân gốc

## Nguồn
- [[vaccine-tang-2-lint-ci-draft]] (silver) — `poc/docs/tang-2-lint-ci.draft.md`
