---
topic: databricks-docs
sources: [dbxdoc-data-modeling#s0-s6]
updated: 2026-11-30
---

# Data modeling

Trang tài liệu chính thức Databricks (AWS): Data modeling on Databricks: how transactions, keys, joins, and normalization affect query performance, compute, and storage costs for Delta tables. Bài giữ nguyên nội dung gốc (tiếng Anh) của 7 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-data-modeling#s0]

Data modeling decisions depend on how your organization and workloads use tables, and the model you choose affects query performance, compute costs, and storage costs. This page covers the Databricks behaviors that influence data modeling, for users setting up new tables or authoring ETL workloads.

> [!important]
> This article exclusively applies to tables backed by Delta Lake, which includes all Unity Catalog managed tables.
> 
> You can use Databricks to query other external data sources, including tables registered with Lakehouse Federation. Each external data source has different limitations, semantics, and transactional guarantees. See [Query data](https://docs.databricks.com/aws/en/query/).

## Database management concepts   ^[dbxdoc-data-modeling#s1]

A lakehouse built with Databricks shares many components and concepts with other enterprise data warehousing systems. Consider the following concepts and features while designing your data model.

### Transactions on Databricks   ^[dbxdoc-data-modeling#s2]

By default, Databricks scopes transactions to individual tables. For data modeling workloads, this translates to having to perform multiple independent transactions when ingesting a source record requires inserting or updating rows into two or more tables. Each of these transactions can succeed or fail independent of other transactions, and downstream queries need to be tolerant of state mismatch due to failed or delayed transactions.

Tables with [catalog commits](https://docs.databricks.com/aws/en/tables/features/catalog-commits) enabled can participate in transactions that span multiple statements and multiple tables. See [Transactions](https://docs.databricks.com/aws/en/transactions/).

### Primary and foreign keys on Databricks   ^[dbxdoc-data-modeling#s3]

Primary and foreign keys are informational and not enforced. This model is common in many enterprise cloud-based database systems, but differs from many traditional relational database systems. See [Constraints on Databricks](https://docs.databricks.com/aws/en/tables/constraints).

### Joins on Databricks   ^[dbxdoc-data-modeling#s4]

Joins can introduce processing bottlenecks in any database design. When processing data on Databricks, the query optimizer seeks to optimize the plan for joins, but can struggle when an individual query must join results from many tables. The optimizer can also fail to skip records in a table when filter parameters are on a field in another table, which can result in a full table scan.

See [Work with joins on Databricks](https://docs.databricks.com/aws/en/transform/join).

> [!note]
> You can use materialized views to incrementally compute the results for some join operations, but other joins are not compatible with materialized views. See [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views).

### Working with nested and complex data types   ^[dbxdoc-data-modeling#s5]

Databricks supports working with semi-structured data sources including JSON, Avro, and Protobuf, and storing complex data as structs, JSON strings, and maps and arrays. See [Model semi-structured data](https://docs.databricks.com/aws/en/semi-structured/).

### Normalized data models   ^[dbxdoc-data-modeling#s6]

Databricks can work well with any data model. If you have an existing data model that you need to query from or migrate to Databricks, you should evaluate performance before rearchitecting your data.

If you are architecting a new lakehouse or adding datasets to an existing environment, Databricks recommends against using a heavily normalized model such as third normal form (3NF).

Models like the star schema or snowflake schema perform well on Databricks, as there are fewer joins present in standard queries and fewer keys to keep in sync. In addition, having more data fields in a single table allows the query optimizer to skip large amounts of data using file-level statistics. For more on data skipping, see [Data skipping](https://docs.databricks.com/aws/en/tables/data-skipping).

## Liên kết
- [[#Database management concepts]] **DETAILS** → [[#Transactions on Databricks]] — mục con *Transactions on Databricks*
- [[#Database management concepts]] **DETAILS** → [[#Primary and foreign keys on Databricks]] — mục con *Primary and foreign keys on Databricks*
- [[#Database management concepts]] **DETAILS** → [[#Joins on Databricks]] — mục con *Joins on Databricks*
- [[#Database management concepts]] **DETAILS** → [[#Working with nested and complex data types]] — mục con *Working with nested and complex data types*
- [[#Database management concepts]] **DETAILS** → [[#Normalized data models]] — mục con *Normalized data models*

## Liên quan
- [[dbx-constraints-on-databricks]] — trang gốc có link tới trang *Constraints on Databricks*
- [[dbx-work-with-joins-on-databricks]] — trang gốc có link tới trang *Work with joins on Databricks*
- [[dbx-materialized-views]] — trang gốc có link tới trang *Materialized views*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-data-modeling]] (silver) — https://docs.databricks.com/aws/en/transform/data-modeling
