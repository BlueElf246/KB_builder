---
doc_id: dbxdoc-expectation-recommendations-and-advanced-patterns
title: "Expectation recommendations and advanced patterns"
bronze: "bronze/databricks-docs-de-associate/Expectation recommendations and advanced patterns.md"
bronze_sha1: d3b6c84a0399
source_url: https://docs.databricks.com/aws/en/ldp/expectation-patterns
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Expectation recommendations and advanced patterns

Trang tài liệu chính thức Databricks (AWS). Advanced expectation patterns in Lakeflow pipelines: reusable rules, row count and primary key checks, schema evolution, and quarantining invalid records. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Data quality và rule validate cho Silver/Gold" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Advanced expectation patterns combine expectations across multiple datasets to enforce data quality at scale. | [[dbx-expectation-recommendations-and-advanced-patterns#Giới thiệu]] |
| s1 | Portable and reusable expectations | L17-154 | prose, table, callout, code:sql, code:python×3 | Databricks recommends the following best practices when implementing expectations to improve portability and reduce maintenance burdens: The following examples demonstrate using a Delta table or dictionary to create… Contains table columns Recommendation, Impact; code sql, python×3. | [[dbx-expectation-recommendations-and-advanced-patterns#Portable and reusable expectations]] |
| s2 | Validation tables and pipeline control flow | L155-164 | prose, list | Some patterns in this section, such as row count validation and primary key uniqueness, define a separate dataset, a *validation table*, that checks a property across other tables and uses expect_or_fail to surface… | [[dbx-expectation-recommendations-and-advanced-patterns#Validation tables and pipeline control flow]] |
| s3 | Row count validation | L165-196 | prose, image, code:python, code:sql | The following example validates row count equality between table_a and table_b to check that no data is lost during transformations: *Python *SQL Contains code python, sql. | [[dbx-expectation-recommendations-and-advanced-patterns#Row count validation]] |
| s4 | Missing record detection | L197-236 | prose, image, code:python, code:sql | The following example validates that all expected records are present in the report table: *Python *SQL Contains code python, sql. | [[dbx-expectation-recommendations-and-advanced-patterns#Missing record detection]] |
| s5 | Primary key uniqueness | L237-271 | prose, image, code:python, code:sql | The following example validates primary key constraints across tables: *Python *SQL Contains code python, sql. | [[dbx-expectation-recommendations-and-advanced-patterns#Primary key uniqueness]] |
| s6 | Schema evolution pattern | L272-311 | prose, image, code:python, code:sql | The following example shows how to handle schema evolution for additional columns. Contains code python, sql. | [[dbx-expectation-recommendations-and-advanced-patterns#Schema evolution pattern]] |
| s7 | Range-based validation pattern | L312-368 | prose, image, code:python, code:sql | The following example demonstrates how to validate new data points against historical statistical ranges, helping identify outliers and anomalies in your data flow: *Python *SQL Contains code python, sql. | [[dbx-expectation-recommendations-and-advanced-patterns#Range-based validation pattern]] |
| s8 | Quarantine invalid records | L369-437 | prose, image, code:python, code:sql | This pattern combines expectations with private tables and views to track data quality metrics during pipeline updates and enable separate processing paths for valid and invalid records in downstream operations. Contains code python, sql. | [[dbx-expectation-recommendations-and-advanced-patterns#Quarantine invalid records]] |
