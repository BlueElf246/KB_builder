---
doc_id: choosing-between-a-materialized-view-and-a-job-maintained-delta-table-for-an-expensive-sql-query
title: "Choosing between a materialized view and a job-maintained Delta table for an expensive SQL query"
bronze: "bronze/Choosing between a materialized view and a job-maintained Delta table for an expensive SQL query.md"
bronze_sha1: ff5064fe8a3b
source_url: https://community.databricks.com/t5/data-engineering/choosing-between-a-materialized-view-and-a-job-maintained-delta/td-p/168752
doc_type: article
topic: databricks-docs
topics_secondary: [data-engineering-fundamentals]
language: en
indexed: 2026-12-08
---

# Choosing between a materialized view and a job-maintained Delta table for an expensive SQL query

Thread hỏi đáp trên Databricks Community (Hans Mueller, 2026-09-16): một view chạy 3 phút, nhiều query downstream join vào nó, dữ liệu đơn hàng cập nhật trong ngày, cần refresh 1-3 lần/ngày. Hai câu trả lời so sánh 4 hướng (view thường, materialized view, Delta table dựng lại bằng job, Delta table incremental bằng INSERT/MERGE) và đề xuất bắt đầu bằng MV rồi đo refresh history.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L12-76 | prose, list, code:markup | Câu hỏi về view 5 nguồn chạy khoảng 3 phút, refresh 1-3 lần/ngày, với 4 hướng (view thường, MV theo lịch, Delta table dựng lại bằng job, Delta table incremental INSERT/MERGE). Hai câu trả lời, trong đó có của Aayush Sharma: Enzyme và refresh history Incremental/Complete, `EXPLAIN CREATE MATERIALIZED VIEW`, ba thuộc tính `delta.enableDeletionVectors`, `delta.enableRowTracking`, `delta.enableChangeDataFeed`, chính sách AUTO, kế hoạch chọn MV hay MERGE. | [[mv-vs-job-maintained-delta-table#Câu hỏi và bốn hướng đang cân nhắc]] |
