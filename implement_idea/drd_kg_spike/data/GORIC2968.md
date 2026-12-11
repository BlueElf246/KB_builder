---
title: "DRD — Luồng realtime Vaccine - Vaccine Data Product - FPT Retail Workspace"
source: "https://confluence.frt.vn/pages/viewpage.action?pageId=345342509&spaceKey=FDP&title=DRD%2B%E2%80%94%2BLu%E1%BB%93ng%2Brealtime%2BVaccine"
author:
  - "[[cuonghtv]]"
published:
created: 2026-11-18
description:
tags:
  - "clippings"
---
## DRD — Luồng realtime Vaccine

> **tSchema + logic** luồng dữ liệu realtime Vaccine.
> 
> Các bảng **Phần A — Base (dùng chung)** + `vac_serving.stream_agg_vac_shop_daily` phục vụ nhiều báo cáo: **Báo cáo Tím** (Doanh thu theo Vùng — render ảnh + FPT Chat) và **EHO** (view trên agg rồi đẩy Elasticsearch).
> 
> Catalog: `frt_prod_dataplatform_catalog` (PROD) / `frt_uat_dataplatform_catalog` (UAT). Tần suất **< 15 phút/lần**, deploy ở `vac_realtime.yml`.

---

## 1\. Liệt kê bảng (mô tả ngắn gọn)

### 1.1. Base — dùng chung

| Bảng | Mô tả ngắn | Primary key |
| --- | --- | --- |
| `vac_dw.stream_fact_vaccine_sales_order_detail` | Stream fact đơn bán vaccine realtime (ngày D), cấp mũi/attachment | `order_detail_id, attachment_code` |
| `vac_dw.stream_fact_vaccine_returned_order_detail` | Stream fact đơn trả vaccine realtime (ngày D), trừ ra khi tính NET | `return_order_detail_id, attachment_code` |
| `vac_dw.stream_fact_vaccine_record` | Stream fact mũi tiêm (vaccine record) realtime (ngày D) | `attachment_code` |
| `vac_dw.view_stream_dim_person` | VIEW khách mới nhất (dim\_person D-1 + stream person D) | `lcv_id` |
| `vac_dw.dim_vaccine_shop_target` | Target doanh số ngày/tháng theo shop | `shop_code, year, month` |
| `vac_serving.stream_agg_vac_shop_daily` | Agg realtime shop/ngày, nguồn chung cho Tím và EHO | `shop_code, date` |

### 1.2. Báo cáo Tím (Doanh thu theo Vùng)

| Đối tượng | Mô tả ngắn |
| --- | --- |
| `vac_serving.view_vac_revenue_report_tim` | VIEW ghép batch (D-1) + stream (D), join target/customer/engagement |
| Render ảnh + FPT Chat | Roll-up theo vùng + Toàn quốc, render ảnh, gửi group FPT Chat |

### 1.3. Báo cáo EHO

| Đối tượng | Mô tả ngắn |
| --- | --- |
| EHO view (serving) | VIEW trên `stream_agg_vac_shop_daily`, chuẩn hoá cột rồi đẩy Elasticsearch |

**Ghi chú:**

- 3 stream fact ghi bằng **upsert** (không truncate), bảng **tích lũy** qua ngày.
- `vac_dw.view_stream_dim_person` là view (luôn tươi, không cần job).
- `vac_serving.stream_agg_vac_shop_daily` giữ lịch sử 1 dòng/shop/ngày; MTD đến D-1 lấy từ `vac_serving.agg_vac_shop_health_index`.

---

## 2\. Flow diagram

