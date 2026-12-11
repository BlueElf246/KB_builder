---
topic: databricks-docs
sources: [dbxdoc-what-are-tables-in-databricks#s0]
updated: 2026-11-30
---

# What are tables in Databricks?

Trang tài liệu chính thức Databricks (AWS): Learn about the different table types that Databricks supports. Bài giữ nguyên nội dung gốc (tiếng Anh) của 1 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-what-are-tables-in-databricks#s0]

In Databricks, a table is a structured collection of data stored within a schema. Tables are used to store, query, and manage data using SQL or Spark. The default table type is a Unity Catalog managed table, which uses Delta Lake for reliable data storage.

Databricks supports three main table types, each with different ownership and data management characteristics:

| Table type | Description | Managed by | Write support |
| --- | --- | --- | --- |
| [Managed](https://docs.databricks.com/aws/en/tables/managed) | Databricks manages both metadata and data files. | Unity Catalog | Yes |
| [External](https://docs.databricks.com/aws/en/tables/external) | Metadata is in Databricks, data is stored externally. | None or Unity Catalog | Yes |
| [Foreign](https://docs.databricks.com/aws/en/tables/foreign) | References read-only data in external systems via federation. | External system | No |
| [Temporary](https://docs.databricks.com/aws/en/tables/temporary-tables) | Session-scoped tables for intermediate data storage. | None (session-scoped) | Yes |

For most use cases, Databricks recommends using managed tables.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] — trang gốc có link tới trang *Unity Catalog managed tables for Delta Lake and Apache Iceberg*
- [[dbx-work-with-external-tables]] — trang gốc có link tới trang *Work with external tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-what-are-tables-in-databricks]] (silver) — https://docs.databricks.com/aws/en/tables/table-overview
