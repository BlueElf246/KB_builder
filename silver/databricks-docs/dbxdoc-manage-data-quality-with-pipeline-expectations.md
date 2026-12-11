---
doc_id: dbxdoc-manage-data-quality-with-pipeline-expectations
title: "Manage data quality with pipeline expectations"
bronze: "bronze/databricks-docs-de-associate/Manage data quality with pipeline expectations.md"
bronze_sha1: 45f139c5cda5
source_url: https://docs.databricks.com/aws/en/ldp/expectations
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Manage data quality with pipeline expectations

Trang tài liệu chính thức Databricks (AWS). Expectations in Lakeflow pipelines apply SQL constraints that validate data as it flows through a pipeline, and can warn, drop, or fail on invalid records. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Data quality và rule validate cho Silver/Gold" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, image | Use expectations to apply quality constraints that validate data as it flows through ETL pipelines. | [[dbx-manage-data-quality-with-pipeline-expectations#Giới thiệu]] |
| s1 | What are expectations? | L20-28 | prose, callout | Expectations are optional clauses in pipeline materialized view, streaming table, or view creation statements that apply data quality checks on each record passing through a query. | [[dbx-manage-data-quality-with-pipeline-expectations#What are expectations?]] |
| s2 | › Expectation name | L29-52 | prose, callout, code:python, code:sql | Each expectation must have a name, which is used as an identifier to track and monitor the expectation. Contains code python, sql. | [[dbx-manage-data-quality-with-pipeline-expectations#Expectation name]] |
| s3 | › Constraint to evaluate | L53-167 | prose, list, code:python×3, code:sql×3 | The constraint clause is a SQL conditional statement that must evaluate to true or false for each record. Contains code python×3, sql×3. | [[dbx-manage-data-quality-with-pipeline-expectations#Constraint to evaluate]] |
| s4 | › Action on invalid record | L168-179 | prose, table | You must specify an action to determine what happens when a record fails the validation check. Contains table columns Action, SQL syntax, Python syntax, Result. | [[dbx-manage-data-quality-with-pipeline-expectations#Action on invalid record]] |
| s5 | Expectation tracking metrics | L180-195 | prose, list, callout | You can see tracking metrics for warn or drop actions from the pipeline UI. | [[dbx-manage-data-quality-with-pipeline-expectations#Expectation tracking metrics]] |
| s6 | Retain invalid records | L196-211 | prose, code:python, code:sql | Retaining invalid records is the default behavior for expectations. Contains code python, sql. | [[dbx-manage-data-quality-with-pipeline-expectations#Retain invalid records]] |
| s7 | Drop invalid records | L212-227 | prose, code:python, code:sql | Use the expect_or_drop operator to prevent further processing of invalid records. Contains code python, sql. | [[dbx-manage-data-quality-with-pipeline-expectations#Drop invalid records]] |
| s8 | Fail on invalid records | L228-251 | prose, callout, image, code:python, code:sql | When invalid records are unacceptable, use the expect_or_fail operator to stop execution immediately when a record fails validation. Contains code python, sql. | [[dbx-manage-data-quality-with-pipeline-expectations#Fail on invalid records]] |
| s9 | › Troubleshooting failed updates from expectations | L252-261 | prose, code:console | When a pipeline fails because of an expectation violation, you must fix the pipeline code to handle the invalid data correctly before re-running the pipeline. Contains code console. | [[dbx-manage-data-quality-with-pipeline-expectations#Troubleshooting failed updates from expectations]] |
| s10 | Manage multiple expectations | L262-292 | prose, callout, image, code:python | While both SQL and Python support multiple expectations in a single dataset, only Python allows you to group multiple expectations and specify collective actions. Contains code python. | [[dbx-manage-data-quality-with-pipeline-expectations#Manage multiple expectations]] |
| s11 | Limitations | L293-306 | list | Because only streaming tables, materialized views, and temporary views support expectations, data quality metrics are supported only for these object types. | [[dbx-manage-data-quality-with-pipeline-expectations#Limitations]] |