<svg style="left: 0px; top: 0px; width: 100%; height: 100%; display: block; min-width: 1095px; min-height: 684px; background-image: none; background-color: transparent;"><g transformorigin="0 0" transform="scale(0.46,0.46)translate(-3,-3)"><g></g><g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="20" y="20" width="320" height="1440" fill="#eeeeee" stroke="#666666" pointer-events="all" style="fill: rgb(238, rgb(32, 32, 32)); stroke: rgb(102, rgb(149, 149, 149));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 318px; height: 1px; padding-top: 27px; margin-left: 21px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 14px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">SOURCE (Kafka)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="360" y="20" width="360" height="1440" fill="#f2f2f2" stroke="#9e9e9e" pointer-events="all" style="fill: rgb(242, rgb(29, 29, 29)); stroke: rgb(158, rgb(101, 101, 101));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 358px; height: 1px; padding-top: 27px; margin-left: 361px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 14px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">SILVER (vac_stg)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="740" y="20" width="400" height="1440" fill="#fff8e1" stroke="#e8a33b" pointer-events="all" style="fill: rgb(255, rgb(30, 24, 4)); stroke: rgb(232, rgb(144, 85, 0));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 398px; height: 1px; padding-top: 27px; margin-left: 741px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 14px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">GOLD (vac_dw)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1160" y="20" width="440" height="1440" fill="#fdeff3" stroke="#cc7799" pointer-events="all" style="fill: rgb(253, rgb(38, 26, 30)); stroke: rgb(204, rgb(173, 100, 129));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 438px; height: 1px; padding-top: 27px; margin-left: 1161px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 14px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">PLATINUM (vac_serving)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1620" y="20" width="740" height="1440" fill="#eef4ff" stroke="#4a7fd1" pointer-events="all" style="fill: rgb(238, rgb(23, 28, 37)); stroke: rgb(74, rgb(91, 137, 208));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 738px; height: 1px; padding-top: 27px; margin-left: 1621px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 14px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">SERVING (bao cao)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="35" y="80" width="290" height="40" rx="6" ry="6" fill="#ffffff" stroke="#888" pointer-events="all" style="fill: rgb(255, rgb(18, 18, 18)); stroke: rgb(136, rgb(0, 0, 0));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 288px; height: 1px; padding-top: 100px; margin-left: 36px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">lc.oms.vac.order.status.completed</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="35" y="230" width="290" height="40" rx="6" ry="6" fill="#ffffff" stroke="#888" pointer-events="all" style="fill: rgb(255, rgb(18, 18, 18)); stroke: rgb(136, rgb(0, 0, 0));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 288px; height: 1px; padding-top: 250px; margin-left: 36px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">lc.oms.vac.order.status.return.complete</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="35" y="380" width="290" height="40" rx="6" ry="6" fill="#ffffff" stroke="#888" pointer-events="all" style="fill: rgb(255, rgb(18, 18, 18)); stroke: rgb(136, rgb(0, 0, 0));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 288px; height: 1px; padding-top: 400px; margin-left: 36px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac.ticket.status.completed</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="35" y="560" width="290" height="40" rx="6" ry="6" fill="#ffffff" stroke="#888" pointer-events="all" style="fill: rgb(255, rgb(18, 18, 18)); stroke: rgb(136, rgb(0, 0, 0));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 288px; height: 1px; padding-top: 580px; margin-left: 36px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac.familyprofile.personprofile.created</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="35" y="610" width="290" height="40" rx="6" ry="6" fill="#ffffff" stroke="#888" pointer-events="all" style="fill: rgb(255, rgb(18, 18, 18)); stroke: rgb(136, rgb(0, 0, 0));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 288px; height: 1px; padding-top: 630px; margin-left: 36px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac.familyprofile.personprofile.updated</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="375" y="80" width="330" height="40" rx="6" ry="6" fill="#eceff1" stroke="#607d8b" pointer-events="all" style="fill: rgb(236, rgb(31, 33, 35)); stroke: rgb(96, rgb(114, 139, 151));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 328px; height: 1px; padding-top: 100px; margin-left: 376px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_stg.stream_lc_oms_vac_order_status_completed</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="375" y="230" width="330" height="40" rx="6" ry="6" fill="#eceff1" stroke="#607d8b" pointer-events="all" style="fill: rgb(236, rgb(31, 33, 35)); stroke: rgb(96, rgb(114, 139, 151));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 328px; height: 1px; padding-top: 250px; margin-left: 376px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_stg.stream_lc_oms_vac_order_status_return_complete</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="375" y="380" width="330" height="40" rx="6" ry="6" fill="#eceff1" stroke="#607d8b" pointer-events="all" style="fill: rgb(236, rgb(31, 33, 35)); stroke: rgb(96, rgb(114, 139, 151));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 328px; height: 1px; padding-top: 400px; margin-left: 376px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_stg.stream_vac_ticket_status_completed</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="375" y="560" width="330" height="40" rx="6" ry="6" fill="#eceff1" stroke="#607d8b" pointer-events="all" style="fill: rgb(236, rgb(31, 33, 35)); stroke: rgb(96, rgb(114, 139, 151));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 328px; height: 1px; padding-top: 580px; margin-left: 376px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_stg.stream_vac_familyprofile_personprofile_created</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="375" y="610" width="330" height="40" rx="6" ry="6" fill="#eceff1" stroke="#607d8b" pointer-events="all" style="fill: rgb(236, rgb(31, 33, 35)); stroke: rgb(96, rgb(114, 139, 151));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 328px; height: 1px; padding-top: 630px; margin-left: 376px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_stg.stream_vac_familyprofile_personprofile_updated</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="80" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 100px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_dw.stream_fact_vaccine_sales_order_detail</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="230" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 250px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_dw.stream_fact_vaccine_returned_order_detail</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="380" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 400px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_dw.stream_fact_vaccine_record</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="585" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 605px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_dw.stream_dim_person</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="690" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 710px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_dw.dim_vaccine_shop_target</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="770" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 790px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_dw.dim_vaccine_product (PR, co hot)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="755" y="850" width="370" height="40" rx="6" ry="6" fill="#ffe0b2" stroke="#e8893b" pointer-events="all" style="fill: rgb(255, rgb(66, 39, 0)); stroke: rgb(232, rgb(175, 94, 27));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 368px; height: 1px; padding-top: 870px; margin-left: 756px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">lc_dw.dim_shop</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1180" y="620" width="400" height="40" rx="6" ry="6" fill="#f8e1ec" stroke="#c2185b" stroke-dasharray="3 3" pointer-events="all" style="fill: rgb(248, rgb(54, 34, 44)); stroke: rgb(194, rgb(255, 146, 204));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 398px; height: 1px; padding-top: 640px; margin-left: 1181px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_serving.view_agg_vac_shop_health_index (MTD D-1)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1180" y="680" width="400" height="40" rx="6" ry="6" fill="#f8e1ec" stroke="#c2185b" stroke-dasharray="3 3" pointer-events="all" style="fill: rgb(248, rgb(54, 34, 44)); stroke: rgb(194, rgb(255, 146, 204));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 398px; height: 1px; padding-top: 700px; margin-left: 1181px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_serving.view_agg_vac_customer_summary_by_shop (MTD khach tiem D-1)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1180" y="400" width="400" height="80" rx="12" ry="12" fill="#f3d9e4" stroke="#c2185b" pointer-events="all" style="fill: rgb(243, rgb(63, 40, 50)); stroke: rgb(194, rgb(255, 146, 204));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 398px; height: 1px; padding-top: 440px; margin-left: 1181px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 11px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">vac_serving.stream_agg_vac_shop_daily<br>(shop / ngay - D) - diem chia chung</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1640" y="120" width="700" height="220" fill="#efe3ff" stroke="#8a4fd1" pointer-events="all" style="fill: rgb(239, rgb(44, 34, 58)); stroke: rgb(138, rgb(182, 131, 243));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 698px; height: 1px; padding-top: 127px; margin-left: 1641px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 12px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">Bao cao Tim (Doanh thu theo Vung)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1660" y="160" width="300" height="56" rx="8.4" ry="8.4" fill="#efe3ff" stroke="#8a4fd1" pointer-events="all" style="fill: rgb(239, rgb(44, 34, 58)); stroke: rgb(138, rgb(182, 131, 243));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 298px; height: 1px; padding-top: 188px; margin-left: 1661px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">vac_serving.view_vac_revenue_report_tim<br>(ghep batch D-1 + stream D)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1660" y="280" width="300" height="40" rx="6" ry="6" fill="#efe3ff" stroke="#8a4fd1" pointer-events="all" style="fill: rgb(239, rgb(44, 34, 58)); stroke: rgb(138, rgb(182, 131, 243));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 298px; height: 1px; padding-top: 300px; margin-left: 1661px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 11px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">Render anh theo Vung</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="2010" y="280" width="300" height="40" rx="6" ry="6" fill="#efe3ff" stroke="#8a4fd1" pointer-events="all" style="fill: rgb(239, rgb(44, 34, 58)); stroke: rgb(138, rgb(182, 131, 243));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 298px; height: 1px; padding-top: 300px; margin-left: 2011px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 11px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">Gui FPT Chat</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1640" y="400" width="700" height="200" fill="#eaf2ff" stroke="#4a7fd1" pointer-events="all" style="fill: rgb(234, rgb(23, 30, 41)); stroke: rgb(74, rgb(91, 137, 208));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe flex-start; justify-content: unsafe center; width: 698px; height: 1px; padding-top: 407px; margin-left: 1641px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 12px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; font-weight: bold; white-space: normal; word-wrap: normal; ">Bao cao EHO</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><rect x="1660" y="450" width="300" height="56" rx="8.4" ry="8.4" fill="#dbe9ff" stroke="#4a7fd1" pointer-events="all" style="fill: rgb(219, rgb(27, 39, 58)); stroke: rgb(74, rgb(91, 137, 208));"></rect></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 298px; height: 1px; padding-top: 478px; margin-left: 1661px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 10px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">EHO view (serving)<br>(tren stream_agg_vac_shop_daily)</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><path d="M 2050 455 C 2050 446.72 2090.29 440 2140 440 C 2163.87 440 2186.76 441.58 2203.64 444.39 C 2220.52 447.21 2230 451.02 2230 455 L 2230 505 C 2230 513.28 2189.71 520 2140 520 C 2090.29 520 2050 513.28 2050 505 Z" fill="#dbe9ff" stroke="#4a7fd1" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(219, rgb(27, 39, 58)); stroke: rgb(74, rgb(91, 137, 208));"></path><path d="M 2230 455 C 2230 463.28 2189.71 470 2140 470 C 2090.29 470 2050 463.28 2050 455" fill="none" stroke="white" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(74, rgb(91, 137, 208));" visibility="hidden" stroke-width="9"></path><path d="M 2230 455 C 2230 463.28 2189.71 470 2140 470 C 2090.29 470 2050 463.28 2050 455" fill="none" stroke="#4a7fd1" stroke-miterlimit="10" pointer-events="all" style="stroke: rgb(74, rgb(91, 137, 208));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 178px; height: 1px; padding-top: 480px; margin-left: 2051px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; "><div style="display: inline-block; font-size: 11px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; white-space: normal; word-wrap: normal; ">Elasticsearch</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 325 100 L 365.82 100" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 325 100 L 365.82 100" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 373.32 100 L 365.82 103.75 L 365.82 96.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 325 250 L 365.82 250" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 325 250 L 365.82 250" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 373.32 250 L 365.82 253.75 L 365.82 246.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 325 400 L 365.82 400" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 325 400 L 365.82 400" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 373.32 400 L 365.82 403.75 L 365.82 396.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 325 580 L 365.82 580" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 325 580 L 365.82 580" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 373.32 580 L 365.82 583.75 L 365.82 576.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 325 630 L 365.82 630" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 325 630 L 365.82 630" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 373.32 630 L 365.82 633.75 L 365.82 626.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 705 100 L 745.82 100" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 705 100 L 745.82 100" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 753.32 100 L 745.82 103.75 L 745.82 96.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 705 250 L 745.82 250" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 705 250 L 745.82 250" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 753.32 250 L 745.82 253.75 L 745.82 246.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 705 400 L 745.82 400" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 705 400 L 745.82 400" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 753.32 400 L 745.82 403.75 L 745.82 396.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 705 580 L 730 580 L 730 605 L 745.82 605" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 705 580 L 730 580 L 730 605 L 745.82 605" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 753.32 605 L 745.82 608.75 L 745.82 601.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style="visibility: visible;"><path d="M 705 630 L 730 630 L 730 605 L 745.82 605" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 705 630 L 730 630 L 730 605 L 745.82 605" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 753.32 605 L 745.82 608.75 L 745.82 601.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><path d="M 940 120 L 940 227.76" fill="none" stroke="white" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(232, rgb(175, 94, 27));" visibility="hidden" stroke-width="9"></path><path d="M 940 120 L 940 227.76" fill="none" stroke="#e8893b" stroke-miterlimit="10" stroke-dasharray="3 3" pointer-events="stroke" style="stroke: rgb(232, rgb(175, 94, 27));"></path><path d="M 936.5 221.88 L 940 228.88 L 943.5 221.88" fill="none" stroke="white" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(232, rgb(175, 94, 27));" visibility="hidden" stroke-width="9"></path><path d="M 936.5 221.88 L 940 228.88 L 943.5 221.88" fill="none" stroke="#e8893b" stroke-miterlimit="10" pointer-events="all" style="stroke: rgb(232, rgb(175, 94, 27));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 175px; margin-left: 940px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">enrich type-8 + sale fields</div></div></div></foreignObject></g></g><g transform="translate(0.5,0.5)" style="visibility: visible;"><path d="M 940 585 L 940 422.24" fill="none" stroke="white" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(232, rgb(175, 94, 27));" visibility="hidden" stroke-width="9"></path><path d="M 940 585 L 940 422.24" fill="none" stroke="#e8893b" stroke-miterlimit="10" stroke-dasharray="3 3" pointer-events="stroke" style="stroke: rgb(232, rgb(175, 94, 27));"></path><path d="M 943.5 428.12 L 940 421.12 L 936.5 428.12" fill="none" stroke="white" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(232, rgb(175, 94, 27));" visibility="hidden" stroke-width="9"></path><path d="M 943.5 428.12 L 940 421.12 L 936.5 428.12" fill="none" stroke="#e8893b" stroke-miterlimit="10" pointer-events="all" style="stroke: rgb(232, rgb(175, 94, 27));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 502px; margin-left: 940px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">gender + dob</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 100 L 1380 100 L 1380 390.82" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 100 L 1380 100 L 1380 390.82" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1380 398.32 L 1376.25 390.82 L 1383.75 390.82 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 123px; margin-left: 1380px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">S</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 250 L 1380 250 L 1380 390.82" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 250 L 1380 250 L 1380 390.82" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1380 398.32 L 1376.25 390.82 L 1383.75 390.82 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 250px; margin-left: 1328px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">R</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 400 L 1152.5 400 L 1152.5 440 L 1170.82 440" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 400 L 1152.5 400 L 1152.5 440 L 1170.82 440" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1178.32 440 L 1170.82 443.75 L 1170.82 436.25 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 421px; margin-left: 1153px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">VR</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 605 L 1380 605 L 1380 489.18" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 605 L 1380 605 L 1380 489.18" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1380 481.68 L 1383.75 489.18 L 1376.25 489.18 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 605px; margin-left: 1315px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">P (dob)</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 710 L 1380 710 L 1380 489.18" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 710 L 1380 710 L 1380 489.18" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1380 481.68 L 1383.75 489.18 L 1376.25 489.18 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 710px; margin-left: 1368px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">T (target)</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 790 L 1380 790 L 1380 489.18" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 790 L 1380 790 L 1380 489.18" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1380 481.68 L 1383.75 489.18 L 1376.25 489.18 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 762px; margin-left: 1380px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">PR (hot)</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1125 870 L 1380 870 L 1380 489.18" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));" visibility="hidden"></path><path d="M 1125 870 L 1380 870 L 1380 489.18" fill="none" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(51, rgb(0, 0, 0));"></path><path d="M 1380 481.68 L 1383.75 489.18 L 1376.25 489.18 Z" fill="#333" stroke="#333" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(51, rgb(0, 0, 0)); stroke: rgb(51, rgb(0, 0, 0));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 802px; margin-left: 1380px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">dim_shop</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1380 620 L 1380 489.18" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(194, rgb(255, 146, 204));" visibility="hidden"></path><path d="M 1380 620 L 1380 489.18" fill="none" stroke="#c2185b" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(194, rgb(255, 146, 204));"></path><path d="M 1380 481.68 L 1383.75 489.18 L 1376.25 489.18 Z" fill="#c2185b" stroke="#c2185b" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(194, rgb(255, 146, 204)); stroke: rgb(194, rgb(255, 146, 204));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 550px; margin-left: 1380px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">HI (MTD)</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1380 680 L 1380 489.18" fill="none" stroke="white" stroke-width="9.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(194, rgb(255, 146, 204));" visibility="hidden"></path><path d="M 1380 680 L 1380 489.18" fill="none" stroke="#c2185b" stroke-width="1.5" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(194, rgb(255, 146, 204));"></path><path d="M 1380 481.68 L 1383.75 489.18 L 1376.25 489.18 Z" fill="#c2185b" stroke="#c2185b" stroke-width="1.5" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(194, rgb(255, 146, 204)); stroke: rgb(194, rgb(255, 146, 204));"></path></g><g style=""><g><foreignObject style="overflow: visible; text-align: left;" pointer-events="none" width="100%" height="100%"><div style="display: flex; align-items: unsafe center; justify-content: unsafe center; width: 1px; height: 1px; padding-top: 580px; margin-left: 1380px;"><div style="box-sizing: border-box; font-size: 0; text-align: center; color: #000000; background-color: #ffffff; "><div style="display: inline-block; font-size: 9px; font-family: Helvetica; color: #000000; line-height: 1.2; pointer-events: all; background-color: #ffffff); white-space: nowrap; ">CS (MTD khach tiem)</div></div></div></foreignObject></g></g><g style="visibility: visible;"><path d="M 1810 216 L 1810 269.76" fill="none" stroke="white" stroke-width="10" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(138, rgb(182, 131, 243));" visibility="hidden"></path><path d="M 1810 216 L 1810 269.76" fill="none" stroke="#8a4fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(138, rgb(182, 131, 243));"></path><path d="M 1810 277.76 L 1806 269.76 L 1814 269.76 Z" fill="#8a4fd1" stroke="#8a4fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(138, rgb(182, 131, 243)); stroke: rgb(138, rgb(182, 131, 243));"></path></g><g style="visibility: visible;"><path d="M 1960 300 L 1999.76 300" fill="none" stroke="white" stroke-width="10" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(138, rgb(182, 131, 243));" visibility="hidden"></path><path d="M 1960 300 L 1999.76 300" fill="none" stroke="#8a4fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(138, rgb(182, 131, 243));"></path><path d="M 2007.76 300 L 1999.76 304 L 1999.76 296 Z" fill="#8a4fd1" stroke="#8a4fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(138, rgb(182, 131, 243)); stroke: rgb(138, rgb(182, 131, 243));"></path></g><g style="visibility: visible;"><path d="M 1580 440 L 1620 440 L 1620 478 L 1649.76 478" fill="none" stroke="white" stroke-width="10" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(74, rgb(91, 137, 208));" visibility="hidden"></path><path d="M 1580 440 L 1620 440 L 1620 478 L 1649.76 478" fill="none" stroke="#4a7fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(74, rgb(91, 137, 208));"></path><path d="M 1657.76 478 L 1649.76 482 L 1649.76 474 Z" fill="#4a7fd1" stroke="#4a7fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(74, rgb(91, 137, 208)); stroke: rgb(74, rgb(91, 137, 208));"></path></g><g style="visibility: visible;"><path d="M 1960 478 L 2005 478 L 2005 480 L 2039.76 480" fill="none" stroke="white" stroke-width="10" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(74, rgb(91, 137, 208));" visibility="hidden"></path><path d="M 1960 478 L 2005 478 L 2005 480 L 2039.76 480" fill="none" stroke="#4a7fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="stroke" style="stroke: rgb(74, rgb(91, 137, 208));"></path><path d="M 2047.76 480 L 2039.76 484 L 2039.76 476 Z" fill="#4a7fd1" stroke="#4a7fd1" stroke-width="2" stroke-miterlimit="10" pointer-events="all" style="fill: rgb(74, rgb(91, 137, 208)); stroke: rgb(74, rgb(91, 137, 208));"></path></g></g><g></g><g></g></g></svg>

