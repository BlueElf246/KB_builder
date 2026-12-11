---
topic: ai-coding-agents
sources: [vaccine-tang-3-verification-draft#s1-s13]
updated: 2026-11-27
---

# Tầng 3 cho vaccine_dataplatform: verification trên dữ liệu thật (draft)

Draft thiết kế tầng 3 (verification) cho repo vaccine_dataplatform: chạy thật trên UAT rồi kiểm kết quả, đóng gói notebook đối soát 20 check của use-case `wms_audit` thành ba loại check: contract theo feature, constitution K01–K09 cho mọi bảng, và so trước / sau cho MR. Draft thêm các check theo tính chất (chạy lại, ghép cửa sổ, cửa sổ rỗng), hạ tầng (thư mục `verification/`, bảng kết quả, job hằng ngày, lệnh cho agent), các việc vẫn để cho người, cách nối vào vòng lặp, lộ trình 7 bước và 5 câu hỏi. Trạng thái: draft, chưa duyệt (2026-11-27).

## Thông tin draft   ^[vaccine-tang-3-verification-draft#s1]

| Mục | Nội dung |
| --- | --- |
| Trạng thái | Draft, chưa duyệt |
| Đi kèm | `.specify/memory/constitution.md` 1.1.0, `docs/tang-1-codebase.draft.md`, `docs/tang-2-lint-ci.draft.md` |
| Ngày | 2026-11-27 |

## Tầng 3 làm gì   ^[vaccine-tang-3-verification-draft#s2]

Tầng 1 và tầng 2 chỉ đọc code. Code đúng chưa chắc **dữ liệu** đã đúng, nên tầng 3 chạy thật rồi kiểm kết quả.

Ba việc tầng 1 và 2 không làm được:

1. **Kiểm bất biến trên bảng thật:** không trùng khóa, đủ dòng so với nguồn, giờ đúng +7, chạy lại cho cùng kết quả.
2. **Kiểm thứ nằm ngoài repo:**
   - `config_table` (C2 từ 1.1.0);
   - dim có khóa rỗng (15 mã kho rỗng ở `lc_dw.dim_warehouse`);
   - cấu hình job và pipeline đã deploy.
3. **Tạo bằng chứng để review:** người review xem bảng kết quả check, không phải đọc lại từng dòng code.

Tầng 3 **không** sửa gì. Check fail thì đưa vào vòng lặp (mục 6), để quyết định sửa ở spec, ở tầng 1 hay ở tầng 2.

## 1. Đã có gì   ^[vaccine-tang-3-verification-draft#s3]

| Có | Ở đâu | Giới hạn |
| --- | --- | --- |
| Bất biến viết trong contract: F1–F6, D1–D6, V1–V7 | `specs/001-wms-audit-trail/contracts/*.md` | Viết dạng bảng markdown; SQL chép tay sang notebook |
| Notebook đối soát: 20 check, kết quả ĐẠT / KHÔNG ĐẠT / ĐO / LỖI | `unit_test/gold/reconcile_wms_audit_log.py` | Chỉ cho một feature; chạy tay; đặt trong `unit_test/` dù không phải unit test |
| F6 chạy lại: so `count(*)` và `sum(hash(record_checksum))` trước / sau | cùng notebook, ghi kết quả vào `checks/final.md` | Chạy tay hai lần, so bằng mắt |
| So UAT với prod theo `primary_checksum` | `automation_tests/test_compare_uat_prod/` | Ghi cứng catalog, chạy tay |
| Kiểm SCD2 | `automation_tests/test_scd2/` | Không nằm trong job nào |

→ Use-case đã chứng minh cách làm có ích: 20 check bắt được bug dim 60 dòng và bug nhân dòng do mã kho rỗng. Tầng 3 là **đóng gói cách làm này** để dùng cho mọi bảng, chạy tự động.

## 2. Ba loại check   ^[vaccine-tang-3-verification-draft#s4]

| Loại | Nguồn | Phạm vi | Khi chạy |
| --- | --- | --- | --- |
| **A. Contract** | Bất biến trong `contracts/` của spec | Riêng một bảng / feature | Sau mỗi lần nạp bảng đó, và khi review MR |
| **B. Constitution** | Luật C1–C11 | Mọi bảng trong `config_table` | Hằng ngày trên UAT |
| **C. So trước / sau** | Bảng hiện tại so với bản chạy từ code mới | Bảng bị MR sửa | Khi review MR |

### 2.A Check contract   ^[vaccine-tang-3-verification-draft#s5]

Mỗi contract đi kèm một file check, cùng tên:

```yaml
# specs/001-wms-audit-trail/checks/fact_wms_audit_log.yml
table: vac_dw.fact_wms_audit_log
params: [fromDate, toDate, sourceTable]
checks:
  - id: F1
    desc: Trùng audit_id
    sql: SELECT count(*) - count(DISTINCT audit_id) FROM {table}
    expect: 0
    rule: C9
  - id: F3
    desc: occurred_at khác occurredAt + 7 giờ
    sql: >
      SELECT count(*) FROM {table} f JOIN {src_window} s ON f.audit_id = s._id
      WHERE f.occurred_at <> s.occurredAt + INTERVAL 7 HOURS
    expect: 0
    rule: C8
  - id: V6
    desc: Tỷ lệ mã kho không khớp dim_warehouse (%)
    sql: ...
    expect: null        # chỉ đo
```

- `contracts/*.md` vẫn là nơi người đọc. File `.yml` là nơi máy chạy. Tầng 2 có thể kiểm mỗi mã check trong `.md` đều có trong `.yml`.
- Đánh dấu `rule:` để biết check nào đang kiểm luật nào của constitution.
- Speckit: thêm vào `/speckit-tasks` một task "viết file check cho mỗi contract".

### 2.B Check constitution   ^[vaccine-tang-3-verification-draft#s6]

Sinh tự động từ `config_table` (C2) và `information_schema`; không phải viết tay theo từng bảng.

| Mã | Luật | Check | Kỳ vọng |
| --- | --- | --- | --- |
| K01 | C2 | Mỗi task gọi `load_table` trong job đã deploy có dòng tương ứng trong `config_table` | 0 thiếu |
| K02 | C2 | `config_table` không trùng `table_name` (evidence #5: `collect()[0]` lấy dòng tùy thứ tự) | 0 trùng |
| K03 | C4 | Bảng gold / serving có đủ `primary_checksum`, `record_checksum`, `etl_date`, `etl_by`, và không NULL | 0 thiếu |
| K04 | C9 | `count(*) - count(DISTINCT primary_checksum)` trên mọi bảng trong `config_table` | 0 |
| K05 | C10 | Dim join: khóa không trùng, không rỗng. Danh sách dim + khóa ghi trong `verification/dim_keys.yml` (bắt đầu với `lc_dw.dim_warehouse.warehouse_code`) | 0 |
| K06 | C8 | `max(etl_date)` không vượt giờ VN hiện tại; cột ngày nghiệp vụ không vượt `today_vn()` | 0 |
| K07 | C6 | Pipeline có bảng `vac_lnd` từ Kafka: cấu hình đã deploy có `pipelines.reset.allowed = false` (đọc qua API pipeline) | 0 sai |
| K08 | C7 | Job đã deploy chạy bằng service principal, không phải user (đọc `run_as` qua API job) | 0 sai |
| K09 | C11 | Chạy lại (mục 3) | Bằng nhau |

- K01, K07, K08 kiểm **trạng thái đã deploy**. Tầng 2 chỉ kiểm được file yml, còn tầng 3 bắt thêm được những chỗ sửa tay trên workspace.
- Bảng có ngoại lệ đã duyệt (constitution "Thứ tự ưu tiên" #2) ghi trong `verification/exceptions.yml`, kèm luật bị vượt, lý do, người duyệt và spec.

### 2.C So trước sau cho MR   ^[vaccine-tang-3-verification-draft#s7]

Cho MR có sửa notebook bảng:

1. Chạy notebook mới trên UAT, ghi vào bảng bóng `<table>__mr<id>`. Không ghi đè bảng thật.
2. So với bảng hiện tại theo `primary_checksum` / `record_checksum`. Dùng lại cách làm của `test_compare_uat_n_prod.py`, nhưng lấy catalog bằng `setup_catalog()` (C1).
3. Kết quả gồm số dòng chỉ có ở bên cũ, chỉ có ở bên mới, và số dòng đổi giá trị, kèm 100 dòng mẫu. Bảng này đi vào mô tả MR.

Người review đọc diff dữ liệu thay vì đoán tác động từ diff code.

## 3. Chạy lại và ghép cửa sổ   ^[vaccine-tang-3-verification-draft#s8]

| Check | Cách làm | Bắt lỗi gì |
| --- | --- | --- |
| **Chạy lại** | Chụp `count(*)`, `sum(hash(record_checksum))` → chạy lại cùng `[from, to)` → chụp lại | Ghi chồng, nhân dòng, phụ thuộc thời điểm chạy |
| **Ghép cửa sổ** | Nạp `[d1, d2)` rồi `[d2, d3)` vào bảng bóng A; nạp `[d1, d3)` vào bảng bóng B; so A với B | Lỗi biên `<=` (C5): dòng ở `d2` bị nạp hai lần hoặc bị mất |
| **Cửa sổ rỗng** | Nạp một khoảng không có dữ liệu | Notebook phải kết thúc thành công, không ghi |

Ba check này là kiểm tra theo tính chất (property-based testing): không cần biết kết quả đúng là bao nhiêu dòng, chỉ cần các lần chạy khớp nhau. Vì vậy dùng được cho mọi bảng incremental, kể cả khi UAT có ít dữ liệu.

Hai check đầu chạy trên **bảng bóng**, không động vào bảng thật; mỗi tuần chọn một số bảng để chạy, vì tốn compute.

## 4. Hạ tầng verification   ^[vaccine-tang-3-verification-draft#s9]

| Phần | Đề xuất |
| --- | --- |
| Thư mục | `verification/`: `run_checks.py` (runner chung, viết lại từ vòng lặp của notebook đối soát), `constitution_checks.py` (K01–K09), `rerun.py` (mục 3), `dim_keys.yml`, `exceptions.yml`. Chuyển `reconcile_wms_audit_log.py` ra khỏi `unit_test/` |
| Kết quả | Bảng `vac_dw.verification_result`: `run_id, check_id, rule, table, window, value, expected, status, run_at` |
| Job | `resources/jobs/VAC_VERIFICATION.yml`: chạy B hằng ngày sau các job nạp; A chạy như task cuối trong job của từng feature |
| Báo lỗi | `common/send_fchat_message.py` gửi tóm tắt khi có check KHÔNG ĐẠT |
| Agent | Một lệnh duy nhất `python tools/verify.py --table <t> --from <d> --to <d>` (gọi `databricks jobs submit` trên cluster dev). Agent dùng đúng lệnh này mỗi lần, đọc kết quả rồi ghi vào `specs/<NNN>/checks/` |

**Check fail có chặn không:**
- Loại A (bảng của feature): KHÔNG ĐẠT → task fail → job dừng trước khi bảng serving phía sau đọc dữ liệu sai.
- Loại B: chỉ báo, không chặn. Bảng cũ có nhiều vi phạm cũ, nên ghi số lượng vào baseline như tầng 2 và chỉ cảnh báo khi số tăng.

## 5. Phải để cho người   ^[vaccine-tang-3-verification-draft#s10]

| Việc | Vì sao máy chưa làm được | Ví dụ |
| --- | --- | --- |
| So với hệ thống nguồn không có quyền đọc | Chưa có quyền MongoDB | SC-004 `wms_audit_log` |
| So với màn hình nghiệp vụ | Cần người nhìn WMS | SC-006, chứng từ `N0025251126001` |
| Nhánh dữ liệu UAT không có | UAT chỉ 18 dòng, 1 luồng, không có SYSTEM/JOB, không có mã rỗng | V5 "đạt nhưng chưa thực sự được kiểm" |

Gợi ý cho dòng cuối: sinh dữ liệu giả có đủ các nhánh (NULL, rỗng, SYSTEM/JOB, trùng khóa) vào schema test, rồi chạy cùng file check. Check vẫn giữ nguyên, chỉ đổi dữ liệu đầu vào.

## 6. Nối vào vòng lặp   ^[vaccine-tang-3-verification-draft#s11]

Mỗi check KHÔNG ĐẠT đi qua câu hỏi: **lỗi của riêng feature hay của cả repo?**

| Bug thật của use-case | Check tầng 3 bắt được | Sửa ở đâu |
| --- | --- | --- |
| Dim 60 dòng, spec ghi 61 | D2 | Riêng feature → sửa spec SC-003, contract D2 |
| 15 mã kho rỗng làm nhân dòng view | W1 → K05 | Cả repo → tầng 1 `join_dim`; constitution C10 ghi "Kiểm bởi: K05" |
| Biến `to_date` che hàm Spark | Lần chạy đầu bị `TypeError` | Cả repo → tầng 2 L07 (ruff `F811`); tầng 1 `get_window` bỏ hẳn biến này |
| Bảng fact cũ 37 cột còn sót | So schema thật với `data-model.md` (thêm vào loại A) | Cần phán đoán → "Chưa quy định" #8 |

Quy tắc:
- Check tầng 3 bắt lỗi cả repo mà **tầng 1 hoặc 2 bắt được rẻ hơn**: chuyển xuống tầng đó, giữ check tầng 3 làm lưới an toàn.
- Check chỉ tầng 3 làm được: ghi vào constitution "Kiểm bởi: Kxx".

## 7. Lộ trình tầng 3   ^[vaccine-tang-3-verification-draft#s12]

| Bước | Việc | Xong khi |
| --- | --- | --- |
| 1 | `verification/run_checks.py` đọc file `.yml`; chuyển 20 check của `wms_audit` sang `.yml` | Chạy ra cùng kết quả 20 check, 0 không đạt như `checks/final.md` |
| 2 | K03, K04, K05 (chỉ đọc, chạy nhanh) cho mọi bảng trong `config_table` UAT | Có baseline số vi phạm từng bảng |
| 3 | `tools/verify.py` cho agent + mục "Chạy verification" trong `CLAUDE.md` | Agent tự chạy và ghi `checks/*.md` |
| 4 | Job `VAC_VERIFICATION` hằng ngày + báo FChat | Cảnh báo đầu tiên đến kênh |
| 5 | Chạy lại + ghép cửa sổ (mục 3) trên bảng bóng, cho `fact_wms_audit_log` trước | C11 có bằng chứng tự động |
| 6 | K01, K02, K07, K08 (đọc API job / pipeline) | Trạng thái deploy khớp constitution |
| 7 | Constitution (MINOR): C9, C10, C11 ghi "Kiểm bởi: K04 / K05 / K09"; khi baseline về 0 thì chuyển MỤC TIÊU → QUY ƯỚC | |

## 8. Câu hỏi cho người duyệt   ^[vaccine-tang-3-verification-draft#s13]

1. Bảng kết quả và bảng bóng ghi vào schema nào? Chạm "Chưa quy định" #7 (agent được ghi schema nào).
2. Check loại B có được chạy trên **prod** (chỉ đọc) không? `CLAUDE.md` hiện chỉ cho đọc prod khi được yêu cầu.
3. Check loại A KHÔNG ĐẠT có được dừng job prod không, hay chỉ báo?
4. Cluster nào chạy verification, và ngân sách compute cho check chạy lại / ghép cửa sổ hằng tuần?
5. Kênh FChat nào nhận cảnh báo?

## Liên kết
- [[#1. Đã có gì]] **PREREQUISITE_OF** → [[#2. Ba loại check]] — đóng gói notebook đối soát đã có
- [[#2.A Check contract]] **DETAILS** → [[#2. Ba loại check]] — loại A
- [[#2.B Check constitution]] **DETAILS** → [[#2. Ba loại check]] — loại B
- [[#2.C So trước sau cho MR]] **DETAILS** → [[#2. Ba loại check]] — loại C
- [[#3. Chạy lại và ghép cửa sổ]] **DETAILS** → [[#2.B Check constitution]] — cách làm K09 (C11) và kiểm biên C5
- [[#4. Hạ tầng verification]] **SCHEDULES** → [[#2. Ba loại check]] — job hằng ngày, task cuối của job feature
- [[#5. Phải để cho người]] **CONTRASTS_WITH** → [[#2. Ba loại check]] — việc máy chưa làm được
- [[#6. Nối vào vòng lặp]] **CONSUMES** → [[#4. Hạ tầng verification]] — đọc check KHÔNG ĐẠT để quyết định sửa ở đâu
- [[#7. Lộ trình tầng 3]] **SCHEDULES** → [[#4. Hạ tầng verification]] — 7 bước dựng hạ tầng

## Key Takeaways
- Tầng 3 kiểm dữ liệu thật và trạng thái đã deploy, thứ mà tầng 1–2 (đọc code) không thấy được; nó không sửa gì.
- Loại A (contract) chặn job khi KHÔNG ĐẠT; loại B (constitution) chỉ cảnh báo theo baseline; loại C cho người review xem diff dữ liệu.
- Check theo tính chất (chạy lại, ghép cửa sổ) không cần biết đáp số, nên dùng được cả khi UAT ít dữ liệu.
- Check tầng 3 bắt lỗi cả repo mà tầng 1–2 bắt rẻ hơn thì chuyển xuống, giữ tầng 3 làm lưới an toàn; còn lại ghi "Kiểm bởi: Kxx" vào constitution.

## Liên quan
- [[sdd-wms-audit-implementation]] — notebook đối soát 20 check và các bug verification bắt được, là điểm xuất phát
- [[sdd-wms-audit-spec]] — contract F/D/V mà loại A chuyển thành file `.yml`
- [[vaccine-tang-1-codebase]] — C2, C11 tầng 1 không giải được; `join_dim` nhận bug mã kho rỗng
- [[vaccine-tang-2-lint-ci]] — ranh giới: kiểm tra cần Databricks đi sang tầng 3
- [[vaccine-dataplatform-constitution]] — luật C1–C11 mà K01–K09 kiểm
- [[trusted-agent-environment]] — tầng verification: runtime verification, artifact cho review, property-based testing

## Nguồn
- [[vaccine-tang-3-verification-draft]] (silver) — `poc/docs/tang-3-verification.draft.md`
