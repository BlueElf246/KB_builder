---
doc_id: dbxdoc-manage-external-locations
title: "Manage external locations"
bronze: "bronze/databricks-docs-de-associate/Manage external locations.md"
bronze_sha1: e257338ddf34
source_url: https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/manage-external-locations
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Manage external locations

Trang tài liệu chính thức Databricks (AWS). This article describes administration tasks for Unity Catalog external locations on Databricks. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | This page describes how to list, view, update, grant permissions on, manage file events for, and delete external locations. | [[dbx-manage-external-locations#Giới thiệu]] |
| s1 | Describe an external location | L18-37 | prose, list, code:sql | To see the properties of an external location, including permissions and workspace access, you can use Catalog Explorer or a SQL command. Contains code sql. | [[dbx-manage-external-locations#Describe an external location]] |
| s2 | Show grants on an external location | L38-63 | prose, list, code:sql | To view the grants on an external location, you can use Catalog Explorer or a SQL command. Contains code sql. | [[dbx-manage-external-locations#Show grants on an external location]] |
| s3 | Grant permissions on an external location | L64-100 | prose, list, callout, code:sql×2 | This section describes how to grant and revoke permissions on an external location using Catalog Explorer and SQL commands in a notebook or SQL query. Contains code sql×2. | [[dbx-manage-external-locations#Grant permissions on an external location]] |
| s4 | Assign an external location to specific workspaces | L101-121 | prose, list, callout | By default, an external location is accessible from all of the workspaces in the metastore. | [[dbx-manage-external-locations#Assign an external location to specific workspaces]] |
| s5 | › Bind an external location to one or more workspaces | L122-176 | prose, list, callout, code:bash×3 | To assign an external location to specific workspaces, you can use Catalog Explorer or the Databricks CLI. Contains code bash×3. | [[dbx-manage-external-locations#Bind an external location to one or more workspaces]] |
| s6 | › Unbind an external location from a workspace | L177-180 | prose | Instructions for revoking workspace access to an external location using Catalog Explorer or the workspace-bindings CLI command group are included in Bind an external location to one or more workspaces. | [[dbx-manage-external-locations#Unbind an external location from a workspace]] |
| s7 | › Change the owner of an external location | L181-205 | prose, list, code:sql | An external location's creator is its initial owner. Contains code sql. | [[dbx-manage-external-locations#Change the owner of an external location]] |
| s8 | Mark an external location as read-only | L206-227 | prose, list | If you want users to have read-only access to an external location, you can use Catalog Explorer to mark the external location as read-only. | [[dbx-manage-external-locations#Mark an external location as read-only]] |
| s9 | Configure an encryption algorithm on an external location (AWS S3 only) | L228-240 | prose, list | AWS supports S3 bucket policies that require encryption headers to be set by the client. | [[dbx-manage-external-locations#Configure an encryption algorithm on an external location (AWS S3 only)]] |
| s10 | Set up file events for an external location | L241-252 | prose, list, callout | External locations with file events do not give Databricks more access to your data than external locations without file events. | [[dbx-manage-external-locations#Set up file events for an external location]] |
| s11 | › Prerequisites | L253-262 | prose, list | If you want Databricks to configure SQS queues on your behalf, your external location must reference a storage credential that gives adequate permissions to do so. | [[dbx-manage-external-locations#Prerequisites]] |
| s12 | › Step 1: Confirm that Databricks has access to file events in S3 | L263-354 | prose, list, code:json×2 | Before you can enable file events for the external location securable object, you must ensure that your S3 account is configured to give Databricks access to the file events that it emits. Contains code json×2. | [[dbx-manage-external-locations#Step 1: Confirm that Databricks has access to file events in S3]] |
| s13 | › Step 2: Choose a file event type | L355-362 | prose, list | When you enable file events, you must select a file event type. | [[dbx-manage-external-locations#Step 2: Choose a file event type]] |
| s14 | › Step 3: Enable file events for the external location using Catalog Explorer | L363-381 | prose, list | File events are enabled by default for all new external locations. | [[dbx-manage-external-locations#Step 3: Enable file events for the external location using Catalog Explorer]] |
| s15 | › File events limitations | L382-397 | prose, list | File events on external locations have the following limitations: The file events cache only holds metadata for files modified in the last 7 days. | [[dbx-manage-external-locations#File events limitations]] |
| s16 | Create an external location without file events | L398-415 | prose, list | File events are enabled by default for new external locations because they reduce costs and improve performance for ingestion workloads. | [[dbx-manage-external-locations#Create an external location without file events]] |
| s17 | Modify an external location | L416-451 | prose, list, code:sql×3 | An external location's owner or a user with the MANAGE privilege can rename, change the URI, and change the storage credential of the external location. Contains code sql×3. | [[dbx-manage-external-locations#Modify an external location]] |
| s18 | Delete an external location | L452-461 | prose, code:sql | To delete (drop) an external location you must be its owner or have the MANAGE privilege on the external location. Contains code sql. | [[dbx-manage-external-locations#Delete an external location]] |