**Cách chèn vào trang:**

1. Edit trang, gõ `/drawio` để chèn macro **Draw.io Diagram**.
2. Trong trình chỉnh sửa, chọn **Import** và tải file `drd_vaccine_realtime_flow.drawio`.
3. Save để nhúng sơ đồ.

**Các tầng trong sơ đồ (trái sang phải):**

- **SOURCE (Kafka):** 5 topic `lc.oms.vac.*` + `vac.ticket.*` + `vac.familyprofile.*`.
- **SILVER (`vac_stg`):** các stream staging table ingest từ Kafka; kèm batch dim (`vac_dw.dim_person`, `vac_dw.dim_vaccine_product`, `vac_serving.dim_vaccine_age_group_customer_config`) dùng để enrich.
- **GOLD (`vac_dw`):** `stream_fact_vaccine_sales_order_detail`, `stream_fact_vaccine_returned_order_detail`, `stream_fact_vaccine_record`, `view_stream_dim_person`, `dim_vaccine_shop_target`.
- **PLATINUM (`vac_serving`):** `stream_agg_vac_shop_daily` (điểm chia chung) và `view_vac_revenue_report_tim`.
- **SERVING (báo cáo):** Tím (render ảnh → FPT Chat) và EHO (view → Elasticsearch).

**Quy ước mũi tên:**

