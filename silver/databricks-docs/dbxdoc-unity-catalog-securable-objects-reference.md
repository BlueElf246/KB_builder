---
doc_id: dbxdoc-unity-catalog-securable-objects-reference
title: "Unity Catalog securable objects reference"
bronze: "bronze/databricks-docs-de-associate/Unity Catalog securable objects reference.md"
bronze_sha1: ef729164f274
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Unity Catalog securable objects reference

Trang tài liệu chính thức Databricks (AWS). Learn about securable objects in Unity Catalog. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page describes all securable objects in Unity Catalog. | [[dbx-unity-catalog-securable-objects-reference#Giới thiệu]] |
| s1 | The Unity Catalog object hierarchy | L15-58 | prose, list, image | Securable objects in Unity Catalog are hierarchical. | [[dbx-unity-catalog-securable-objects-reference#The Unity Catalog object hierarchy]] |
| s2 | Metastore | L59-70 | prose, table | The metastore is the top-level securable object in Unity Catalog. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Metastore]] |
| s3 | Catalog | L71-87 | prose, table | Within a metastore, a catalog is the first and highest-level layer for your data assets. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Catalog]] |
| s4 | Schema | L88-102 | prose, table | Within a catalog, a schema (also called a database) is the second layer of the object hierarchy for your data assets. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Schema]] |
| s5 | Table | L103-120 | prose, list, table | Within a schema, a table is the primary securable object for structured data in Unity Catalog. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Table]] |
| s6 | View | L121-133 | prose, table | Within a schema, a view is a read-only object defined by a stored SQL query over one or more tables or other views. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#View]] |
| s7 | › Materialized view | L134-141 | prose | A materialized view is a view that pre-computes and stores its query results. | [[dbx-unity-catalog-securable-objects-reference#Materialized view]] |
| s8 | › Metric view | L142-149 | prose | A metric view is a read-only object that defines a set of reusable metric definitions based on one or more tables, views, or SQL queries. | [[dbx-unity-catalog-securable-objects-reference#Metric view]] |
| s9 | Flow | L150-168 | prose, table, callout | This feature is in Beta. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Flow]] |
| s10 | Volume | L169-185 | prose, list, table | Within a schema, a volume is a securable object for unstructured data in cloud storage. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Volume]] |
| s11 | Function | L186-201 | prose, list, table | Within a schema, a function is a securable object in Unity Catalog that represents reusable, executable logic. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Function]] |
| s12 | › Model | L202-214 | prose, list | A model is a versioned or unversioned AI model stored in Unity Catalog. | [[dbx-unity-catalog-securable-objects-reference#Model]] |
| s13 | Service | L215-233 | prose, list, table | Within a schema, a service is a securable object that represents a governed, invocable AI asset. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Service]] |
| s14 | Secret | L234-247 | prose, table | Within a schema, a secret is a securable object that stores a sensitive value, such as a credential or an API token. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Secret]] |
| s15 | Feature | L248-264 | prose, table | Within a schema, a feature is a securable object in Unity Catalog that represents the stored definition of a machine learning feature: its source data, its computation logic, and the time windows used to compute it. Contains table columns Detail, Description. | [[dbx-unity-catalog-securable-objects-reference#Feature]] |
| s16 | Storage credential | L265-274 | prose | Within a metastore, a storage credential is a securable object that stores the authentication information required to access a specific path in cloud storage. | [[dbx-unity-catalog-securable-objects-reference#Storage credential]] |
| s17 | External location | L275-284 | prose | Within a metastore, an external location is a securable object that pairs a storage credential with a cloud storage path. | [[dbx-unity-catalog-securable-objects-reference#External location]] |
| s18 | External metadata | L285-292 | prose | Within a metastore, an external metadata object is a securable object used to define custom data lineage relationships for systems that operate outside of Unity Catalog's native lineage tracking. | [[dbx-unity-catalog-securable-objects-reference#External metadata]] |
| s19 | Service credential | L293-302 | prose | Within a metastore, a service credential is a securable object that stores authentication information for accessing external cloud services. | [[dbx-unity-catalog-securable-objects-reference#Service credential]] |
| s20 | Connection | L303-318 | prose, list | Within a metastore, a connection is a securable object that stores the endpoint and credentials needed to access an external system. | [[dbx-unity-catalog-securable-objects-reference#Connection]] |
| s21 | Share | L319-326 | prose | Within a metastore, a share is a securable object in OpenSharing that represents a logical grouping of data assets (tables, views, and volumes). | [[dbx-unity-catalog-securable-objects-reference#Share]] |
| s22 | Provider | L327-334 | prose | Within a metastore, a provider is a securable object in OpenSharing that represents an external organization that has shared data with your organization. | [[dbx-unity-catalog-securable-objects-reference#Provider]] |
| s23 | Recipient | L335-342 | prose | Within a metastore, a recipient is a securable object in OpenSharing that represents an external organization or group of users that a provider shares data with. | [[dbx-unity-catalog-securable-objects-reference#Recipient]] |
| s24 | Clean room | L343-352 | prose | Within a metastore, a clean room is a securable object that provides a secure environment for collaborating with other organizations on shared data without either party exposing their underlying data to the other. | [[dbx-unity-catalog-securable-objects-reference#Clean room]] |
