---
doc_id: dbxdoc-create-and-manage-row-filter-and-column-mask-policies
title: "Create and manage row filter and column mask policies"
bronze: "bronze/databricks-docs-de-associate/Create and manage row filter and column mask policies.md"
bronze_sha1: c1cbd6875bbd
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/policies
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Create and manage row filter and column mask policies

Trang tài liệu chính thức Databricks (AWS). Create, edit, view, and delete ABAC row filter and column mask policies in Unity Catalog using Catalog Explorer, SQL, and REST APIs. Thuộc phần *Governance and Security* (15%), mục tiêu "ABAC policy của Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page describes how to create, edit, view, and delete ABAC row filter and column mask policies in Unity Catalog. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Giới thiệu]] |
| s1 | Requirements | L15-22 | prose, list | Modifying policies (create, edit, delete) requires MANAGE on the securable object or object ownership. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Requirements]] |
| s2 | Create a policy | L23-234 | prose, list, table, image, code:sql×5, code:python×2 | You can create a policy using the Catalog Explorer UI, the CREATE POLICY SQL statement, or the Databricks REST APIs, SDKs, and Terraform. Contains table columns Field, Description, Example; code sql×5, python×2. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Create a policy]] |
| s3 | Edit a policy | L235-281 | prose, list, code:sql, code:python | *Catalog Explorer In your Databricks workspace, click Data icon. Contains code sql, python. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Edit a policy]] |
| s4 | Delete a policy | L282-320 | prose, list, code:sql×2, code:python | *Catalog Explorer In your Databricks workspace, click Data icon. Contains code sql×2, python. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Delete a policy]] |
| s5 | Show policies | L321-343 | prose, table, code:sql×2 | Use SHOW POLICIES to list the policies defined on a securable object. Contains table columns policy_name, policy_type, catalog, schema, comment; code sql×2. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Show policies]] |
| s6 | Describe a policy | L344-371 | prose, table, code:sql×2 | Use DESCRIBE POLICY to view the details of a specific policy. Contains table columns info_name, info_value; code sql×2. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Describe a policy]] |
| s7 | Query ABAC policy definitions | L372-395 | prose, callout, code:sql×2 | INFORMATION_SCHEMA.ABAC_POLICY_DEFINITIONS returns ABAC policy definitions in the current catalog. Contains code sql×2. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Query ABAC policy definitions]] |
| s8 | Audit logging | L396-434 | prose, code:sql | Databricks logs governed tag and ABAC policy operations in the audit log system table. Contains code sql. | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Audit logging]] |
| s9 | Additional resources | L435-443 | list | Core concepts for ABAC; Row filter and column mask policy evaluation and runtime behavior; Performance considerations for row filter and column mask policies; ABAC tutorials; Governed tags; Unity Catalog user-defined… | [[dbx-create-and-manage-row-filter-and-column-mask-policies#Additional resources]] |