- Nét liền đậm = luồng dữ liệu chính giữa các tầng (Source → Silver → Gold → Platinum → Serving).
- Nét đứt + nhãn = enrich / join phụ trợ (vd `disease_group`, `age_group`, `gender + dob`, `enrich type-8 + sale fields`).
- Mũi tên Tím = nhánh Báo cáo Tím; mũi tên Xanh = nhánh EHO.

**Nguyên tắc chung:**

- Mỗi stream fact chỉ đọc **ngày D** (`kafka_timestamp >= đầu ngày D theo UTC+7`), ghi **upsert**, tích lũy qua ngày.
- Kafka = **UTC+0**, batch = **UTC+7**; mọi mốc thời gian `from_utc_timestamp(..., 'Asia/Ho_Chi_Minh')` trước khi xử lý.
- `vac_dw.view_stream_dim_person`: batch tới **D-1** + stream **ngày D**, stream **luôn override** batch theo `lcv_id`.
- Doanh thu = **NET** (bán trừ trả); đơn trả ghi cho **shop của đơn bán** (`shop_order_code`).

---

## 3\. Schema + logic

### 3.1. vac\_dw.stream\_fact\_vaccine\_sales\_order\_detail

**Filter:** `TenantCode='FVAC'`, `OrderType='8'`, `OrderStatus IN (3,4,5)`, bỏ `IsPromotion='Y'`, giữ `EmployeeinforStep=2`.

**Explode:** `Details` sang `DetailAttachments` + `Employees`.

**Dedupe:** `(order_detail_id, attachment_code)` mới nhất theo `EmployeeinforCreatedDate`.

**Enrich:** `vac_dw.view_stream_dim_person` (gender + dob theo `attachment.PersonIdSub`) → tính `person_age` tại thời điểm tạo đơn → `vac_serving.dim_vaccine_age_group_customer_config` (nhóm tuổi).

| Cột | Kiểu | Công thức |
| --- | --- | --- |
| order\_code | string | `OrderCode` |
| order\_detail\_id | string | `detail.OrderDetailID` |
| attachment\_code | string | `attachment.OrderDetailAttachmentCode` |
| attachment\_code\_base | string | `attachment.OrderAttachmentCodeBase` |
| order\_status | int | `OrderStatus` |
| order\_type | string | `OrderType` |
| order\_attribute | int | `OrderAttribute` |
| order\_properties | int | `OrderProperties` |
| package\_type | string | `LE` khi OrderProperties=2; `GOI` khi OrderProperties=1 hoặc OrderAttribute IN (4,5); còn lại `LE` |
| order\_channel | string | `OrderChanel` |
| sku | string | `coalesce(attachment.ItemCode, detail.ItemCode)` |
| item\_name | string | `coalesce(attachment.ItemName, detail.ItemName)` |
| quantity | int | `coalesce(attachment.Quantity, detail.Quantity)` |
| unit\_code / unit\_name | string | `coalesce(attachment.Unit*, detail.Unit*)` |
| price | double | `coalesce(attachment.Price, detail.Price)` |
| amount | double | `coalesce(attachment.TotalAmount, detail.Total)` |
| discount\_promotion | double | `coalesce(attachment.DiscountPromotion, detail.DiscountPromotion)` |
| discount | double | `coalesce(attachment.Discount, detail.Discount)` |
| amount\_after\_discount | double | `amount - discount_promotion - discount` — KHÔNG nhân quantity (discount OMS VAC đã là tổng theo line) |
| shop\_code | string | `ShopCode` |
| customer\_name | string | `CustName` |
| lcv\_id | string | `attachment.PersonIdSub` |
| gender | int | join view\_stream\_dim\_person theo lcv\_id |
| date\_of\_birth | date | join view\_stream\_dim\_person theo lcv\_id |
| person\_age | int | `calculate_age(date_of_birth, created_at)`; dùng age\_from khi thiếu DOB |
| age\_group\_code / age\_group\_name | string | join age-group config khi person\_age trong khoảng from\_age..to\_age |
| created\_by | string | `CreatedBy` |
| order\_completed\_by | string | `employee_info.EmployeeCode` (Step=2) |
| created\_at | timestamp | `CreatedDate + 7h` |
| order\_completion\_date | timestamp | `employee_info.CreatedDate + 7h` |
| is\_test | boolean | `is_test(CustName)` |
| etl\_date / etl\_by | timestamp / string | metadata |

