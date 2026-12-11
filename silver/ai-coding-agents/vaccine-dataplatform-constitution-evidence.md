---
doc_id: vaccine-dataplatform-constitution-evidence
title: "Dẫn chứng cho constitution vaccine_dataplatform"
bronze: "bronze/sdd-wms-audit-trail/vaccine-dataplatform-constitution-evidence.md"
bronze_sha1: 826605dccf71
source_url: "file:///C:/Users/DatLM11/Documents/poc/docs/constitution-evidence.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Dẫn chứng cho constitution vaccine_dataplatform

Dẫn chứng cho constitution: số đo trên code ở commit `e75b6628` cho từng luật, 9 chỗ nghi lỗi, guardrail hiện có, nội dung không đưa vào constitution và phần chưa xem. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Dẫn chứng cho constitution vaccine_dataplatform | L1-9 | prose | Phạm vi dẫn chứng: đi kèm constitution 1.1.0, đo ở commit `e75b6628` bằng mẫu chữ (112 notebook gold, 129 platinum); ghi chú 1.1.0 với ví dụ `stream_agg_vac_shop_daily` không có YAML và DDL trong `schema_manager/`. | [[vaccine-dataplatform-constitution#Dẫn chứng]] |
| s2 | Dẫn chứng cho constitution vaccine_dataplatform > Từng luật | L10-24 | table | Bảng số đo, nguồn, ngoại lệ cho C1–C11, ví dụ: C2 62/123 gold và 38/73 platinum không có YAML; C5 15 file dùng `<=`; C7 token ghi cứng ở `dim_voucher_code_series_map.py:51`; C9/C10 chỉ 1 notebook kiểm trùng, `dim_warehouse` UAT có 15 mã rỗng. | [[vaccine-dataplatform-constitution#Dẫn chứng: Từng luật]] |
| s3 | Dẫn chứng cho constitution vaccine_dataplatform > Chỗ nghi là lỗi, cần người xác nhận | L25-36 | prose | 9 chỗ nghi lỗi cần người xác nhận: log đếm `config_table`, `~is_prod` luôn đúng, `is_prod=1` không ghi, nạp lại YAML ghi đè config, YAML trùng tên, `update_load_type` sai schema, dedup không xác định, xóa-insert SQL Server, `ci`/`uat` chung cluster. | [[vaccine-dataplatform-constitution#Dẫn chứng: Chỗ nghi là lỗi, cần người xác nhận]] |
| s4 | Dẫn chứng cho constitution vaccine_dataplatform > Guardrail hiện có | L37-48 | table | Guardrail hiện có: Jenkins chỉ validate + deploy, không lint/test trong CI, 7 file unit_test không được gọi, `shared_udf` ngoài repo, nhiều task thiếu retry/timeout, DDL ít PK, 630/2.689 commit có chữ fix/bug. | [[vaccine-dataplatform-constitution#Dẫn chứng: Guardrail hiện có]] |
| s5 | Dẫn chứng cho constitution vaccine_dataplatform > Không đưa vào constitution | L49-57 | table | Nội dung không đưa vào constitution và nơi nên đặt (shop 58000, `tenant_code`, cách tách pipeline Kafka, `is_test`). | [[vaccine-dataplatform-constitution#Dẫn chứng: Không đưa vào constitution]] |
| s6 | Dẫn chứng cho constitution vaccine_dataplatform > Chưa xem | L58-61 | prose | Phần chưa xem: thân notebook, `automation_tests/`, `serving/`, Jira, MR, quyền Unity Catalog, `shared_udf` và `config_table` thật. | [[vaccine-dataplatform-constitution#Dẫn chứng: Chưa xem]] |
