---
doc_id: vaccine-tang-3-verification-draft
title: "Tầng 3 — verification trên dữ liệu thật (DRAFT)"
bronze: "bronze/sdd-wms-audit-trail/vaccine-tang-3-verification-draft.md"
bronze_sha1: c39525f7cb5a
source_url: "file:///C:/Users/DatLM11/Documents/poc/docs/tang-3-verification.draft.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-27
---

# Tầng 3 — verification trên dữ liệu thật (DRAFT)

Draft thiết kế tầng 3 (verification) cho repo vaccine_dataplatform: đóng gói notebook đối soát 20 check của use-case `wms_audit` thành ba loại check (contract theo feature, constitution K01–K09 cho mọi bảng, so trước / sau cho MR), check theo tính chất (chạy lại, ghép cửa sổ, cửa sổ rỗng), hạ tầng, việc để cho người, cách nối vào vòng lặp, lộ trình và câu hỏi. Viết 2026-11-27, chưa duyệt.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Tầng 3 — verification trên dữ liệu thật (DRAFT) | L1-8 | table | Trạng thái draft, đi kèm constitution 1.1.0 và draft tầng 1, tầng 2, ngày 2026-11-27. | [[vaccine-tang-3-verification#Thông tin draft]] |
| s2 | Tầng 3 làm gì | L9-23 | prose | Tầng 3 chạy thật rồi kiểm kết quả; ba việc tầng 1–2 không làm được (bất biến trên bảng thật, thứ ngoài repo như `config_table`, dim mã rỗng, cấu hình đã deploy; bằng chứng cho review); không sửa gì, check fail đưa vào vòng lặp. | [[vaccine-tang-3-verification#Tầng 3 làm gì]] |
| s3 | 1. Đã có gì (use-case `001-wms-audit-trail`) | L24-35 | table, prose | Đã có: bất biến F/D/V trong contract, notebook đối soát 20 check, F6 chạy lại tay, so UAT/prod, kiểm SCD2, mỗi thứ kèm giới hạn; 20 check đã bắt bug dim 60 dòng và nhân dòng do mã kho rỗng. | [[vaccine-tang-3-verification#1. Đã có gì]] |
| s4 | 2. Ba loại check | L36-43 | table | Bảng ba loại check A contract, B constitution, C so trước / sau: nguồn, phạm vi, khi chạy. | [[vaccine-tang-3-verification#2. Ba loại check]] |
| s5 | 2. Ba loại check > 2.A Contract: chuyển từ markdown sang file check | L44-74 | code:yaml, prose | Mẫu `checks/fact_wms_audit_log.yml` (F1, F3, V6 với `sql`, `expect`, `rule`); `.md` cho người đọc, `.yml` cho máy, tầng 2 kiểm khớp mã; thêm task viết file check vào `/speckit-tasks`. | [[vaccine-tang-3-verification#2.A Check contract]] |
| s6 | 2. Ba loại check > 2.B Constitution: check chung cho mọi bảng | L75-93 | table, prose | Bảng K01–K09 sinh từ `config_table` và `information_schema` (task `load_table` có config, trùng `table_name`, cột kỹ thuật, trùng `primary_checksum`, khóa dim qua `dim_keys.yml`, `etl_date` không vượt giờ VN, `reset.allowed`, `run_as` service principal, chạy lại); K01/K07/K08 kiểm trạng thái đã deploy; ngoại lệ ở `exceptions.yml`. | [[vaccine-tang-3-verification#2.B Check constitution]] |
| s7 | 2. Ba loại check > 2.C So trước / sau cho MR | L94-103 | prose | 3 bước: chạy notebook mới vào bảng bóng `<table>__mr<id>`, so theo checksum (dùng lại `test_compare_uat_n_prod.py` với `setup_catalog()`), đưa số dòng cũ/mới/đổi + 100 dòng mẫu vào mô tả MR. | [[vaccine-tang-3-verification#2.C So trước sau cho MR]] |
| s8 | 3. Chạy lại cho cùng kết quả (C11) và tính chất của khoảng ngày (C5) | L104-115 | table, prose | Ba check theo tính chất: chạy lại (so `count` + `sum(hash(record_checksum))`), ghép cửa sổ `[d1,d2)+[d2,d3)` so với `[d1,d3)` bắt lỗi biên `<=`, cửa sổ rỗng; chạy trên bảng bóng, chọn một số bảng mỗi tuần. | [[vaccine-tang-3-verification#3. Chạy lại và ghép cửa sổ]] |
| s9 | 4. Hạ tầng | L116-129 | table, prose | Thư mục `verification/` (runner, K01–K09, rerun, `dim_keys.yml`, `exceptions.yml`), bảng `vac_dw.verification_result`, job `VAC_VERIFICATION.yml`, báo FChat, lệnh `tools/verify.py` cho agent; loại A KHÔNG ĐẠT dừng job, loại B chỉ báo theo baseline. | [[vaccine-tang-3-verification#4. Hạ tầng verification]] |
| s10 | 5. Phải để cho người | L130-139 | table, prose | Việc máy chưa làm: so MongoDB (SC-004, chưa có quyền), so màn hình WMS (SC-006), nhánh dữ liệu UAT không có (V5); gợi ý sinh dữ liệu giả đủ nhánh rồi chạy cùng file check. | [[vaccine-tang-3-verification#5. Phải để cho người]] |
| s11 | 6. Nối vào vòng lặp | L140-154 | table, prose | Phân loại check fail riêng feature / cả repo; 4 bug use-case (dim 60 dòng, mã kho rỗng, `to_date`, bảng 37 cột) với check bắt được và nơi sửa; quy tắc chuyển check xuống tầng rẻ hơn, ghi "Kiểm bởi: Kxx". | [[vaccine-tang-3-verification#6. Nối vào vòng lặp]] |
| s12 | 7. Lộ trình | L155-166 | table | 7 bước: runner `.yml` + chuyển 20 check, K03/K04/K05 baseline, `tools/verify.py` + `CLAUDE.md`, job hằng ngày + FChat, chạy lại / ghép cửa sổ cho `fact_wms_audit_log`, K01/K02/K07/K08 qua API, constitution "Kiểm bởi". | [[vaccine-tang-3-verification#7. Lộ trình tầng 3]] |
| s13 | 8. Câu hỏi cho người duyệt | L167-174 | prose | 5 câu hỏi: schema cho kết quả và bảng bóng ("Chưa quy định" #7), có chạy check loại B trên prod, fail có dừng job prod, cluster và ngân sách compute, kênh FChat. | [[vaccine-tang-3-verification#8. Câu hỏi cho người duyệt]] |