### 3.2. vac\_dw.stream\_fact\_vaccine\_returned\_order\_detail

**Filter:** `TenantCode='FVAC'`, `Order_Return_Status=4`.

**Explode:** `Details` sang `OrderDetailReturnAttachment`.

**Dedupe:** `(return_order_detail_id, attachment_code)` mới nhất theo `modified_at`.

**Enrich:** inner join `vac_dw.stream_fact_vaccine_sales_order_detail` theo `order_code` (lọc đơn trả của đơn bán type-8), left join theo `attachment_code` lấy `attachment_code_base`, `lcv_id`; `vac_dw.view_stream_dim_person` (gender + dob) → tính `person_age` tại ngày trả → nhóm tuổi.

| Cột | Kiểu | Công thức |
| --- | --- | --- |
| return\_order\_code | string | `Order_Return_Code` |
| return\_order\_detail\_id | string | `detail.Order_Return_Detail_ID` |
| order\_return\_id | string | `Order_Return_ID` |
| order\_code | string | `Order_Code` |
| order\_detail\_id | string | `detail.Order_Detail_ID` |
| attachment\_code | string | `attachment.OrderDetailAttachmentCode` |
| attachment\_code\_base | string | từ sale theo attachment\_code |
| order\_return\_status | int | `Order_Return_Status` |
| order\_channel | string | `OrderChanel` |
| order\_attribute | int | từ sale |
| package\_type | string | từ sale |
| is\_full\_return | int | `IsFullReturn` — gate count\_bill (trừ đơn trả toàn phần) |
| order\_injection | int | `attachment.OrderInjection` |
| sku | string | `coalesce(attachment.ItemCode, detail.ItemCode)` |
| return\_item\_name | string | `coalesce(attachment.ItemName, detail.ItemName)` |
| return\_quantity | int | `coalesce(attachment.Quantity, detail.Quantity, 1)` |
| return\_price | double | coalesce("attachment.Price", "detail.Price\_Order") |
| return\_servicefee / \_percent | double | `attachment.ServiceFee` / `ServiceFeePercent` |
| return\_fee\_storage | double | Phí quản lý lưu trữ vaccine = `SUM(Amount_Fee_Return)` tại `TieuChi_Detail_ID = 6` trong `attachment.Fees[]` (khớp batch CriteriaDetailID=6; KHÔNG dùng ServiceFee) |
| return\_amount | double | `coalesce(attachment.TotalAmount, detail.Total, 0)` — fallback mức detail cho dòng phí lưu trữ trả riêng (ItemCode 00046378, không attachment) |
| return\_discount\_promotion | double | `coalesce(attachment.DiscountPromotion, detail.DiscountPromotion, 0)` |
| return\_discount | double | `coalesce(attachment.Discount, detail.Discount, 0)` |
| return\_amount\_after\_discount | double | `return_amount - return_discount_promotion - return_discount - return_fee_storage` (chỉ trừ phí lưu trữ loại 6) |
| shop\_code | string | từ sale |
| shop\_order\_code | string | `ShopCodeOrder` — shop của đơn bán (trừ doanh thu đúng shop đã bán) |
| customer\_name | string | `Cust_Name` |
| lcv\_id | string | từ sale |
| gender | int | join view\_stream\_dim\_person theo lcv\_id |
| date\_of\_birth | date | join view\_stream\_dim\_person theo lcv\_id |
| person\_age | int | `calculate_age(date_of_birth, return_date)`; dùng age\_from khi thiếu DOB |
| age\_group\_code / age\_group\_name | string | join age-group config khi person\_age trong khoảng from\_age..to\_age |
| shop\_order\_employee\_id | string | sale `order_completed_by` |
| return\_date | timestamp | `TransDate + 7h` |
| created\_at / modified\_at | timestamp | `Created_Date + 7h` / `Modified_Date + 7h` |
| is\_test | boolean | `is_test(customer_name)` |

### 3.3. vac\_dw.stream\_fact\_vaccine\_record

**Filter:** ticket `Status IN (7,8)`, indication `Status IN (2,3)`, không có `OrderReturnCode`.

**Explode:** `Indications` + flatten ticket header.

**Dedupe:** `attachment_code` mới nhất theo `(modified_at, created_at)`.

**Enrich:**

- `vac_dw.dim_vaccine_product` (disease group)
- `vac_dw.view_stream_dim_person` (gender + dob)
- `vac_serving.dim_vaccine_age_group_customer_config` (age group)

| Cột | Kiểu | Công thức |
| --- | --- | --- |
| attachment\_code | string | `coalesce(ind.OrderDetailAttachmentCode, '-1')` |
| indication\_id | string | `ind.OrderInjectionId` |
| indication\_note / indication\_status | string / int | `ind.Note` / `ind.Status` |
| sku / product\_item\_code / vaccine\_name | string | `ind.Sku` / `ind.ProductItemCode` / `ind.VaccineName` |
| disease\_name | string | `ind.Taxonomies` |
| disease\_group\_id / disease\_group\_name | string | join dim\_vaccine\_product theo sku |
| regimen\_id / regimen\_name | string | `ind.RegimenId` / `ind.RegimenName` |
| dose\_number | int | `ind.OrderInjections` |
| dosage / uom | string | `ind.Dosage` / `ind.UnitName` |
| injection\_route / position | string | `ind.InjectionRoute` / `ind.Position` |
| lot\_date / lot\_number | timestamp / string | `ind.LotDate` / `ind.LotNumber` |
| lcv\_id / person\_id / person\_name | string | ticket header |
| gender | int | join view\_stream\_dim\_person theo lcv\_id |
| date\_of\_birth | date | join view\_stream\_dim\_person |
| person\_age | int | `calculate_age(date_of_birth, injection_time)` — 0 khi thiếu DOB |
| age\_group\_code / age\_group\_name | string | join age-group config khi person\_age trong khoảng from\_age..to\_age |
| ticket\_id / ticket\_code | string | header |
| completed\_ticket\_date | date | `to_date(completed_tracking_time)` |
| ticket\_status | int | `Status` |
| ticket\_note / conclusion | string | `Note` / `Conclusion` |
| ticket\_created\_by / \_by\_name | string | `CreatedBy` / `ModifiedByName` |
| injection\_time | timestamp | `TrackingTime + 7h` |
| completed\_tracking\_time | timestamp | `CompletedTrackingTime + 7h` |
| shop\_code / shop\_name | string | header |
| injection\_clinic\_id / \_name | int / string | `InjectionClinicId` / `InjectionClinicName` |
| order\_code\_counter | string | `ind.OrderCodeCounter` |
| order\_return\_code | string | `ind.OrderReturnCode` |
| doctor\_code / doctor\_name | string | `DoctorCode` / `DoctorName` |
| injection\_nursing\_code / \_name | string | `InjectingNursingCode` / `InjectingNursingName` |
| declaration\_id | string | `ind.DeclarationId` |
| is\_test | boolean | `is_test(doctor_name, injection_nursing_name)` |
| created\_at / modified\_at | timestamp | `ind.CreatedDate + 7h` / `ind.ModifiedDate + 7h` |

