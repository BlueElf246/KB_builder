---
title: "Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1)"
source: "Phiên Claude 2026-12-03, workspace Databricks AWS dbc-66b44822-7fe7"
author: "Claude Code"
created: 2026-12-03
description: "Xử lý lỗi 'The endpoint has been disabled. Enable it using the API and retry' (SQLSTATE 08001) của Lakebase Postgres Project 1 bằng Databricks CLI."
tags:
  - "note"
  - "lakebase"
  - "troubleshooting"
---
# Lakebase endpoint bị disabled — cách kiểm tra và bật lại (Project 1)

## Triệu chứng

Kết nối tới Lakebase Postgres của Project 1 báo lỗi:

```text
ERROR: The endpoint has been disabled. Enable it using the API and retry.. SQLSTATE: 08001
```

Lỗi xảy ra ngày 2026-12-03 (lần trước: khoảng 17-26/10/2026). Endpoint hoạt động lần cuối ngày 2026-11-09.

## Tài nguyên liên quan

| mục | giá trị |
| --- | --- |
| Workspace / CLI profile | AWS, `dbc-66b44822-7fe7` (không phải profile Azure `datlm11`) |
| Lakebase project | `my-database` (Postgres 17, owner datle) |
| Branch | `projects/my-database/branches/production` (mặc định, protected) |
| Endpoint | `projects/my-database/branches/production/endpoints/primary`, loại `ENDPOINT_TYPE_READ_WRITE` |
| Host | `ep-still-butterfly-d8fd3r70.database.us-east-2.cloud.databricks.com` (pooler: `ep-still-butterfly-d8fd3r70-pooler...`) |
| Cấu hình | 1 CU (min = max = 1), `suspend_timeout_duration` = 86400s |

Lakebase ở đây là loại Autoscaling, quản lý bằng nhóm lệnh `databricks postgres` (không phải `databricks database list-database-instances`, lệnh này trả về danh sách rỗng).

## Bước 1 — Kiểm tra trạng thái

```bash
databricks postgres list-endpoints projects/my-database/branches/production -p dbc-66b44822-7fe7 -o json
```

Khi bị tắt, kết quả có `"disabled": true` và `"current_state": "IDLE"`.

## Bước 2 — Bật lại endpoint

Trên PowerShell (Windows), truyền JSON trực tiếp dễ mất dấu ngoặc kép, nên ghi JSON ra file trước:

```powershell
'{"spec":{"disabled":false,"endpoint_type":"ENDPOINT_TYPE_READ_WRITE"}}' | Out-File -Encoding ascii enable.json
databricks postgres update-endpoint projects/my-database/branches/production/endpoints/primary spec.disabled --json "@enable.json" -p dbc-66b44822-7fe7
```

Trên bash dùng thẳng JSON:

```bash
databricks postgres update-endpoint projects/my-database/branches/production/endpoints/primary spec.disabled \
  --json '{"spec":{"disabled":false,"endpoint_type":"ENDPOINT_TYPE_READ_WRITE"}}' -p dbc-66b44822-7fe7
```

`update-endpoint` là thao tác chạy lâu: CLI chờ tới khi xong (khoảng 1 phút); `--no-wait` để trả về ngay. Chỉ các trường trong `update_mask` (ở đây `spec.disabled`) bị đổi; hostname giữ nguyên nên connection string không phải sửa.

Cách khác không dùng CLI: Lakebase UI > Compute > bật endpoint.

## Bước 3 — Kiểm tra lại

Chạy lại lệnh ở Bước 1: thấy `"disabled": false` là xong. `current_state` có thể vẫn là `IDLE` và tự lên `ACTIVE` khi có kết nối.

## Quyền cần có

Service principal `claude-deploy` (dùng cho các thread Claude trên cloud) gọi `update-endpoint` bị từ chối:

```text
The user is not authorized to make the request, please contact the workspace admin to assign the user ... 'Can Manage' for Database project ...
```

Vì vậy hiện tại datle phải tự chạy Bước 2 trên máy mình. Muốn Claude tự bật lại được: cấp quyền **Can Manage** trên project `my-database` cho `claude-deploy` (Lakebase UI > project > Permissions).
