---
doc_id: lakebase-endpoint-disabled-cach-bat-lai-2026-12-03
title: "Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1)"
bronze: "bronze/Lakebase endpoint disabled - cach bat lai 2026-12-03.md"
bronze_sha1: 86fbea1bd572
source_url: Phiên Claude 2026-12-03, workspace Databricks AWS dbc-66b44822-7fe7
doc_type: note
topic: project1-youtube-restaurant
topics_secondary: [databricks-docs]
language: vi
indexed: 2026-12-03
---

# Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1)

Ghi chép cách xử lý lỗi Lakebase Postgres của Project 1 bị disabled (SQLSTATE 08001): kiểm tra trạng thái và bật lại endpoint `primary` bằng `databricks postgres` với profile `dbc-66b44822-7fe7`. Service principal `claude-deploy` chưa có quyền Can Manage nên datle phải tự chạy lệnh bật.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) | L12-13 | (chỉ có mục con) | Tiêu đề tài liệu, nội dung nằm ở các mục con: triệu chứng, tài nguyên, 3 bước xử lý và quyền cần có. | [[lakebase-endpoint-disabled#Triệu chứng]] |
| s2 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) › Triệu chứng | L14-23 | prose, code:text | Thông báo lỗi 'The endpoint has been disabled. Enable it using the API and retry' SQLSTATE 08001; xảy ra 2026-12-03 (trước đó khoảng 17-26/10/2026), endpoint hoạt động lần cuối 2026-11-09. | [[lakebase-endpoint-disabled#Triệu chứng]] |
| s3 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) › Tài nguyên liên quan | L24-36 | table, prose | Bảng tài nguyên: profile AWS `dbc-66b44822-7fe7`, project `my-database` (Postgres 17), branch `production`, endpoint `primary` READ_WRITE, host `ep-still-butterfly-d8fd3r70`, 1 CU, suspend 86400s; Lakebase loại Autoscaling dùng `databricks postgres`, không phải `databricks database`. | [[lakebase-endpoint-disabled#Tài nguyên]] |
| s4 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) › Bước 1 — Kiểm tra trạng thái | L37-44 | code:bash, prose | Lệnh `databricks postgres list-endpoints` cho branch production; khi bị tắt kết quả có `disabled: true` và `current_state: IDLE`. | [[lakebase-endpoint-disabled#Bước 1 — Kiểm tra trạng thái]] |
| s5 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) › Bước 2 — Bật lại endpoint | L45-64 | prose, code:powershell, code:bash | Lệnh `update-endpoint` với update mask `spec.disabled` và JSON `disabled:false`, bản PowerShell ghi JSON ra file `enable.json` và bản bash; thao tác chờ khoảng 1 phút, hostname giữ nguyên; cách khác là Lakebase UI > Compute. | [[lakebase-endpoint-disabled#Bước 2 — Bật lại endpoint]] |
| s6 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) › Bước 3 — Kiểm tra lại | L65-68 | prose | Chạy lại lệnh bước 1, thấy `disabled: false` là xong; `current_state` có thể vẫn IDLE và tự lên ACTIVE khi có kết nối. | [[lakebase-endpoint-disabled#Bước 3 — Kiểm tra lại]] |
| s7 | Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1) › Quyền cần có | L69-77 | prose, code:text | SP `claude-deploy` bị từ chối khi gọi update-endpoint vì thiếu quyền Can Manage trên Database project; datle tự chạy lệnh, hoặc cấp Can Manage cho `claude-deploy` trên project `my-database`. | [[lakebase-endpoint-disabled#Quyền cần có]] |
