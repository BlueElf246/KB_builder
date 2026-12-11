---
doc_id: dbxdoc-unity-catalog-permissions-model-concepts
title: "Unity Catalog permissions model concepts"
bronze: "bronze/databricks-docs-de-associate/Unity Catalog permissions model concepts.md"
bronze_sha1: ccd03369ba5f
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Unity Catalog permissions model concepts

Trang tài liệu chính thức Databricks (AWS). Learn how the Unity Catalog permissions model works, including the object hierarchy, privileges, ownership, usage privileges, and inheritance. Thuộc phần *Governance and Security* (15%), mục tiêu "Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | This page explains core concepts of the Unity Catalog permissions model, including the object model, privileges, ownership, and inheritance. | [[dbx-unity-catalog-permissions-model-concepts#Giới thiệu]] |
| s1 | Securable objects | L17-27 | prose, image | In Unity Catalog, data and metadata live in a top-level container called a metastore. | [[dbx-unity-catalog-permissions-model-concepts#Securable objects]] |
| s2 | › Container objects | L28-47 | prose, list, table | Some securable objects in Unity Catalog are container objects, meaning they contain child objects within the hierarchy. Contains table columns Characteristic, Description. | [[dbx-unity-catalog-permissions-model-concepts#Container objects]] |
| s3 | Privileges | L48-61 | prose, list | Privileges determine what actions a user or group can perform on a securable object. | [[dbx-unity-catalog-permissions-model-concepts#Privileges]] |
| s4 | › Usage privileges | L62-77 | prose, list | USE CATALOG and USE SCHEMA are usage privileges. | [[dbx-unity-catalog-permissions-model-concepts#Usage privileges]] |
| s5 | › › Usage privilege requirements for MANAGE | L78-101 | prose, list, table | The MANAGE privilege has reduced usage privilege requirements. Contains table columns Operation, Required privileges. | [[dbx-unity-catalog-permissions-model-concepts#Usage privilege requirements for MANAGE]] |
| s6 | › ALL PRIVILEGES behavior | L102-114 | prose, list | ALL PRIVILEGES *implies* all applicable privileges for a specific object type, without Databricks explicitly granting each individual privilege. | [[dbx-unity-catalog-permissions-model-concepts#ALL PRIVILEGES behavior]] |
| s7 | › The MANAGE privilege | L115-124 | prose | The MANAGE privilege allows users to manage privileges on, transfer ownership of, and delete an object without being the owner. | [[dbx-unity-catalog-permissions-model-concepts#The MANAGE privilege]] |
| s8 | › The BROWSE privilege | L125-132 | prose | BROWSE allows users to discover objects and view their metadata without granting access to the underlying data. | [[dbx-unity-catalog-permissions-model-concepts#The BROWSE privilege]] |
| s9 | › Composite and child privileges | L133-145 | prose, list | Some privileges are related through a composite-child relationship. | [[dbx-unity-catalog-permissions-model-concepts#Composite and child privileges]] |
| s10 | Ownership | L146-170 | prose, table, callout | Every securable object in Unity Catalog has an owner. Contains table columns Capability, Description. | [[dbx-unity-catalog-permissions-model-concepts#Ownership]] |
| s11 | › Ownership versus the MANAGE privilege | L171-192 | prose, table | The MANAGE privilege grants a user the ability to grant and revoke privileges on the object. Contains table columns Capability, Owner, MANAGE privilege. | [[dbx-unity-catalog-permissions-model-concepts#Ownership versus the MANAGE privilege]] |
| s12 | Privilege inheritance | L193-217 | prose, list, callout | If you created your Unity Catalog metastore during the public preview (before August 25, 2022), you might be on an earlier privilege model that doesn't support the current inheritance model. | [[dbx-unity-catalog-permissions-model-concepts#Privilege inheritance]] |
| s13 | › Inheritance examples | L218-245 | prose, list, code:sql×2 | Suppose you grant SELECT, USE CATALOG, and USE SCHEMA at the catalog level to the finance_team group: This grant allows the finance_team group to: Access the sales catalog; Access all schemas in the catalog; Read… Contains code sql×2. | [[dbx-unity-catalog-permissions-model-concepts#Inheritance examples]] |