### 3.4. vac\_dw.view\_stream\_dim\_person (VIEW)

Union batch `vac_dw.dim_person` (current\_flag='Y', D-1) + stream created/updated (ngày D theo giờ VN).

Stream `ROW_NUMBER()` lấy mới nhất theo lcv\_id; `FULL OUTER JOIN` batch; stream có thì override batch (D-1 nhỏ hơn D nên stream luôn mới hơn).

| Cột | Kiểu | Công thức |
| --- | --- | --- |
| lcv\_id | string | `coalesce(stream.lcv_id, batch.lcv_id)` |
| person\_name | string | stream `Name`, fallback batch `person_name` |
| date\_of\_birth | date | `to_date(from_utc_timestamp(DateOfBirth, +7))` (stream), fallback batch |
| gender | int | stream `Gender`, fallback batch `gender` |
| phone\_number | string | stream `PhoneNumber`, fallback batch `phone_number` |

**Transformation nội bộ:**

- `created_at` / `modified_at` stream = `from_utc_timestamp(CreationTime/ModifiedTime, 'Asia/Ho_Chi_Minh')`.
- Day-D filter: so ngày +7 với `to_date(from_utc_timestamp(current_timestamp(), 'Asia/Ho_Chi_Minh'))`, KHÔNG dùng `current_date()` vì session tz = UTC.
- Tối ưu: batch unique theo lcv\_id (không window 8.3M dòng); `ROW_NUMBER()` chỉ chạy trên tập stream ngày D (~15k dòng); `FULL OUTER JOIN` broadcast vế stream nhỏ.
- Chọn nguồn bằng `CASE WHEN stream.lcv_id IS NOT NULL THEN stream ELSE batch` (không `COALESCE` từng cột, để stream NULL thật không bị fallback batch cũ).

### 3.5. vac\_dw.dim\_vaccine\_shop\_target

Target doanh số theo **shop / tháng**, dùng tính %HT trong `vac_serving.stream_agg_vac_shop_daily`.

**Join:** `T.shop_code = shop_code AND T.year = year(D) AND T.month = month(D)`.

**Grain:** 1 shop / tháng.

| Cột | Kiểu | Ý nghĩa |
| --- | --- | --- |
| shop\_code | string | PK mã shop |
| year | int | PK tháng |
| month | int | PK năm |
| target\_sales\_daily | double | Target doanh số vaccine ngày (cào bằng) |
| target\_sales\_hot\_daily | double | Target doanh số vaccine hot (cào bằng) |
| target\_trong\_tuan | double | Target doanh số vaccine ngày thường (T2-T6) |
| target\_thu\_7 | double | Target doanh số vaccine ngày Thứ 7 |
| target\_chu\_nhat | double | Target doanh số vaccine ngày Chủ nhật |
| target\_hot\_trong\_tuan | double | Target doanh số vaccine hot ngày thường |
| target\_hot\_thu\_7 | double | Target doanh số vaccine hot ngày Thứ 7 |
| target\_hot\_chu\_nhat | double | Target doanh số vaccine hot ngày Chủ nhật |
| target\_sales | double | Target doanh số vaccine cả tháng |
| target\_sales\_hot | double | Target doanh số vaccine hot cả tháng |
| target\_tb\_bill | double | Target TB bill vaccine (trung bình/đơn) |
| target\_child\_customer | double | Target % khách nhi vaccine (đơn vị %) default 25 |
| target\_package\_order | double | Target % đơn gói vaccine (đơn vị %) default 40 |
| target\_friendsell | double | Target % tỉ lệ active friendsell vaccine default 70 |
| target\_lab\_sales\_daily | double | Target doanh số lab ngày default 5400000 |
| created\_at | timestamp | Thời gian tạo |
| modified\_at | timestamp | Thời gian cập nhật |
| region\_id | string | Mã vùng |
| region\_name | string | Tên vùng |
| area\_id | string | Mã khu vực |
| area\_name | string | Tên khu vực |
| shop\_name | string | Tên shop |
| shop\_status | string | Trạng thái shop |

**Cách dùng:**

- Target ngày dùng `CASE dayofweek(D)` để chọn `target_thu_7` / `target_chu_nhat` / `target_trong_tuan` (hot tương tự); code tách rõ theo thứ để dễ chỉnh khi chính sách T7/CN thay đổi.
- Target MTD = tổng target từng ngày từ ngày 1 đến D.

### 3.6. vac\_serving.stream\_agg\_vac\_shop\_daily

Agg realtime cấp **shop / ngày** cho **ngày D** (mặc định hôm nay giờ VN; widget `reportDate=yyyy-MM-dd` để chạy lại).

Notebook: `transform/platinum/core/stream_agg_vac_shop_daily` (GORIC-2968).

**Nguyên tắc:**

- Cột ngày D lấy từ các bảng stream trong ngày `vac_dw.stream_*`.
- Doanh thu NET (bán trừ trả); trả ghi cho shop của đơn bán (`shop_order_code`).
- MTD = MTD đến D-1 từ `vac_serving.agg_vac_shop_health_index` cộng giá trị ngày D (coalesce cả hai về 0).
- Danh sách shop ngày D (mỗi shop 1 dòng, user 2026-11-09) = hợp (distinct, bỏ `shop_code` NULL) của: (1) tháng trước: shop có dòng HI hoặc CS ở ngày cuối tháng trước, shop có target tháng trước trong T; (2) tháng này: shop có dòng HI hoặc CS từ ngày 1 đến D-1, shop có target tháng của D trong T; (3) ngày D: shop có bán, trả hoặc tiêm trong ngày D (`sales_agg` FULL OUTER JOIN `injection_agg` theo `shop_code`). Sau đó chỉ giữ shop có trong `dim_shop` với `shop_type` là VACCINE hoặc BO (áp dụng cho cả shop có phát sinh ngày D). Phần phát sinh ngày D, MTD và target LEFT JOIN vào danh sách này: shop không phát sinh ngày D thì mọi chỉ số ngày D = 0; shop chưa có MTD thì MTD = giá trị ngày D; shop không có target tháng của D thì các cột target = 0.
- `order_attribute` 4 / 5 = đơn mẹ / đơn con: doanh thu và số đơn tính TB bill (`avgbill_bill_revenue`, `avgbill_count_bill`) bỏ `order_attribute = 5`; doanh thu, số đơn (`d_count_bill`, `d_count_bill_package`), khách và số lượng bỏ `order_attribute = 4` (2026-10-30). `order_attribute` NULL coi là 0.
- Primary key `id = concat_ws('_', shop_code, D)`; upsert theo `primary_checksum`.
- Mọi tỷ lệ / %HT = **0** khi mẫu số = 0 hoặc NULL (techlead 2026-10-26). Shop không có dòng trong `vac_dw.dim_vaccine_shop_target` thì các cột target = 0 và %HT = 0. Gồm cả `d_customer_vs_d7_pct` = 0 khi `d7_customer = 0` (vd shop chưa mở ngày D-7; techlead / BU 2026-10-26). Ngoại lệ: `push_date_time` = NULL (bỏ qua).
- Cột doanh thu (gồm TB bill và target doanh thu): `decimal(19,6)`. Cột % (`*_pct`, target %): double, làm tròn 2 chữ số thập phân `round(x, 2)`; % tính từ % khác (`target_customer_child_completion_pct`) dùng giá trị chưa làm tròn, chỉ làm tròn kết quả cuối.

