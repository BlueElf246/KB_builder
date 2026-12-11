---
doc_id: dbxdoc-manage-privileges-in-unity-catalog
title: "Manage privileges in Unity Catalog"
bronze: "bronze/databricks-docs-de-associate/Manage privileges in Unity Catalog.md"
bronze_sha1: ba69d323eefc
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Manage privileges in Unity Catalog

Trang tài liệu chính thức Databricks (AWS). Grant, revoke, and inspect privileges on Unity Catalog securable objects, and manage object ownership. Thuộc phần *Governance and Security* (15%), mục tiêu "Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page explains how to grant, revoke, and inspect privileges on Unity Catalog securable objects, and how to manage object ownership. | [[dbx-manage-privileges-in-unity-catalog#Giới thiệu]] |
| s1 | Who can manage privileges? | L15-29 | prose, list | Initially, users have no access to data in a metastore. | [[dbx-manage-privileges-in-unity-catalog#Who can manage privileges?]] |
| s2 | › Workspace catalog privileges | L30-37 | prose | If your workspace was enabled for Unity Catalog automatically, the workspace is attached to a metastore by default and a workspace catalog is created for your workspace in the metastore. | [[dbx-manage-privileges-in-unity-catalog#Workspace catalog privileges]] |
| s3 | Show, grant, and revoke privileges | L38-48 | prose, list | You can manage privileges for metastore objects using SQL commands, the Databricks CLI, the Databricks Terraform provider, or Catalog Explorer. | [[dbx-manage-privileges-in-unity-catalog#Show, grant, and revoke privileges]] |
| s4 | › Show grants on an object | L49-89 | prose, list, callout, code:sql×3 | Currently, users with the MANAGE privilege on an object cannot view all grants for that object in the INFORMATION_SCHEMA. Contains code sql×3. | [[dbx-manage-privileges-in-unity-catalog#Show grants on an object]] |
| s5 | › Show my grants on an object | L90-107 | prose, list, code:sql | *Permissions required: You can always view your own grants on an object. Contains code sql. | [[dbx-manage-privileges-in-unity-catalog#Show my grants on an object]] |
| s6 | › Grant permissions on an object | L108-143 | prose, list, code:sql×3 | *Permissions required: Metastore admin, the MANAGE privilege on the object, the owner of the object, or the owner of the catalog or schema that contains the object. Contains code sql×3. | [[dbx-manage-privileges-in-unity-catalog#Grant permissions on an object]] |
| s7 | › Revoke permissions on an object | L144-172 | prose, list, code:sql×2 | *Permissions required: Metastore admin, the MANAGE privilege on the object, the owner of the object, or the owner of the catalog or schema that contains the object. Contains code sql×2. | [[dbx-manage-privileges-in-unity-catalog#Revoke permissions on an object]] |
| s8 | › Show grants on a metastore | L173-190 | prose, list, code:sql | *Permissions required: Metastore admin or account admin. Contains code sql. | [[dbx-manage-privileges-in-unity-catalog#Show grants on a metastore]] |
| s9 | › Grant permissions on a metastore | L191-211 | prose, list, code:sql | *Permissions required: Metastore admin or account admin. Contains code sql. | [[dbx-manage-privileges-in-unity-catalog#Grant permissions on a metastore]] |
| s10 | › Revoke permissions on a metastore | L212-230 | prose, list, code:sql | *Permissions required: Metastore admin or account admin. Contains code sql. | [[dbx-manage-privileges-in-unity-catalog#Revoke permissions on a metastore]] |
| s11 | Manage object ownership | L231-232 | — | Heading only; sub-sections: View an object's owner, Transfer ownership. | [[dbx-manage-privileges-in-unity-catalog#Manage object ownership]] |
| s12 | › View an object's owner | L233-257 | prose, list, code:text | You can use Catalog Explorer or SQL statements to view an object's owner. Contains code text. | [[dbx-manage-privileges-in-unity-catalog#View an object's owner]] |
| s13 | › Transfer ownership | L258-300 | prose, list, callout, code:sql×2 | You can use Catalog Explorer or SQL statements to transfer an object's owner. Contains code sql×2. | [[dbx-manage-privileges-in-unity-catalog#Transfer ownership]] |
