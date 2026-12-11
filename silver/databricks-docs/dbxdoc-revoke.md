---
doc_id: dbxdoc-revoke
title: "REVOKE"
bronze: "bronze/databricks-docs-de-associate/REVOKE.md"
bronze_sha1: 7d5143c311af
source_url: https://docs.databricks.com/aws/en/sql/language-manual/security-revoke
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# REVOKE

Trang tài liệu chính thức Databricks (AWS). Revoke an explicitly granted or denied privilege on a securable object with REVOKE in Databricks SQL and Databricks Runtime. Thuộc phần *Governance and Security* (15%), mục tiêu "Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, callout | *Applies to: check marked yes Databricks SQL check marked yes Databricks Runtime Revokes an *explicitly* granted or denied privilege on a securable object from a principal. | [[dbx-revoke#Giới thiệu]] |
| s1 | Syntax | L22-31 | code:text | Contains code text. | [[dbx-revoke#Syntax]] |
| s2 | Parameters | L32-44 | prose, list | privilege_types; This identifies one or more privileges to be revoked from the principal. | [[dbx-revoke#Parameters]] |
| s3 | Examples | L45-55 | prose, callout, code:sql | A REVOKE statement succeeds even if the specified privileges were not granted in the first place. Contains code sql. | [[dbx-revoke#Examples]] |
| s4 | Related articles | L56-62 | list | GRANT; REPAIR PRIVILEGES; REVOKE ON SHARE; SHOW GRANTS | [[dbx-revoke#Related articles]] |