#### Nguồn dữ liệu (alias)

| Alias | Bảng | Vai trò | Filter |
| --- | --- | --- | --- |
| S | `vac_dw.stream_fact_vaccine_sales_order_detail` | Sổ bán trong ngày | `is_test=false`, ngày hoàn tất (`order_completion_date`) = D (không lọc order\_type) |
| R | `vac_dw.stream_fact_vaccine_returned_order_detail` | Sổ trả trong ngày | `is_test=false`, ngày trả (`return_date`) = D |
| VR | `vac_dw.stream_fact_vaccine_record` | Sổ tiêm trong ngày | `is_test=false`, ngày tiêm = D (chưa lọc is\_returned) |
| PR | `vac_dw.dim_vaccine_product` | Danh mục vaccine (SCD2), cờ hot | phiên bản hiện hành `current_flag='Y'` (mỗi sku 1 dòng); hot là `product_classification='1'` |
| dim\_shop | `lc_dw.dim_shop` | Shop / vùng | `shop_type LIKE '%"VACCINE"%' OR shop_type LIKE '%"BO"%'` để lọc danh sách shop ngày D; không lọc status. Lấy thông tin shop cho các shop trong danh sách |
| T | `vac_dw.dim_vaccine_shop_target` | Target theo shop/tháng | `year=year(D)`, `month=month(D)`; riêng danh sách shop lấy thêm tháng trước (year / month của ngày cuối tháng trước) |
| HI | `vac_serving.agg_vac_shop_health_index` | MTD đến D-1 | `date_key BETWEEN yyyyMM01 AND D-1`; riêng danh sách shop lấy thêm `date_key` = ngày cuối tháng trước |
| CS | `vac_serving.agg_vac_customer_summary_by_shop` | MTD khách tiêm đến D-1 | `year_month_key=yyyyMM(D)`, `date_key<D`; nhi là `age_group_code='0002'`; riêng danh sách shop lấy thêm `date_key` = ngày cuối tháng trước |
| S7 | `vac_dw.fact_vaccine_sales_order_detail` | Sổ bán D-7 (khách mua D-7) | `is_test=false`, `order_completion_date` trong \[D-7 00:00, D-7 + giờ chạy job) (giờ chạy = giờ phút giây của `insert_date`, giờ VN; chạy lại ngày quá khứ thì lấy cả ngày D-7) |
| R7 | `vac_dw.fact_vaccine_returned_order_detail` | Đơn trả toàn phần D-7 | `is_test=false`, `order_status = 3` (trả toàn phần), `return_date` cùng khoảng với S7 |

#### Schema

