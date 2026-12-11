---
doc_id: dbxdoc-core-concepts-for-attribute-based-access-control-abac
title: "Core concepts for attribute-based access control (ABAC)"
bronze: "bronze/databricks-docs-de-associate/Core concepts for attribute-based access control (ABAC).md"
bronze_sha1: 75e773520589
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/core-concepts
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Core concepts for attribute-based access control (ABAC)

Trang tài liệu chính thức Databricks (AWS). Learn ABAC core concepts: governed tags, policies, UDFs, policy scope, tag inheritance, separation of duties, and benefits in Unity Catalog. Thuộc phần *Governance and Security* (15%), mục tiêu "ABAC policy của Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Attribute-based access control (ABAC) is an access-control model that uses governed tags and policies to grant permissions based on object attributes rather than per-object grants. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Giới thiệu]] |
| s1 | What is ABAC? | L17-28 | prose | *Attribute-based access control (ABAC) is a dynamic access control model where access decisions are based on policies evaluated against attributes associated with securable objects. | [[dbx-core-concepts-for-attribute-based-access-control-abac#What is ABAC?]] |
| s2 | Governed tags | L29-43 | prose, image | In Unity Catalog, attributes are implemented as governed tags. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Governed tags]] |
| s3 | Policies | L44-77 | prose, list, callout, code:sql | Policies are attached to securable objects in Unity Catalog to define access control rules based on tag conditions. Contains code sql. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Policies]] |
| s4 | › Policy types | L78-81 | prose | ABAC supports four policy types: row filter policies, column mask policies, GRANT policies, and DENY policies (Beta). | [[dbx-core-concepts-for-attribute-based-access-control-abac#Policy types]] |
| s5 | › › Row filter policies | L82-100 | prose, code:sql | Row filter policies restrict which rows a user can see in a table based on values in columns identified by tags that match the Conditions and built-in functions. Contains code sql. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Row filter policies]] |
| s6 | › › Column mask policies | L101-124 | prose, code:sql | Column mask policies control what values a user sees for specific columns identified by tags that match the Conditions and built-in functions. Contains code sql. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Column mask policies]] |
| s7 | › › GRANT policies | L125-130 | prose | GRANT policies dynamically grant a Unity Catalog privilege when their tag-based condition matches a securable object's tags. | [[dbx-core-concepts-for-attribute-based-access-control-abac#GRANT policies]] |
| s8 | › › DENY policies (Beta) | L131-137 | prose, callout | DENY policies are in Beta, currently scoped to the MANAGE ACCESS CONTROL privilege. | [[dbx-core-concepts-for-attribute-based-access-control-abac#DENY policies (Beta)]] |
| s9 | › Conditions and built-in functions | L138-185 | prose, list, table, callout, code:sql | Conditions are tag-based expressions that determine which tables and columns a policy targets within its scope. Contains table columns Function, Context, Description; code sql. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Conditions and built-in functions]] |
| s10 | › Identity attribute functions (Beta) | L186-213 | prose, list, table, callout | Identity attributes in ABAC policies are in Beta. Contains table columns Function, Context, Description. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Identity attribute functions (Beta)]] |
| s11 | › Context attribute functions (Beta) | L214-238 | prose, list, table, callout | Context attributes in ABAC policies are in Beta. Contains table columns Function, Context, Description. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Context attribute functions (Beta)]] |
| s12 | › User-defined functions (UDFs) | L239-242 | prose | Row filter and column mask policies use user-defined functions (UDFs) to implement their filtering or masking logic. | [[dbx-core-concepts-for-attribute-based-access-control-abac#User-defined functions (UDFs)]] |
| s13 | › Tag introspection functions | L243-262 | prose, table, callout | Tag introspection functions extract the value of a governed tag and pass it to a UDF through the USING COLUMNS clause. Contains table columns Function, Context, Description. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Tag introspection functions]] |
| s14 | Separation of duties and permissions | L263-284 | prose, list, callout, image | Setting up ABAC involves several steps, each with its own permission requirements. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Separation of duties and permissions]] |
| s15 | Benefits of ABAC | L285-292 | list | Reusable policies based on attributes: A single policy can apply to multiple data objects that match the same attribute-based conditions, rather than being tied to one specific object. | [[dbx-core-concepts-for-attribute-based-access-control-abac#Benefits of ABAC]] |
| s16 | Additional resources | L293-301 | list | Governed tags; CREATE POLICY; Manage privileges in Unity Catalog; Row filters and column masks; Audit log system table reference; Requirements, quotas, and limitations for row filter and column mask policies | [[dbx-core-concepts-for-attribute-based-access-control-abac#Additional resources]] |
