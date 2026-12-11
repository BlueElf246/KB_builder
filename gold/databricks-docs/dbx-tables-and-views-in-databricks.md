---
topic: databricks-docs
sources: [dbxdoc-tables-and-views-in-databricks#s0-s5]
updated: 2026-11-30
---

# Tables and views in Databricks

Trang tài liệu chính thức Databricks (AWS): Compare tables, views, materialized views, and streaming tables in Databricks: how each stores and serves data, and when to use each one. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-tables-and-views-in-databricks#s0]

Tables, views, materialized views, and streaming tables are the core data objects for data engineering in Databricks, each with different storage and refresh behavior.

## Table   ^[dbxdoc-tables-and-views-in-databricks#s1]

A table is a structured dataset stored in a specific location. The default table type created in Databricks is a Unity Catalog managed table. Tables can be queried and manipulated using SQL commands or DataFrame APIs, supporting operations like `INSERT`, `UPDATE`, `DELETE`, and `MERGE INTO`. See [Databricks tables](https://docs.databricks.com/aws/en/tables/)

## View   ^[dbxdoc-tables-and-views-in-databricks#s2]

A view is a virtual table defined by a query that does not store data and can present data from one or more tables in a specific format or abstraction. Views are useful for simplifying complex queries, encapsulating business logic, and providing a consistent interface to the underlying data without duplicating storage. See [What is a view?](https://docs.databricks.com/aws/en/views/)

## Materialized view   ^[dbxdoc-tables-and-views-in-databricks#s3]

Similar to a view, a materialized view is defined by a query. However, unlike a view, a materialized view precomputes and stores the query's result. Queries can run faster against materialized view than views, but take up extra storage. You can use Databricks SQL to create and refresh a standalone materialized view or use Lakeflow pipelines to create and refresh one or more materialized views, streaming tables, and views. See [Use standalone materialized views](https://docs.databricks.com/aws/en/sql/mv-st/materialized) and [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views).

## Streaming table   ^[dbxdoc-tables-and-views-in-databricks#s4]

A streaming table is a type of Unity Catalog managed table that includes the processing logic using [flows](https://docs.databricks.com/aws/en/ldp/concepts/flows) to define it. You can use Databricks SQL to create and refresh a standalone streaming table or use Lakeflow pipelines to create and refresh one or more streaming tables, materialized views, and views. See [Use standalone streaming tables](https://docs.databricks.com/aws/en/sql/mv-st/streaming) and [Streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables).

## Materialized view vs. streaming table   ^[dbxdoc-tables-and-views-in-databricks#s5]

Materialized views and streaming tables are two common data objects used for data engineering. Materialized views use batch semantics and streaming tables use streaming semantics. For a comparison between batch and streaming, and considerations for choosing them for your data engineering workloads, see [Batch vs. streaming data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/batch-vs-streaming).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-what-is-a-view]] — trang gốc có link tới trang *What is a view?*
- [[dbx-materialized-views]] — trang gốc có link tới trang *Materialized views*
- [[dbx-streaming-tables]] — trang gốc có link tới trang *Streaming tables*
- [[dbx-batch-vs-streaming-data-processing-in-databricks]] — trang gốc có link tới trang *Batch vs. streaming data processing in Databricks*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-tables-and-views-in-databricks]] (silver) — https://docs.databricks.com/aws/en/data-engineering/tables-views
