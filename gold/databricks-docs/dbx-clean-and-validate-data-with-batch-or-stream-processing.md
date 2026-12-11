---
topic: databricks-docs
sources: [dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s0-s9]
updated: 2026-11-30
---

# Clean and validate data with batch or stream processing

Trang tài liệu chính thức Databricks (AWS): Clean and validate data on Databricks using schema enforcement, table constraints, Lakeflow pipelines expectations, data monitoring, and custom business logic. Bài giữ nguyên nội dung gốc (tiếng Anh) của 10 mục, gồm 4 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s0]

Cleaning and validating data is essential for ensuring the quality of data assets in a lakehouse. Databricks provides several features for data quality, along with patterns for defining your own custom rules.

## Schema enforcement on Databricks   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s1]

Delta Lake provides semantics to enforce schema and constraint checks on write, which provides guarantees around data quality for tables in a lakehouse.

Schema enforcement ensures that data written to a table adheres to a predefined schema. Schema validation rules vary by operation. See [Schema enforcement](https://docs.databricks.com/aws/en/tables/schema-enforcement).

To handle schema evolution, Delta provides mechanisms for making schema changes and evolving tables. It is important to carefully consider when to use schema evolution to avoid dropped fields or failed pipelines. For details on manually or automatically updating schemas, see [Update table schemas with schema evolution](https://docs.databricks.com/aws/en/tables/update-schema).

## Table constraints   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s2]

Constraints can take the form of informational primary key and foreign key constraints, or enforced constraints. See [ADD CONSTRAINT clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table-add-constraint).

Table constraints on Databricks are either enforced or informational.

Enforced constraints include `NOT NULL` and `CHECK` constraints.

Informational constraints include primary key and foreign key constraints.

See [Constraints on Databricks](https://docs.databricks.com/aws/en/tables/constraints).

### Deal with null or missing values   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s3]

**NOT NULL** can be enforced on Delta tables. It can only be enabled on an existing table if no existing records in the column are null, and prevents new records with null values from being inserted into a table.

### Pattern enforcement   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s4]

Regular expressions (regex) can be used to enforce expected patterns in a data field. This is particularly useful when dealing with textual data that needs to adhere to specific formats or patterns.

To enforce a pattern using regex, you can use the `REGEXP` or `RLIKE` functions in SQL. These functions allow you to match a data field against a specified regex pattern.

Here's an example of how to use the `CHECK` constraint with regex for pattern enforcement in SQL:

```sql
CREATE TABLE table_name (
  column_name STRING CHECK (column_name REGEXP '^[A-Za-z0-9]+$')
);
```

### Value enforcement   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s5]

Constraints can be used to enforce value ranges on columns in a table. This ensures that only valid values within the specified range are allowed to be inserted or updated.

To enforce a value range constraint, you can use the `CHECK` constraint in SQL. The `CHECK` constraint allows you to define a condition that must be true for every row in the table.

Here's an example of how to use the `CHECK` constraint to enforce a value range on a column:

```sql
CREATE TABLE table_name (
  column_name INT CHECK (column_name >= 0 AND column_name <= 100)
);
```

## Define and configure expectations using Lakeflow pipelines   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s6]

Lakeflow pipelines allow you to define expectations when declaring materialized views or streaming tables. You can choose to configure expectations to warn you about violations, drop violating records, or fail workloads based on violations. See [Manage data quality with pipeline expectations](https://docs.databricks.com/aws/en/ldp/expectations).

## Data monitoring   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s7]

Databricks provides data quality monitoring services, which let you monitor the statistical properties and quality of the data in all of the tables in your account. See [Data profiling](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/).

## Cast data types   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s8]

When inserting or updating data in a table, Databricks casts data types when it can do so safely without losing information.

See the following articles for details about casting behaviors:

- [`cast` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/cast)
- [SQL data type rules](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-datatype-rules)
- [ANSI compliance in Databricks Runtime](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-ansi-compliance)

## Custom business logic   ^[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing#s9]

You can use filters and `WHERE` clauses to define custom logic that quarantines bad records and prevents them from propagating to downstream tables. `CASE WHEN ... ELSE` clauses allow you to define conditional logic to gracefully apply business logic to records that violate expectations in predictable ways.

```sql
DECLARE current_time = now()

INSERT INTO silver_table
  SELECT * FROM bronze_table
  WHERE event_timestamp <= current_time AND quantity >= 0;

-- Also quarantine NULLs, which the silver filter rejects, so every row lands in exactly one table.
INSERT INTO quarantine_table
  SELECT * FROM bronze_table
  WHERE event_timestamp IS NULL OR quantity IS NULL
    OR event_timestamp > current_time OR quantity < 0;
```

> [!note]
> Databricks recommends always processing filtered data as a separate write operation, especially when using Structured Streaming. Using `.foreachBatch` to write to multiple tables can lead to inconsistent results.

For example, you might have an upstream system that isn't capable of encoding `NULL` values, and so the placeholder value `-1` is used to represent missing data. Rather than writing custom logic for all downstream queries in Databricks to ignore records containing `-1`, you could use a case when statement to dynamically replace these records as a transformation.

```sql
INSERT INTO silver_table
  SELECT
    * EXCEPT weight,
    CASE
      WHEN weight = -1 THEN NULL
      ELSE weight
    END AS weight
  FROM bronze_table;
```

## Liên kết
- [[#Table constraints]] **DETAILS** → [[#Deal with null or missing values]] — mục con *Deal with null or missing values*
- [[#Table constraints]] **DETAILS** → [[#Pattern enforcement]] — mục con *Pattern enforcement*
- [[#Table constraints]] **DETAILS** → [[#Value enforcement]] — mục con *Value enforcement*

## Liên quan
- [[dbx-schema-enforcement]] — trang gốc có link tới trang *Schema enforcement*
- [[dbx-update-table-schemas-with-schema-evolution]] — trang gốc có link tới trang *Update table schemas with schema evolution*
- [[dbx-constraints-on-databricks]] — trang gốc có link tới trang *Constraints on Databricks*
- [[dbx-manage-data-quality-with-pipeline-expectations]] — trang gốc có link tới trang *Manage data quality with pipeline expectations*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-clean-and-validate-data-with-batch-or-stream-processing]] (silver) — https://docs.databricks.com/aws/en/transform/validate