| Cột | Kiểu | Công thức |
| --- | --- | --- |
| shop\_code | string | PK, `shop_code` |
| shop\_name / short\_name | string | `dim_shop.name` / `dim_shop.short_name` |
| area\_code / area\_name | string | `dim_shop.area` / `dim_shop.area_name` |
| region\_code / region\_name | string | `dim_shop.region` / `dim_shop.region_name` |
| date | date | PK, `D` |
| date\_key | int | `CAST(DATE_FORMAT(D,'yyyyMMdd') AS INT)` |
| d\_revenue | decimal(19,6) | `SUM(line_amount)` khi `order_attribute <> 4` (NET bán trừ trả, trả trừ vào shop đã bán) |
| mtd\_revenue | decimal(19,6) | `HI.mtd_revenue` ở dòng cuối của shop từ ngày 1 đến D-1 (HI chỉ có dòng vào ngày shop phát sinh) + `d_revenue` (coalesce về 0) |
| avgbill\_bill\_revenue | decimal(19,6) | Doanh thu tính TB bill: `SUM(line_amount)` khi `order_attribute <> 5` (NET bán trừ trả). TB bill cấp vùng / toàn quốc = `SUM(avgbill_bill_revenue) / SUM(avgbill_count_bill)` |
| avgbill\_count\_bill | long | Số đơn tính TB bill: `bill_ban - bill_full_return` (có thể âm vào ngày chỉ có trả, giống `CS.qty_order`), đếm distinct order\_code có `order_attribute <> 5` và `is_paid_order = 1` (bỏ đơn 0đ và đơn chỉ có SKU dịch vụ, giống `CS.qty_order`); trả toàn phần xét theo cả đơn (đơn có dòng `is_full_return=1` trong D), trừ theo ngày trả |
| d\_avg\_bill | decimal(19,6) | `avgbill_bill_revenue / avgbill_count_bill` (cả tử và mẫu đều bỏ `order_attribute = 5`; mẫu chỉ đếm đơn có tiền); = 0 khi `avgbill_bill_revenue < 0` hoặc `avgbill_count_bill < 0` (TB bill không âm) |
| d\_retail\_revenue | decimal(19,6) | `SUM(line_amount)` khi `order_attribute <> 4 AND package_type='LE'` |
| d\_package\_revenue | decimal(19,6) | `SUM(line_amount)` khi `order_attribute <> 4 AND package_type='GOI'` |
| d\_package\_revenue\_pct | double | `d_package_revenue / d_revenue x 100` |
| d\_package\_bill\_pct | double | `d_count_bill_package / d_count_bill x 100` (theo số đơn) |
| d\_package\_customer\_pct | double | Tỷ lệ khách mua gói (%Gói theo BRD): `d_package_customer / d_customer_buy x 100`; mẫu = 0 thì = 0 |
| d\_revenue\_hot | decimal(19,6) | `SUM(line_amount)` khi `order_attribute <> 4 AND is_hot=1` |
| mtd\_revenue\_hot | decimal(19,6) | `SUM(HI.hot_revenue)` từ ngày 1 đến D-1 + `d_revenue_hot` (coalesce về 0) |
| d\_revenue\_hot\_pct | double | `d_revenue_hot / d_revenue x 100` |
| mtd\_revenue\_hot\_pct | double | `mtd_revenue_hot / mtd_revenue x 100` |
| d\_count\_bill | long | `bill_ban - bill_full_return` (có thể âm vào ngày chỉ có trả, giống `HI.total_orders`), đếm distinct order\_code có `order_attribute <> 4` trên dòng không phải SKU dịch vụ (đơn chỉ có SKU dịch vụ không tính); trả toàn phần xét theo cả đơn (đơn có dòng `is_full_return=1` trong D), trừ theo ngày trả |
| d\_count\_bill\_package | long | như d\_count\_bill (`order_attribute <> 4`, bỏ dòng SKU dịch vụ), lọc thêm `package_type='GOI'` |
| d\_target\_avg\_bill | decimal(19,6) | `T.target_tb_bill` |
| d\_avg\_bill\_completion\_pct | double | `d_avg_bill / d_target_avg_bill x 100` |
| d\_customer\_buy | long | `COUNT(DISTINCT lcv_id)` khách bán (`order_attribute <> 4`), chỉ trừ khi trả toàn phần cùng ngày D |
| d7\_customer | long | như d\_customer\_buy trên D-7 đến cùng giờ chạy: `COUNT(DISTINCT S7.lcv_id)` với `order_attribute <> 4`, bỏ đơn có trong R7 (theo `order_code`). Vd job chạy 11:04 ngày 28/10 thì đếm 21/10 từ 00:00 đến 11:04 |
| d\_customer\_vs\_d7\_pct | double | `(d_customer_buy - d7_customer) / d7_customer x 100` |
| d\_package\_customer | long | như d\_customer\_buy, thêm `package_type='GOI'` |
| d\_customer\_child\_count | long | như d\_customer\_buy, thêm `S.age_group_code = '0002'` (0-2 tuổi; `age_group_code` NULL thì không tính là nhi) |
| d\_customer\_injected | long | `COUNT(DISTINCT VR.lcv_id)` (chưa loại mũi đã trả) |
| d\_customer\_injected\_child | long | `COUNT(DISTINCT VR.lcv_id)` với `VR.age_group_code = '0002'` (0-2 tuổi; `age_group_code` NULL thì không tính là nhi) |
| mtd\_customer\_injected | long | `SUM(CS.qty_customer_vaccinated)` với `year_month_key = yyyyMM(D)` và `date_key < D`, cộng `d_customer_injected` (coalesce về 0; cộng theo ngày, khách 2 ngày khác nhau đếm 2 lần) |
| mtd\_customer\_injected\_child | long | `SUM(CS.qty_customer_vaccinated)` khi `CS.age_group_code='0002'`, cùng điều kiện ngày như trên, cộng `d_customer_injected_child` |
| d\_customer\_child\_pct | double | `d_customer_child_count / d_customer_buy x 100` (mẫu số là toàn bộ khách mua, gồm khách không rõ tuổi; user 2026-11-09) |
| d\_customer\_injected\_child\_pct | double | `d_customer_injected_child / d_customer_injected x 100` (mẫu số là toàn bộ khách tiêm, gồm khách không rõ tuổi; user 2026-11-09) |
| mtd\_customer\_injected\_child\_pct | double | `mtd_customer_injected_child / mtd_customer_injected x 100` |
| d\_quantity | long | `SUM(line_qty)` khi `order_attribute <> 4` (bán trừ trả trong D) |
| d\_injection\_count | long | `COUNT(DISTINCT VR.attachment_code)` (chưa loại mũi đã trả) |
| d\_injection\_coefficient | double | `d_injection_count / d_customer_injected` |
| d\_target\_revenue | decimal(19,6) | target theo thứ của D: T7 là target\_thu\_7, CN là target\_chu\_nhat, còn lại target\_trong\_tuan |
| d\_target\_revenue\_completion\_pct | double | `d_revenue / d_target_revenue x 100` |
| d\_target\_revenue\_hot | decimal(19,6) | target hot theo thứ: T7 / CN / ngày thường |
| d\_target\_revenue\_hot\_completion\_pct | double | `d_revenue_hot / d_target_revenue_hot x 100` |
| mtd\_target\_revenue | decimal(19,6) | tổng target ngày (ngày 1 đến D): (#ngày thường x target\_trong\_tuan)+(#T7 x target\_thu\_7)+(#CN x target\_chu\_nhat) |
| mtd\_target\_revenue\_completion\_pct | double | `mtd_revenue / mtd_target_revenue x 100` |
| mtd\_target\_revenue\_hot | decimal(19,6) | tổng target hot ngày (ngày 1 đến D), tương tự mtd\_target\_revenue |
| mtd\_target\_revenue\_hot\_completion\_pct | double | `mtd_revenue_hot / mtd_target_revenue_hot x 100` |
| m\_target\_revenue | decimal(19,6) | `T.target_sales` (target cả tháng) |
| m\_target\_revenue\_completion\_pct | double | `mtd_revenue / m_target_revenue x 100` (cấp vùng/toàn quốc: SUM(mtd)/SUM(target), không trung bình % shop) |
| m\_target\_revenue\_hot | decimal(19,6) | `T.target_sales_hot` |
| m\_target\_revenue\_hot\_completion\_pct | double | `mtd_revenue_hot / m_target_revenue_hot x 100` (cấp vùng/toàn quốc: SUM(mtd)/SUM(target)) |
| target\_customer\_child | double | `T.target_child_customer` (đơn vị %) |
| target\_customer\_child\_completion\_pct | double | `d_customer_injected_child_pct / target_customer_child x 100` |
| target\_package\_bill\_pct | double | `T.target_package_order` (đơn vị %) |
| target\_count\_bill\_package\_completion\_pct | double | `d_count_bill_package / d_count_bill x 100` (cùng giá trị với d\_package\_bill\_pct) |
| etl\_date | timestamp | `get_current_timestamp()` (giờ VN) |
| etl\_by | string | `'Databricks'` |
| primary\_checksum | string | `md5(id)` |
| record\_checksum | string | `md5` của tất cả cột business |

#### Định nghĩa dùng chung trong công thức

- `line_amount` = bán là `S.amount_after_discount`; trả là `-1 * R.return_amount_after_discount`.
- `line_qty` = bán là `S.quantity`; trả là `-1 * R.return_quantity`.
- `shop_code` theo trans = bán là `S.shop_code`; trả là `R.shop_order_code` (shop đã bán).
- `package_type` = bán lấy `S.package_type`; trả lấy `R.package_type`.
- `is_hot` = 1 khi `PR.product_classification='1'`, dùng phiên bản PR hiện hành (`current_flag='Y'`).
- SKU dịch vụ = `sku IN ('00049432', '00046378')` (phí gia hạn, phí lưu trữ); `sku` NULL coi là không phải dịch vụ.
- `is_paid_order` (đơn có tiền) = 1 khi `SUM(ABS(line_amount))` trên các dòng không phải SKU dịch vụ của đơn (theo `order_code`, dòng bán và trả trong D) <> 0; đơn 0đ và đơn chỉ có SKU dịch vụ = 0.
- Chỉ số khách (`d_customer_buy`, `d_package_customer`, `d_customer_child_count`) tính theo đơn: mỗi đơn 1 khách (`lcv_id` khác NULL của đơn), 1 shop; đơn trả toàn phần trong D không tính khách.
- Khách nhi (0-2 tuổi) = `age_group_code = '0002'` trên dòng fact (S / R cho khách mua, VR cho khách tiêm; nhóm tuổi do nguồn tính tại thời điểm giao dịch / tiêm; cùng mã với CS). `age_group_code` NULL thì không rõ tuổi: không tính là nhi nhưng vẫn nằm trong mẫu số tỷ trọng nhi (`d_customer_buy` / `d_customer_injected`).
- `D` = `reportDate` hoặc ngày hiện tại giờ VN (`get_current_timestamp()`).
- Tên cột theo chuẩn `stream_agg_lab_shop_daily` (tiền tố `d_` / `mtd_`).

### 3.7. EHO view (serving, đẩy Elasticsearch)

VIEW dựa trên `vac_serving.stream_agg_vac_shop_daily`, chuẩn hoá/định dạng cột rồi **đẩy sang Elasticsearch** bằng `write_to_es`.

**Chi tiết:**

- Notebook đặt ở `serving/elastic_search/`.
- Tham số widget: `table_name`, `index_name`, `es_env`, `business_line`, `batch_size`; `load_type = 'upsert'`.
- Chuẩn hoá cột ví dụ `date_format(date,'yyyy-MM-dd')`, cast kiểu phù hợp index.
- Không tạo bảng vật lý mới ngoài index ES; nguồn số liệu giữ nguyên ở `vac_serving.stream_agg_vac_shop_daily`.