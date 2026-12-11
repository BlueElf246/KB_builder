---
doc_id: dbxdoc-constraints-on-databricks
title: "Constraints on Databricks"
bronze: "bronze/databricks-docs-de-associate/Constraints on Databricks.md"
bronze_sha1: cc4e7f600ff8
source_url: https://docs.databricks.com/aws/en/tables/constraints
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Constraints on Databricks

Trang tài liệu chính thức Databricks (AWS). Delta Lake tables on Databricks support enforced constraints (`NOT NULL`, `CHECK`) that reject invalid data, and informational primary key, foreign key, and unique constraints for query optimization. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Data quality và rule validate cho Silver/Gold" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, list | Databricks supports standard SQL constraint management clauses: Enforced constraints verify data integrity before adding rows to a table. | [[dbx-constraints-on-databricks#Giới thiệu]] |
| s1 | Enforced constraints | L22-31 | prose, list, callout | When a constraint is violated, the transaction fails with an error. | [[dbx-constraints-on-databricks#Enforced constraints]] |
| s2 | › NOT NULL constraint | L32-57 | prose, code:sql | When you create a table, specify NOT NULL constraints in the schema. Contains code sql. | [[dbx-constraints-on-databricks#NOT NULL constraint]] |
| s3 | › CHECK constraint | L58-69 | prose, list | Manage CHECK constraints with the ALTER TABLE ADD CONSTRAINT and ALTER TABLE DROP CONSTRAINT commands. | [[dbx-constraints-on-databricks#CHECK constraint]] |
| s4 | › › Add to an existing table | L70-80 | prose, code:sql | The following example adds a CHECK constraint to the people_demo table created in the previous section, then drops it: See ALTER TABLE ADD CONSTRAINT and ALTER TABLE DROP CONSTRAINT. Contains code sql. | [[dbx-constraints-on-databricks#Add to an existing table]] |
| s5 | › › View check constraint table properties | L81-92 | prose, code:sql | Use the DESCRIBE DETAIL and SHOW TBLPROPERTIES commands to see a table's CHECK constraints. Contains code sql. | [[dbx-constraints-on-databricks#View check constraint table properties]] |
| s6 | › › Remove check constraints | L93-98 | prose | In Databricks Runtime 15.4 LTS and above, use the DROP FEATURE command to remove check constraints from a table and downgrade the table protocol. | [[dbx-constraints-on-databricks#Remove check constraints]] |
| s7 | Declare primary key, foreign key, and unique constraints | L99-107 | prose, list | Primary key, foreign key, and unique constraints are informational only and aren't enforced. | [[dbx-constraints-on-databricks#Declare primary key, foreign key, and unique constraints]] |
| s8 | › Add to new tables | L108-134 | prose, list, code:sql | Declare primary keys, foreign keys, and unique constraints as part of the table specification clause during table creation: CTAS statements don't support this constraint clause. Contains code sql. | [[dbx-constraints-on-databricks#Add to new tables]] |
| s9 | › Add to existing tables | L135-148 | prose, code:sql | Alternatively, add the same constraints to tables that already exist. Contains code sql. | [[dbx-constraints-on-databricks#Add to existing tables]] |
| s10 | Additional resources | L149-156 | list | ALTER TABLE; ADD CONSTRAINT; DROP CONSTRAINT; CONSTRAINT clause; Relationships between metric views | [[dbx-constraints-on-databricks#Additional resources]] |
