---
doc_id: dbxdoc-materialized-views
title: "Materialized views"
bronze: "bronze/Materialized views  Databricks on AWS.md"
bronze_sha1: 7412badeab08
source_url: https://docs.databricks.com/aws/en/ldp/concepts/materialized-views
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-08
---

# Materialized views

Trang tài liệu chính thức Databricks (AWS). A materialized view in Lakeflow pipelines caches query results and refreshes them incrementally, for transformations and aggregations reused by many datasets. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L11-26 | prose, list | Like standard views, materialized views are the results of a query and you access them the same way you would a table. | [[dbx-materialized-views#Giới thiệu]] |
| s1 | How materialized views work | L27-65 | prose, image, callout, list, code:python | MV do một pipeline duy nhất định nghĩa và cập nhật, metadata lưu trong Unity Catalog, dữ liệu cache trong cloud storage và catalog `__databricks_internal`. Bản clip này mất khối SQL của ví dụ `regional_sales` (chỉ còn nhãn tab Python/SQL và code Python) và hai callout bị vỡ thành `[!-secondary]`. | [[dbx-materialized-views#How materialized views work]] |
| s2 | Automatic incremental updates | L66-76 | prose, image | Khi pipeline chạy, MV tự cập nhật, thường theo kiểu incremental và chỉ serverless mới có; trên classic compute MV tính lại toàn bộ mỗi lần. Ví dụ `sales_report` join `clean_customers` với `clean_transactions`: chèn 200 dòng và sửa 5.000 dòng thì chỉ cập nhật 3 dòng. | [[dbx-materialized-views#Automatic incremental updates]] |
| s3 | Materialized view limitations | L77-87 | prose, list | Materialized views have the following limitations: Since updates create correct queries, some changes to inputs will require a full recomputation of a materialized view, which can be expensive. | [[dbx-materialized-views#Materialized view limitations]] |
| s4 | Additional resources | L88-92 | list | Incremental refresh for materialized views; Use standalone materialized views; Monitor standalone materialized views | [[dbx-materialized-views#Additional resources]] |

## Phiên bản bronze cũ

```yaml
superseded:
  - bronze: "bronze/_superseded/dbxdoc-materialized-views/Materialized views.md"
    bronze_sha1: d9e70b6d52cb
    note: "clip 2026-11-30"
```
