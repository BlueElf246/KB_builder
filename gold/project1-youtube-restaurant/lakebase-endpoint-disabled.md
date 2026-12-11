---
topic: project1-youtube-restaurant
sources: [lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s1-s7]
updated: 2026-12-03
---

# Lakebase endpoint bị disabled — kiểm tra và bật lại

Khi Lakebase Postgres của Project 1 báo lỗi endpoint bị disabled (SQLSTATE 08001), kiểm tra trạng thái và bật lại endpoint `primary` bằng nhóm lệnh `databricks postgres` với profile AWS `dbc-66b44822-7fe7`. Hiện tại datle phải tự chạy lệnh bật vì service principal `claude-deploy` chưa có quyền Can Manage trên project.

## Triệu chứng   ^[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s1-s2]

Kết nối tới Lakebase Postgres của Project 1 báo lỗi:

```text
ERROR: The endpoint has been disabled. Enable it using the API and retry.. SQLSTATE: 08001
```

Lỗi xảy ra ngày 2026-12-03 (lần trước: khoảng 17-26/10/2026). Endpoint hoạt động lần cuối ngày 2026-11-09.

## Tài nguyên   ^[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s3]

| mục | giá trị |
| --- | --- |
| Workspace / CLI profile | AWS, `dbc-66b44822-7fe7` (không phải profile Azure `datlm11`) |
| Lakebase project | `my-database` (Postgres 17, owner datle) |
| Branch | `projects/my-database/branches/production` (mặc định, protected) |
| Endpoint | `projects/my-database/branches/production/endpoints/primary`, loại `ENDPOINT_TYPE_READ_WRITE` |
| Host | `ep-still-butterfly-d8fd3r70.database.us-east-2.cloud.databricks.com` (pooler: `ep-still-butterfly-d8fd3r70-pooler...`) |
| Cấu hình | 1 CU (min = max = 1), `suspend_timeout_duration` = 86400s |

Lakebase ở đây là loại Autoscaling, quản lý bằng nhóm lệnh `databricks postgres`. Lệnh `databricks database list-database-instances` trả về danh sách rỗng, không dùng được.

## Bước 1 — Kiểm tra trạng thái   ^[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s4]

```bash
databricks postgres list-endpoints projects/my-database/branches/production -p dbc-66b44822-7fe7 -o json
```

Khi bị tắt, kết quả có `"disabled": true` và `"current_state": "IDLE"`.

## Bước 2 — Bật lại endpoint   ^[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s5]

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

- `update-endpoint` là thao tác chạy lâu: CLI chờ tới khi xong (khoảng 1 phút); thêm `--no-wait` để trả về ngay.
- Chỉ trường trong `update_mask` (ở đây `spec.disabled`) bị đổi; hostname giữ nguyên nên connection string không phải sửa.
- Cách khác không dùng CLI: Lakebase UI > Compute > bật endpoint.

## Bước 3 — Kiểm tra lại   ^[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s6]

Chạy lại lệnh ở Bước 1: thấy `"disabled": false` là xong. `current_state` có thể vẫn là `IDLE` và tự lên `ACTIVE` khi có kết nối.

## Quyền cần có   ^[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03#s7]

Service principal `claude-deploy` (dùng cho các thread Claude trên cloud) gọi `update-endpoint` bị từ chối:

```text
The user is not authorized to make the request, please contact the workspace admin to assign the user ... 'Can Manage' for Database project ...
```

Vì vậy hiện tại datle phải tự chạy Bước 2 trên máy mình. Muốn Claude tự bật lại được: cấp quyền **Can Manage** trên project `my-database` cho `claude-deploy` (Lakebase UI > project > Permissions).

## Liên kết
- [[#Bước 2 — Bật lại endpoint]] **APPLIES_RULE** → [[#Triệu chứng]] — lỗi yêu cầu bật lại endpoint qua API
- [[#Bước 1 — Kiểm tra trạng thái]] **VERIFIES** → [[#Tài nguyên]] — đọc trạng thái endpoint `primary` của branch production
- [[#Bước 2 — Bật lại endpoint]] **PREREQUISITE_OF** → [[#Bước 3 — Kiểm tra lại]] — bật xong mới kiểm tra lại
- [[#Quyền cần có]] **PREREQUISITE_OF** → [[#Bước 2 — Bật lại endpoint]] — cần Can Manage trên project mới gọi được update-endpoint

## Key Takeaways
- Lỗi SQLSTATE 08001 "endpoint has been disabled" nghĩa là endpoint Lakebase bị tắt, không phải lỗi mật khẩu hay mạng.
- Project 1 dùng Lakebase Autoscaling: nhóm lệnh `databricks postgres`, profile AWS `dbc-66b44822-7fe7`.
- Bật lại bằng `update-endpoint` với update mask `spec.disabled` và JSON `disabled:false`; trên PowerShell truyền JSON qua file.
- `claude-deploy` chưa có Can Manage nên datle tự bật.

## Nguồn
- [[lakebase-endpoint-disabled-cach-bat-lai-2026-12-03]] (silver) — Phiên Claude 2026-12-03, workspace Databricks AWS dbc-66b44822-7fe7
