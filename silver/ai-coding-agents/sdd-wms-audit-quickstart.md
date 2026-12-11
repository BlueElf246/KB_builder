---
doc_id: sdd-wms-audit-quickstart
title: "Quickstart: chạy tay notebook trên workspace UAT"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-quickstart.md"
bronze_sha1: 7fcadab8ef0c
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/quickstart.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Quickstart: chạy tay notebook trên workspace UAT

Hướng dẫn chạy tay 3 notebook trên workspace UAT (không bundle deploy) và các bước kiểm tra. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Quickstart: chạy tay notebook trên workspace UAT | L1-4 | prose | Quickstart chạy tay 3 notebook trên workspace UAT, không `bundle deploy` vì deploy ghi đè thư mục chung và job của người khác; không ghi prod. | [[sdd-wms-audit-plan#Quickstart]] |
| s2 | Quickstart: chạy tay notebook trên workspace UAT > Điều kiện trước | L5-21 | prose, code:sql | Điều kiện trước: SQL kiểm view nguồn đọc được, `lc_dw.dim_warehouse` không trùng khóa, cluster có `shared_udf`. | [[sdd-wms-audit-plan#Quickstart: Điều kiện trước]] |
| s3 | Quickstart: chạy tay notebook trên workspace UAT > Chạy | L22-43 | prose, code:text, table | Các bước chạy: `databricks workspace import` từng notebook vào thư mục cá nhân, bảng widget cho dim/fact/view, chạy fact lần hai cho F6. | [[sdd-wms-audit-plan#Quickstart: Chạy]] |
| s4 | Quickstart: chạy tay notebook trên workspace UAT > Kiểm tra | L44-56 | table, prose | Bảng 6 bước kiểm (D1–D6, F1–F6, V1–V7, SC-004 so Mongo, SC-006 so giờ WMS, notebook đối soát); snapshot UAT 18 dòng 2 thao tác. | [[sdd-wms-audit-plan#Quickstart: Kiểm tra]] |
| s5 | Quickstart: chạy tay notebook trên workspace UAT > Nộp kèm merge request | L57-60 | prose | Nộp kèm merge request: số dòng 3 bảng, kết quả F/D/V, so sánh 2 lần chạy. | [[sdd-wms-audit-plan#Quickstart: Nộp kèm merge request]] |
