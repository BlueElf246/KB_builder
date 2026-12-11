---
doc_id: sdd-wms-audit-check-final
title: "T018 — kiểm tra cuối trên UAT (2026-11-26)"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-check-final.md"
bronze_sha1: 6710170da919
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/checks/final.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# T018 — kiểm tra cuối trên UAT (2026-11-26)

Kiểm tra cuối (T018): notebook đối soát 20 check 0 không đạt, các bước quickstart và giới hạn dữ liệu UAT. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | T018 — kiểm tra cuối trên UAT (2026-11-26) | L1-2 | — | Nhật ký kiểm cuối T018 gồm notebook đối soát, quickstart và giới hạn dữ liệu. | [[sdd-wms-audit-implementation#Kiểm tra cuối]] |
| s2 | T018 — kiểm tra cuối trên UAT (2026-11-26) > Notebook đối soát (T017) | L3-13 | prose | Notebook đối soát T017 chạy trên UAT (run `339049895362809`) trả `20 check, 0 không đạt hoặc lỗi` (F1–F5, D1–D6, V1–V7, W1). | [[sdd-wms-audit-implementation#Kiểm tra cuối: Notebook đối soát (T017)]] |
| s3 | T018 — kiểm tra cuối trên UAT (2026-11-26) > quickstart.md, mục "Kiểm tra" | L14-24 | table | Bảng 6 bước quickstart: dim, fact, view đạt; SC-004 và SC-006 chưa làm; notebook đối soát đạt. | [[sdd-wms-audit-implementation#Kiểm tra cuối: quickstart.md, mục "Kiểm tra"]] |
| s4 | T018 — kiểm tra cuối trên UAT (2026-11-26) > Giới hạn của dữ liệu UAT | L25-30 | prose | Giới hạn dữ liệu UAT: 18 dòng PO_RECEIPT nguồn A, không có SYSTEM/JOB, không có `rootDoc.no` hay mã kho rỗng. | [[sdd-wms-audit-implementation#Kiểm tra cuối: Giới hạn của dữ liệu UAT]] |
