---
topic: databricks-docs
sources: [dbxdoc-unity-catalog-privileges-reference#s0-s68]
updated: 2026-11-30
---

# Unity Catalog privileges reference

Trang tài liệu chính thức Databricks (AWS): Learn about each privilege in Unity Catalog. Bài giữ nguyên nội dung gốc (tiếng Anh) của 69 mục, gồm 0 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-unity-catalog-privileges-reference#s0]

This page is a reference for Unity Catalog privileges and the securable objects they apply to.

For detailed descriptions of each securable object type, see [Unity Catalog securable objects reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects). To learn how to grant privileges in Unity Catalog, see [Show, grant, and revoke privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/#grant).

> [!note]
> This page refers to the Unity Catalog privileges and inheritance model in Privilege Model version 1.0. If you created your Unity Catalog metastore during the public preview (before August 25, 2022), you might be on an earlier privilege model that doesn't support the current inheritance model. You can upgrade to Privilege Model version 1.0 to get [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). See [Upgrade to privilege inheritance](https://docs.databricks.com/aws/en/archive/unity-catalog/upgrade-privilege-model).

## Securable objects in Unity Catalog   ^[dbxdoc-unity-catalog-privileges-reference#s1]

A securable object is an object defined in the Unity Catalog [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) on which privileges can be granted to a principal (user, service principal, or group). Securable objects in Unity Catalog are hierarchical, from the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) at the top, through [catalogs](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) and [schemas](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema), down to the data objects they contain ([tables](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table), [views](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view), [volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume), [functions](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function), and [models](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model)). Additional securable objects govern access to external storage, external services, and OpenSharing.

![[bronze/attachments/3f1f80a8f85706de59244d138d8b5a61_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/object-hierarchy-5ba1e04cccbedd84cddd2e051aa54021.png)

For detailed descriptions of each securable object type, see [Unity Catalog securable objects reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects).

## What privileges apply to each securable object?   ^[dbxdoc-unity-catalog-privileges-reference#s2]

The following table lists the privileges that apply to each securable object in Unity Catalog. To learn how to grant privileges in Unity Catalog, see [Show, grant, and revoke privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/#grant).

| Securable | Privileges |
| --- | --- |
| [Metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) | `CREATE CATALOG`, `CREATE CLEAN ROOM`, `CREATE CONNECTION`, `CREATE EXTERNAL LOCATION`, `CREATE EXTERNAL METADATA`, `CREATE PROVIDER`, `CREATE RECIPIENT`, `CREATE SHARE`,`CREATE SERVICE CREDENTIAL`, `CREATE STORAGE CREDENTIAL`, `MANAGE ALLOWLIST`, `READ METADATA`, `SET SHARE PERMISSION`, `USE MARKETPLACE ASSETS`, `USE PROVIDER`, `USE RECIPIENT`, `USE SHARE`  When granted on the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore), `READ METADATA` inherits down to all objects in the metastore. This is unlike other metastore-level privileges, which don't follow privilege inheritance. |
| [Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) | `ALL PRIVILEGES`, `APPLY TAG`, `BROWSE`, `CREATE SCHEMA`, `USE CATALOG`  All users have `USE CATALOG` on the `main` catalog by default.  The following privileges apply to securable objects in a catalog. You can grant these privileges at the catalog level to apply them to current and future objects in the catalog.  `CREATE FEATURE`, `CREATE FLOW`, `CREATE FUNCTION`, `CREATE SECRET`, `CREATE TABLE`, `CREATE MATERIALIZED VIEW`, `CREATE MODEL`, `CREATE SERVICE`, `CREATE VOLUME`, `DELETE`, `EXTERNAL USE SCHEMA`, `INSERT`, `READ FEATURE`, `READ FLOW`, `READ METADATA`, `READ SECRET`, `READ VOLUME`, `REFRESH`, `REFRESH FLOW`, `UPDATE`, `WRITE FLOW`, `WRITE SECRET`, `WRITE VOLUME`, `EXECUTE`, `MANAGE`, `MODIFY`, `SELECT`, `USE SCHEMA` |
| [Schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) | `ALL PRIVILEGES`, `APPLY TAG`, `CREATE FEATURE`, `CREATE FLOW`, `CREATE FUNCTION`, `CREATE SECRET`, `CREATE TABLE`, `CREATE MODEL`, `CREATE SERVICE`, `CREATE VOLUME`, `CREATE MATERIALIZED VIEW`, `MANAGE`, `READ METADATA`, `EXTERNAL USE SCHEMA`, `USE SCHEMA`  The following privileges apply to securable objects within a schema. You can grant these privileges at the schema level to apply them to current and future objects within the schema.  `DELETE`, `EXECUTE`, `INSERT`, `MODIFY`, `READ FEATURE`, `READ FLOW`, `READ SECRET`, `READ VOLUME`, `REFRESH`, `REFRESH FLOW`, `SELECT`, `UPDATE`, `WRITE FLOW`, `WRITE SECRET`, `WRITE VOLUME` |
| [Table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) | `ALL PRIVILEGES`, `APPLY TAG`, `DELETE`, `INSERT`, `MANAGE`, `MODIFY`, `READ METADATA`, `SELECT`, `UPDATE`  `INSERT`, `UPDATE`, and `DELETE` are currently in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). See [Fine-grained DML privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/fine-grained-dml-privileges). |
| [Materialized view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#materialized-view) | `ALL PRIVILEGES`, `APPLY TAG`, `MANAGE`, `READ METADATA`, `REFRESH`, `SELECT` |
| [View](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view) | `ALL PRIVILEGES`, `APPLY TAG`, `MANAGE`, `READ METADATA`, `SELECT` |
| [Volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) | `ALL PRIVILEGES`, `APPLY TAG`, `MANAGE`, `READ METADATA`, `READ VOLUME`, `WRITE VOLUME` |
| [Secret](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#secret) | `ALL PRIVILEGES`, `APPLY TAG`, `MANAGE`, `READ METADATA`, `READ SECRET`, `WRITE SECRET`  `CREATE SECRET` is granted at the catalog or schema level. `BROWSE` on the catalog lets users see secrets and their metadata, but not their values. |
| [Feature](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#feature) | `ALL PRIVILEGES`, `MANAGE`, `READ FEATURE`, `READ METADATA` |
| [Flow](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#flow) | `ALL PRIVILEGES`, `APPLY TAG`, `MANAGE`, `READ FLOW`, `READ METADATA`, `REFRESH FLOW`, `WRITE FLOW`  Flow privileges are in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). `CREATE FLOW` is granted at the catalog or schema level. See [Flows in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/flows). |
| [External location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) | `ALL PRIVILEGES`, `BROWSE`, `CREATE EXTERNAL TABLE`, `CREATE EXTERNAL VOLUME`, `CREATE FOREIGN SECURABLE`, `CREATE MANAGED STORAGE`, `EXTERNAL USE LOCATION`, `MANAGE`, `READ FILES`, `READ METADATA`, `WRITE FILES` |
| [External metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) | `ALL PRIVILEGES`, `APPLY TAG`, `BROWSE`, `MANAGE`, `MODIFY`, `READ METADATA` |
| [Service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential) | `ALL PRIVILEGES`, `ACCESS`, `CREATE CONNECTION`, `MANAGE`, `READ METADATA` |
| [Storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential) | `ALL PRIVILEGES`, `CREATE EXTERNAL LOCATION`, `CREATE EXTERNAL TABLE`, `MANAGE`, `READ FILES`, `READ METADATA`, `WRITE FILES` |
| [Connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) | `ALL PRIVILEGES`, `CREATE FOREIGN CATALOG`, `MANAGE`, `READ METADATA`, `USE CONNECTION` |
| [Function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) | `ALL PRIVILEGES`, `APPLY TAG` (models only), `CREATE MODEL VERSION` (models only), `EXECUTE`, `MANAGE`, `READ METADATA` |
| [Model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model) | Registered models are a type of [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function). |
| [Service](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service) | `ALL PRIVILEGES`, `APPLY TAG`, `EXECUTE`, `MANAGE`, `READ METADATA` |
| [Share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) | `SELECT` (Can be granted to `RECIPIENT`) |
| [Recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) | None |
| [Provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) | None |
| [Clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room) | `ALL PRIVILEGES`, `BROWSE`, `EXECUTE CLEAN ROOM TASK`, `MANAGE`, `MODIFY CLEAN ROOM`, `READ METADATA` |

## Overview of privileges in Unity Catalog   ^[dbxdoc-unity-catalog-privileges-reference#s3]

The following table summarizes the capability each Unity Catalog privilege grants. For full descriptions, see [Detailed Unity Catalog privileges reference](#privilege-descriptions).

| Privilege | Allows you to |
| --- | --- |
| [ACCESS](#access) | Use a [service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential) to access an external service. |
| [ALL PRIVILEGES](#all-privileges) | Perform all capabilities on an object and its children. `ALL PRIVILEGES` does not include the `EXTERNAL USE SCHEMA`, `EXTERNAL USE LOCATION`, `MANAGE`, or `READ METADATA` privileges. |
| [APPLY TAG](#apply-tag) | Add and edit tags on an object. For [tables](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) and [views](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view), also enables column tagging. For registered [models](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model), also enables version tagging. |
| [BROWSE](#browse) | Discover objects, view their metadata, and request access to them without needing `USE CATALOG` or `USE SCHEMA`. Granted at the catalog level. |
| [CREATE CATALOG](#create-catalog) | Create a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). |
| [CREATE CLEAN ROOM](#create-clean-room) | Create a [clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room) for multi-party collaboration without sharing underlying data. |
| [CREATE CONNECTION](#create-connection) | Create a [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) to an external database for Lakehouse Federation. |
| [CREATE EXTERNAL LOCATION](#create-external-location) | Create an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) that associates a cloud storage path with a [storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential). Required on both the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) and the storage credential. |
| [CREATE EXTERNAL METADATA](#create-external-metadata) | Create [external metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) objects for use in custom data lineage configurations. |
| [CREATE EXTERNAL TABLE](#create-external-table) | Create external tables at a specific cloud storage path using an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) or [storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential). |
| [CREATE EXTERNAL VOLUME](#create-external-volume) | Create external [volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) using an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location). |
| [CREATE FEATURE](#create-feature) | Create a [feature](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#feature) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [CREATE FLOW](#create-flow) | Create a flow in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). Granted at the [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) or [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) level. In [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). |
| [CREATE FOREIGN CATALOG](#foreign-catalog) | Create foreign [catalogs](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) using a Lakehouse Federation [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection). |
| [CREATE FOREIGN SECURABLE](#create-foreign-securable) | Specify authorized cloud storage paths when creating a foreign [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog). |
| [CREATE FUNCTION](#function) | Create [functions](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [CREATE MANAGED STORAGE](#create-managed-storage) | Set a custom storage location for managed tables at the [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) or [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) level, overriding the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) default. |
| [CREATE MATERIALIZED VIEW](#create-materialized-view) | Create [materialized views](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#materialized-view) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [CREATE MODEL](#create-model) | Create MLflow registered [models](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [CREATE MODEL VERSION](#create-model-version) | Register a new version of an existing MLflow registered [model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model). |
| [CREATE PROVIDER](#create-provider) | Create an OpenSharing [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) object in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). |
| [CREATE RECIPIENT](#create-recipient) | Create an OpenSharing [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) object in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). |
| [CREATE SCHEMA](#create-schema) | Create a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) in a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog). |
| [CREATE SECRET](#create-secret) | Create a secret in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). Granted at the [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) or [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) level. |
| [CREATE SERVICE](#create-service) | Create a service (model service, model provider service, MCP service, or agent service) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [CREATE SERVICE CREDENTIAL](#service-credential) | Create a [service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). |
| [CREATE SHARE](#create-share) | Create an OpenSharing [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). |
| [CREATE STORAGE CREDENTIAL](#storage-credential) | Create a [storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). |
| [CREATE TABLE](#create-table) | Create [tables](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) or [views](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [CREATE VOLUME](#create-volume) | Create [volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). |
| [DELETE](#delete) | Delete data from a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). |
| [EXECUTE](#execute) | Invoke a [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) or load a registered [model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model) for inference. Also lets you view function definitions and model metadata. |
| [EXECUTE CLEAN ROOM TASK](#execute-clean-room-task) | Run notebooks and view details in a [clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room). |
| [EXTERNAL USE LOCATION](#external-use-location) | Obtain a temporary credential to access a Unity Catalog [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) from an external processing engine. |
| [EXTERNAL USE SCHEMA](#external-use-schema) | Obtain a temporary credential to access Unity Catalog tables from an external processing engine via open APIs or Iceberg REST APIs. |
| [INSERT](#insert) | Add new data to a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). |
| [MANAGE](#manage) | Manage privileges, transfer ownership, rename, and drop an object. |
| [MANAGE ACCESS CONTROL](#manage-access-control) | Manage privileges, ownership, and access control policies on an object. A child of `MANAGE`. This privilege can be denied through an [ABAC DENY policy](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/deny-policies), but not granted. |
| [MANAGE ALLOWLIST](#manage-allowlist) | Add or modify allowed paths for init scripts, JARs, and Maven coordinates on Unity Catalog-enabled clusters. |
| [MODIFY](#modify) | Insert, update, and delete data in a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). |
| [MODIFY CLEAN ROOM](#modify-clean-room) | Update a [clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room) 's data assets, notebooks, and comments. |
| [READ FEATURE](#read-feature) | Read a [feature](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#feature) 's metadata and materialized data, and use it for model inference and training. |
| [READ FILES](#read-files) | Read files directly from a cloud storage path configured as an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location). |
| [READ FLOW](#read-flow) | Describe a flow and read its definition and state. In [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). |
| [READ METADATA](#read-metadata) | View all owner-visible metadata for an object, including permissions, row filters, column masks, and ABAC policies, without the ability to modify it or read its data. A child of `MANAGE`. |
| [READ SECRET](#read-secret) | Retrieve a secret value from a notebook or job. |
| [READ VOLUME](#read-volume) | Read files and directories stored inside a [volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume). |
| [REFRESH](#refresh) | Manually trigger a refresh of a [materialized view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#materialized-view). |
| [REFRESH FLOW](#refresh-flow) | Refresh a flow. In [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). |
| [SELECT](#select) | Query data from a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table), [view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view), [materialized view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#materialized-view), or OpenSharing [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share). |
| [SET SHARE PERMISSION](#set-share-permission) | Grant an OpenSharing [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) access to a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share). |
| [UPDATE](#update) | Modify existing data in a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). |
| [USE CATALOG](#use-catalog) | Required to interact with any object inside a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog). Does not itself grant access to data. |
| [USE CONNECTION](#use-connection) | List and view [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) details. Required to use `remote_query` against an external database. |
| [USE MARKETPLACE ASSETS](#use-marketplace-assets) | Get or request access to data products shared in Databricks Marketplace. |
| [USE PROVIDER](#use-provider) | View OpenSharing [providers](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) and mount shared [catalogs](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) as a [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) user. |
| [USE RECIPIENT](#use-recipient) | View OpenSharing [recipients](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) and their [shares](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) as a provider user. |
| [USE SCHEMA](#use-schema) | Required to interact with any object inside a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). Does not itself grant access to data. |
| [USE SHARE](#use-share) | View OpenSharing [shares](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) and their assets as a provider user. |
| [WRITE FILES](#write-files) | Write files directly to a cloud storage path configured as an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location). |
| [WRITE FLOW](#write-flow) | Reset or rewind a flow's streaming checkpoint. In [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). |
| [WRITE SECRET](#write-secret) | Update a secret value, without access to the current value. |
| [WRITE VOLUME](#write-volume) | Add, modify, or delete files inside a [volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume). |

## Detailed Unity Catalog privileges reference   ^[dbxdoc-unity-catalog-privileges-reference#s4]

This section provides details about the privileges that apply generally to Unity Catalog. To learn how to grant privileges in Unity Catalog, see [Show, grant, and revoke privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/#grant).

### ACCESS   ^[dbxdoc-unity-catalog-privileges-reference#s5]

- **Applicable object types: `SERVICE CREDENTIAL`**

Allows a user to use a [service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential) to access external services.

### ALL PRIVILEGES   ^[dbxdoc-unity-catalog-privileges-reference#s6]

- **Applicable object types: `CONNECTION`, `EXTERNAL LOCATION`, `EXTERNAL METADATA`, `FEATURE`, `FLOW`, `FUNCTION` (including models), `MATERIALIZED VIEW`, `SECRET`, `SERVICE CREDENTIAL`, `STORAGE CREDENTIAL`, `TABLE`, `VIEW`, `VOLUME`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

`ALL PRIVILEGES` is a special privilege that allows a user to perform all capabilities on the securable object and its child objects. `ALL PRIVILEGES` *implies* all applicable privileges for a specific object type, and Databricks doesn't explicitly grant each individual privilege.

The following table describes what `ALL PRIVILEGES` implies for data objects in the Unity Catalog hierarchy:

| Object type | Implied privileges |
| --- | --- |
| [Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) | Implies all catalog-level privileges\* |
| [Schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) | Implies all schema-level privileges\* |
| [Table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) | Implies the ability to perform `SELECT`, `MODIFY`, and `APPLY TAG` |
| [View](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view) | Implies the ability to perform `SELECT` and `APPLY TAG` |
| [Materialized view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#materialized-view) | Implies the ability to perform `SELECT`, `REFRESH`, and `APPLY TAG` |
| [Volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) | Implies the ability to perform `READ VOLUME`, `WRITE VOLUME`, and `APPLY TAG` |
| [Function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) (including models) | Implies the ability to perform `EXECUTE`. For registered models, also implies `APPLY TAG` and `CREATE MODEL VERSION` |
| [Feature](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#feature) | Implies the ability to perform `READ FEATURE` |
| [Flow](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#flow) | Implies the ability to perform `READ FLOW`, `REFRESH FLOW`, `WRITE FLOW`, and `APPLY TAG` |

The following table describes what `ALL PRIVILEGES` implies for non-data securable objects:

| Object type | Implied privileges |
| --- | --- |
| [Connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) | Implies the ability to perform `CREATE FOREIGN CATALOG` and `USE CONNECTION` |
| [External location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) | Implies the ability to perform `BROWSE`, `CREATE EXTERNAL TABLE`, `CREATE EXTERNAL VOLUME`, `CREATE FOREIGN SECURABLE`, `CREATE MANAGED STORAGE`, `READ FILES`, and `WRITE FILES`\* |
| [External metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) | Implies the ability to perform `APPLY TAG`, `BROWSE`, and `MODIFY` |
| [Service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential) | Implies the ability to perform `ACCESS` and `CREATE CONNECTION` |
| [Storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential) | Implies the ability to perform `CREATE EXTERNAL LOCATION`, `CREATE EXTERNAL TABLE`, `READ FILES`, and `WRITE FILES` |

\*To prevent accidental data exfiltration or privilege escalation, `ALL PRIVILEGES` does not include the `EXTERNAL USE SCHEMA`, `EXTERNAL USE LOCATION`, `MANAGE`, or `READ METADATA` privileges.

When listing permissions using the Databricks API or with a [`SHOW GRANTS`](https://docs.databricks.com/aws/en/sql/language-manual/security-show-grant) command for a user with `ALL PRIVILEGES`, only `ALL PRIVILEGES` is returned, not the individual implied privileges like `SELECT` or `MODIFY`.

When `ALL PRIVILEGES` is revoked, both the `ALL PRIVILEGES` grant and any individual privileges implied by it are removed. The `EXTERNAL USE SCHEMA`, `EXTERNAL USE LOCATION`, `MANAGE`, and `READ METADATA` privileges are not affected.

To maintain backward compatibility, `ALL PRIVILEGES` is evaluated at the time permissions checks are made. This means that as Databricks releases new privileges and securable objects, an existing `ALL PRIVILEGES` grant automatically includes any new privileges applicable to the securable object, and all new and existing child objects.

### APPLY TAG   ^[dbxdoc-unity-catalog-privileges-reference#s7]

- **Applicable object types: `EXTERNAL METADATA`, `FLOW`, `FUNCTION` (registered models only), `MATERIALIZED VIEW`, `SECRET`, `SERVICE`, `TABLE`, `VIEW`, `VOLUME`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to add and edit tags on a securable object. In addition:

- For a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) or [view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view), having `APPLY TAG` also enables column-level tagging.
- For a registered [model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model), `APPLY TAG` also enables version-level tagging.

The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema. [External metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) objects are not contained in a catalog or schema, so these usage privileges do not apply.

To apply a [governed tag](https://docs.databricks.com/aws/en/admin/governed-tags/), you must also have the `ASSIGN` privilege on the governed tag. See [Manage permissions on governed tags](https://docs.databricks.com/aws/en/admin/governed-tags/manage-permissions).

> [!preview]
> Applying tags to [external metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) objects is in Public Preview. SQL support for tagging external metadata requires Databricks Runtime 18.2 or above.

### BROWSE   ^[dbxdoc-unity-catalog-privileges-reference#s8]

- **Applicable object types: `CLEAN ROOM`, `EXTERNAL LOCATION`, `EXTERNAL METADATA`**
- **Applicable container objects: `CATALOG`**

The `BROWSE` privilege is a special privilege that allows users to discover and view metadata about objects without granting access to the underlying data. Users with `BROWSE` can:

- See that an object exists
- View its name, description, and tags
- Request access to it

For data objects (tables, views, volumes, functions, and secrets), `BROWSE` can be granted at the catalog level only. It allows you to discover and view all objects within that catalog, but it won't explicitly appear as an inherited privilege when viewing permissions on schemas and child objects in Catalog Explorer.

For [external locations](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location), [external metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata), and [clean rooms](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room), you can grant `BROWSE` directly on the object itself.

Users with `BROWSE` do not need usage privileges like `USE CATALOG` or `USE SCHEMA` to discover and view metadata.

Databricks recommends granting `BROWSE` on [catalogs](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to the `All account users` group to make data discoverable throughout your organization. This enables users to find data and request access without requiring administrators to grant permissions preemptively.

### CREATE CATALOG   ^[dbxdoc-unity-catalog-privileges-reference#s9]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) in a Unity Catalog [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). To create a foreign catalog, you must also have the [CREATE FOREIGN CATALOG](#foreign-catalog) privilege on the [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) that contains the foreign catalog or on the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore).

### CREATE CLEAN ROOM   ^[dbxdoc-unity-catalog-privileges-reference#s10]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create a [clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room) for securely collaborating on projects with other organizations without sharing underlying data.

### CREATE CONNECTION   ^[dbxdoc-unity-catalog-privileges-reference#s11]

- **Applicable object types: `SERVICE CREDENTIAL`**
- **Applicable container objects: Unity Catalog metastore**

Allows a user to create a [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) to an external database in a Lakehouse Federation scenario. To use a service credential to create a connection, the user must have this privilege on both the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) and the [service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential).

### CREATE EXTERNAL LOCATION   ^[dbxdoc-unity-catalog-privileges-reference#s12]

- **Applicable object types: `STORAGE CREDENTIAL`**
- **Applicable container objects: Unity Catalog metastore**

To create an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location), the user must have this privilege on both the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) and the [storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential) that is being referenced in the external location.

### CREATE EXTERNAL METADATA   ^[dbxdoc-unity-catalog-privileges-reference#s13]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create an [external metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) object for use in custom lineage. To add lineage relationships to the external metadata object, the user must have the `MODIFY` privilege on the external metadata object, along with privileges on the Unity Catalog object that they are specifying the relationship with.

### CREATE EXTERNAL TABLE   ^[dbxdoc-unity-catalog-privileges-reference#s14]

- **Applicable object types: `EXTERNAL LOCATION`, `STORAGE CREDENTIAL`**

Allows a user to create external tables directly in your cloud tenant using an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) or [storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential). Databricks recommends granting this privilege on an external location rather than storage credential because it's scoped to a path, which allows more control over where users can create external tables in your cloud tenant.

### CREATE EXTERNAL VOLUME   ^[dbxdoc-unity-catalog-privileges-reference#s15]

- **Applicable object types: `EXTERNAL LOCATION`**

Allows a user to create external volumes using an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location).

### CREATE FEATURE   ^[dbxdoc-unity-catalog-privileges-reference#s16]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a [feature](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#feature) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE FEATURE` is granted. Following the principle of least privilege, Databricks recommends granting `CREATE FEATURE` at the schema level. You can also grant `CREATE FEATURE` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create features in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and the `USE SCHEMA` privilege on the schema where the feature is created.

### CREATE FLOW   ^[dbxdoc-unity-catalog-privileges-reference#s17]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to explicitly define a [flow](https://docs.databricks.com/aws/en/data-governance/unity-catalog/flows) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE FLOW` is granted. You can also grant `CREATE FLOW` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create flows in any existing or future schema in the catalog. When a flow is created implicitly with a new target table, `CREATE TABLE` applies instead.

The user must also have the `USE CATALOG` privilege on the catalog and the `USE SCHEMA` privilege on the schema where the flow is created. Adding a flow to an existing target also requires `MODIFY` on the target table.

### CREATE FOREIGN CATALOG   ^[dbxdoc-unity-catalog-privileges-reference#s18]

- **Applicable object types: `CONNECTION`**

Allows a user to create foreign catalogs using a [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) to an external database in a Lakehouse Federation scenario.

### CREATE FOREIGN SECURABLE   ^[dbxdoc-unity-catalog-privileges-reference#s19]

- **Applicable object types: `EXTERNAL LOCATION`**

Allows a user who is creating a foreign catalog to specify [authorized paths](https://docs.databricks.com/aws/en/query-federation/hms-federation-concepts#authorized-paths) that are covered by the [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location).

The user must also have `CREATE CATALOG` on the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) and `CREATE FOREIGN CATALOG` on the [connection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection).

### CREATE FUNCTION   ^[dbxdoc-unity-catalog-privileges-reference#s20]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function). Following the principle of least privilege, Databricks recommends granting `CREATE FUNCTION` at the schema level, which allows users to create functions in that schema. You can also grant `CREATE FUNCTION` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create [functions](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and `USE SCHEMA` on the schema where the function is created.

### CREATE MANAGED STORAGE   ^[dbxdoc-unity-catalog-privileges-reference#s21]

- **Applicable object types: `EXTERNAL LOCATION`**

Allows a user to configure a custom managed storage location within an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) when creating a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) or [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). When used during catalog creation, the specified location becomes the default managed storage for all schemas in that catalog (overriding the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) default). When used during schema creation, the specified location applies to that schema only (overriding any catalog-level default).

### CREATE MATERIALIZED VIEW   ^[dbxdoc-unity-catalog-privileges-reference#s22]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a [materialized view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#materialized-view) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE MATERIALIZED VIEW` is granted. Following the principle of least privilege, Databricks recommends granting `CREATE MATERIALIZED VIEW` at the schema level. You can also grant `CREATE MATERIALIZED VIEW` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create materialized views in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and `USE SCHEMA` on the schema where the materialized view is created.

### CREATE MODEL   ^[dbxdoc-unity-catalog-privileges-reference#s23]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create an MLflow registered [model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model) (which is a type of [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function)) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE MODEL` is granted. Following the principle of least privilege, Databricks recommends granting `CREATE MODEL` at the schema level. You can also grant `CREATE MODEL` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create registered models in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and `USE SCHEMA` on the schema where the model is created.

### CREATE MODEL VERSION   ^[dbxdoc-unity-catalog-privileges-reference#s24]

- **Applicable object types: `MODEL`**

Allows a user to register a new version of an MLflow registered [model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model) (which is a type of [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function)). Does not grant permission to execute, modify, or add tags to a model version.

The user must also have the `USE CATALOG` privilege on the parent catalog and `USE SCHEMA` on the parent schema.

### CREATE SCHEMA   ^[dbxdoc-unity-catalog-privileges-reference#s25]

- **Applicable container objects: `CATALOG`**

Allows a user to create a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) in a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) on which `CREATE SCHEMA` is granted. The user must also have the `USE CATALOG` privilege on the catalog.

### CREATE SECRET   ^[dbxdoc-unity-catalog-privileges-reference#s26]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a secret in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE SECRET` is granted. The user must also have `USE CATALOG` on the catalog and `USE SCHEMA` on the schema where the secret is created. You can also grant `CREATE SECRET` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create secrets in any current or future schema in the catalog. For more information about secrets, see [Secrets in Unity Catalog](https://docs.databricks.com/aws/en/security/secrets/unity-catalog-secrets).

### CREATE SERVICE   ^[dbxdoc-unity-catalog-privileges-reference#s27]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a service in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE SERVICE` is granted. Services include [model services](https://docs.databricks.com/aws/en/ai-gateway/model-services), [model provider services](https://docs.databricks.com/aws/en/ai-gateway/model-provider-services), [MCP services](https://docs.databricks.com/aws/en/agents/mcp-tools/), and [agent services](https://docs.databricks.com/aws/en/ai-gateway/agent-services). Following the principle of least privilege, Databricks recommends granting `CREATE SERVICE` at the schema level. You can also grant `CREATE SERVICE` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create services in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and `USE SCHEMA` on the schema where the service is created.

### CREATE SERVICE CREDENTIAL   ^[dbxdoc-unity-catalog-privileges-reference#s28]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create a [service credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#service-credential) in a Unity Catalog [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore).

### CREATE STORAGE CREDENTIAL   ^[dbxdoc-unity-catalog-privileges-reference#s29]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create a [storage credential](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#storage-credential) in a Unity Catalog [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore).

### CREATE TABLE   ^[dbxdoc-unity-catalog-privileges-reference#s30]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) or [view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE TABLE` is granted. Following the principle of least privilege, Databricks recommends granting `CREATE TABLE` at the schema level. You can also grant `CREATE TABLE` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create tables or views in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and the `USE SCHEMA` privilege on the schema where the table or view is created.

### CREATE VOLUME   ^[dbxdoc-unity-catalog-privileges-reference#s31]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to create a [volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) in a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) on which `CREATE VOLUME` is granted. Following the principle of least privilege, Databricks recommends granting `CREATE VOLUME` at the schema level. You can also grant `CREATE VOLUME` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to create [volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) in any existing or future schema in the catalog.

The user must also have the `USE CATALOG` privilege on the catalog and the `USE SCHEMA` privilege on the schema where the volume is created.

### DELETE   ^[dbxdoc-unity-catalog-privileges-reference#s32]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable object types: `TABLE`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to delete existing data from a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). `DELETE` is one of the fine-grained DML privileges, a least-privilege alternative to `MODIFY`. See [Fine-grained DML privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/fine-grained-dml-privileges).

### EXECUTE   ^[dbxdoc-unity-catalog-privileges-reference#s33]

- **Applicable object types: `FUNCTION`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to invoke a [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) or load a registered [model](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#model) for inference. For functions, `EXECUTE` also grants the ability to view the function definition and metadata. For registered models, `EXECUTE` also grants the ability to view metadata for all model versions and download model files.

Following the principle of least privilege, Databricks recommends granting `EXECUTE` on individual functions. You can also grant `EXECUTE` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) or [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to allow a user to execute all current and future functions within that schema or catalog.

The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

### EXECUTE CLEAN ROOM TASK   ^[dbxdoc-unity-catalog-privileges-reference#s34]

- **Applicable object types: `CLEAN ROOM`**

Allows a user to run tasks (notebooks) in a [clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room). Also enables the user to view clean room details.

### EXTERNAL USE LOCATION   ^[dbxdoc-unity-catalog-privileges-reference#s35]

- **Applicable object types: `EXTERNAL LOCATION`**

Allows a user to obtain a temporary credential to access an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location) from an external processing engine using the Unity Catalog open APIs or Apache Spark.

To avoid accidental data exfiltration, `ALL PRIVILEGES` does not include the `EXTERNAL USE LOCATION` privilege, and external location owners do not have this privilege by default. This means that only users with the `MANAGE` privilege on the external location can grant this privilege.

See [Enable external data access to Unity Catalog](https://docs.databricks.com/aws/en/external-access/admin).

### EXTERNAL USE SCHEMA   ^[dbxdoc-unity-catalog-privileges-reference#s36]

- **Applicable container objects: `SCHEMA`**

Allows a user to be granted a temporary credential to access Unity Catalog tables from an external processing engine using the Unity Catalog open APIs or Iceberg REST APIs.

To avoid accidental data exfiltration, `ALL PRIVILEGES` does not include the `EXTERNAL USE SCHEMA` privilege, and schema owners do not have this privilege by default. Only the [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) owner can grant this privilege.

See [Enable external data access to Unity Catalog](https://docs.databricks.com/aws/en/external-access/admin).

### INSERT   ^[dbxdoc-unity-catalog-privileges-reference#s37]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable object types: `TABLE`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to add new data to a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). `INSERT` is one of the fine-grained DML privileges, a least-privilege alternative to `MODIFY`. See [Fine-grained DML privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/fine-grained-dml-privileges).

### MANAGE   ^[dbxdoc-unity-catalog-privileges-reference#s38]

- **Applicable object types: `CLEAN ROOM`, `CONNECTION`, `EXTERNAL LOCATION`, `EXTERNAL METADATA`, `FEATURE`, `FLOW`, `FUNCTION` (including models), `MATERIALIZED VIEW`, `SECRET`, `SERVICE CREDENTIAL`, `STORAGE CREDENTIAL`, `TABLE`, `VIEW`, `VOLUME`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to manage privileges on, transfer ownership of, and delete an object without being the owner. For a flow, `MANAGE` allows a user to manage privileges on the flow, rename it, and drop it. The pipeline that defines the flow manages its ownership. `MANAGE` is similar to object ownership, but there are some important differences. See [Ownership versus the `MANAGE` privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#ownership-vs-manage).

Users with `MANAGE` are not automatically granted all privileges on the object. They must be granted each specific privilege separately, but users with `MANAGE` can explicitly grant themselves these privileges.

To exercise `MANAGE`, the user must also have the required usage privileges on the object's parent containers. `MANAGE` doesn't require a usage privilege on the same level that it's granted. See [Usage privilege requirements for `MANAGE`](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#manage-usage-requirements).

If `MANAGE` is granted on a container object, the user also gets `MANAGE` on all child objects. For example, granting `MANAGE` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) also explicitly grants `MANAGE` on all child schemas and tables.

`ALL PRIVILEGES` does not include the `MANAGE` privilege.

### MANAGE ACCESS CONTROL   ^[dbxdoc-unity-catalog-privileges-reference#s39]

> [!note]
> `MANAGE ACCESS CONTROL` can be *denied*, through an [ABAC DENY policy](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/deny-policies), but not granted. For details, see [ABAC DENY policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/deny-policies).

Allows a user to manage access control on an object without granting the full `MANAGE` privilege. A [child privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#composite-child-privileges) of `MANAGE`, it grants a subset of `MANAGE`'s capabilities, including:

- Granting and revoking privileges
- Transferring ownership
- Creating and managing [attribute-based access control (ABAC)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/) policies
- Configuring [access request destinations](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/access-request-destinations)
- Managing [workspace-catalog bindings](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/workspace-catalog-binding), when granted on a catalog

### MANAGE ALLOWLIST   ^[dbxdoc-unity-catalog-privileges-reference#s40]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to add, modify, and remove entries in the allowlist that controls which init scripts, JAR files, and Maven coordinates can run on Unity Catalog-enabled clusters configured with standard access mode. By default, the allowlist is empty.

Because users with `MANAGE ALLOWLIST` can control what code runs on standard access mode compute, Databricks recommends granting this privilege to metastore admins and trusted platform administrators only.

See [Allowlist libraries and init scripts on compute with standard access mode (formerly shared access mode)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/allowlist).

### MODIFY   ^[dbxdoc-unity-catalog-privileges-reference#s41]

- **Applicable object types: `EXTERNAL METADATA`, `TABLE`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

When applied to a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table), allows a user to insert, update, and delete data in the table. The user must also have `SELECT` on the table, `USE SCHEMA` on the parent schema, and `USE CATALOG` on the parent catalog.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `MODIFY` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) to automatically grant `MODIFY` on all current and future tables in the schema. Similarly, you can grant `MODIFY` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `MODIFY` on all current and future tables in the catalog.

When applied to an [external metadata](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-metadata) object, allows a user to add lineage relationships to that object.

> [!note]
> `MODIFY` cannot be granted on a [foreign table](https://docs.databricks.com/aws/en/tables/foreign) because foreign tables are read-only.

### MODIFY CLEAN ROOM   ^[dbxdoc-unity-catalog-privileges-reference#s42]

- **Applicable object types: `CLEAN ROOM`**

Allows a user to update a [clean room](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#clean-room), which includes adding and removing data assets, adding and removing notebooks, and updating comments. Also enables the user to view clean room details.

### READ FEATURE   ^[dbxdoc-unity-catalog-privileges-reference#s43]

- **Applicable object types: `FEATURE`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to read a [feature](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#feature) 's metadata. This privilege does not grant access to feature data in source or materialized output tables. To read that data for model inference or training, the user must also have [`SELECT`](#select) on the applicable tables. The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `READ FEATURE` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) to automatically grant `READ FEATURE` on all current and future features in the schema. Similarly, you can grant `READ FEATURE` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `READ FEATURE` on all current and future features in the catalog.

### READ FILES   ^[dbxdoc-unity-catalog-privileges-reference#s44]

- **Applicable object types: `EXTERNAL LOCATION`**

Allows a user to read files directly from cloud object storage configured as an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location). Databricks recommends against reading files directly from cloud object storage. Instead, manage read access to data in cloud object storage using [volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) and the `READ VOLUME` privilege. See [External locations](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices#external-loc).

`READ FILES` is also required for write operations on external locations. Any principal that has the `WRITE FILES` privilege only on an external location receives a `PERMISSION_DENIED` error when attempting to write files. See [WRITE FILES](#write-files).

### READ FLOW   ^[dbxdoc-unity-catalog-privileges-reference#s45]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable object types: `FLOW`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to describe a [flow](https://docs.databricks.com/aws/en/data-governance/unity-catalog/flows) and read its definition and state. The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `READ FLOW` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) or [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant it on all current and future flows in the schema or catalog.

### READ METADATA   ^[dbxdoc-unity-catalog-privileges-reference#s46]

- **Applicable object types: `CLEAN ROOM`, `CONNECTION`, `EXTERNAL LOCATION`, `EXTERNAL METADATA`, `FEATURE`, `FLOW`, `FUNCTION` (including models), `MATERIALIZED VIEW`, `SECRET`, `SERVICE`, `SERVICE CREDENTIAL`, `STORAGE CREDENTIAL`, `TABLE`, `VIEW`, `VOLUME`**
- **Applicable container objects: Unity Catalog metastore, `SCHEMA`, `CATALOG`**

Allows a user to view all of an object's metadata without granting the ability to modify the object or read its data. `READ METADATA` provides read-only visibility into the same metadata available to the object's owner or a user with `MANAGE`, including security-sensitive information that `BROWSE` doesn't expose. This includes, but is not limited to:

- Privilege grants
- [Row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/)
- [Attribute-based access control (ABAC) policies](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/)
- [View](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view) and [function](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#function) definitions
- Credential details, such as storage credential names and IDs

`READ METADATA` is intended for users who inspect and debug access controls, such as security auditors, data governance teams, and site reliability engineers (SREs). Because `READ METADATA` exposes sensitive metadata, Databricks recommends granting this privilege only to trusted principals. To let users discover objects and view basic metadata without exposing this sensitive information, grant `BROWSE` instead. See [BROWSE](#browse).

`READ METADATA` is a [child privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#composite-child-privileges) of `MANAGE`. Like `MANAGE`, it is not included in `ALL PRIVILEGES` and must be granted explicitly. See [MANAGE](#manage).

To exercise `READ METADATA`, the user must also have the required usage privileges on the object's parent containers. `READ METADATA` doesn't require a usage privilege on the same level that it's granted. No usage privileges are required when `READ METADATA` is granted on the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) or on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog). See [Usage privilege requirements for `MANAGE`](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#manage-usage-requirements).

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), granting `READ METADATA` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) or [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) automatically grants it on all current and future objects they contain. Unlike other metastore-level privileges, `READ METADATA` granted on the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) also inherits down to all objects in the metastore.

### READ SECRET   ^[dbxdoc-unity-catalog-privileges-reference#s47]

- **Applicable object types: `SECRET`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to retrieve a secret value from a notebook or job, using `dbutils` or the Unity Catalog REST API. Only `READ SECRET` and ownership of the secret return its value. The user must also have `USE SCHEMA` on the parent schema and `USE CATALOG` on the parent catalog.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `READ SECRET` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) or [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant it on all current and future secrets in the schema or catalog. For more information about secrets, see [Secrets in Unity Catalog](https://docs.databricks.com/aws/en/security/secrets/unity-catalog-secrets).

### READ VOLUME   ^[dbxdoc-unity-catalog-privileges-reference#s48]

- **Applicable object types: `VOLUME`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to read files and directories stored inside a [volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume). The user must also have `USE SCHEMA` on the parent schema and `USE CATALOG` on the parent catalog.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `READ VOLUME` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) to automatically grant `READ VOLUME` on all current and future volumes in the schema. Similarly, you can grant `READ VOLUME` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `READ VOLUME` on all current and future volumes in the catalog.

### REFRESH   ^[dbxdoc-unity-catalog-privileges-reference#s49]

- **Applicable object types: `MATERIALIZED VIEW`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to refresh a materialized view. The user must also have `USE SCHEMA` on the parent schema and `USE CATALOG` on the parent catalog.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `REFRESH` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) to automatically grant `REFRESH` on all current and future materialized views in the schema. Similarly, you can grant `REFRESH` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `REFRESH` on all current and future materialized views in the catalog.

### REFRESH FLOW   ^[dbxdoc-unity-catalog-privileges-reference#s50]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable object types: `FLOW`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to refresh a [flow](https://docs.databricks.com/aws/en/data-governance/unity-catalog/flows). The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `REFRESH FLOW` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) or [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant it on all current and future flows in the schema or catalog.

### SELECT   ^[dbxdoc-unity-catalog-privileges-reference#s51]

- **Applicable object types: `MATERIALIZED VIEW`, `SHARE`, `TABLE`, `VIEW`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

When applied to a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table), [view](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#view), or materialized view, allows a user to select from the object. The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema. When applied to a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share), allows a [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) to select from the share.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `SELECT` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) to automatically grant `SELECT` on all current and future tables and views in the schema. Similarly, you can grant `SELECT` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `SELECT` on all current and future tables and views in the catalog.

### UPDATE   ^[dbxdoc-unity-catalog-privileges-reference#s52]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable object types: `TABLE`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to modify existing data in a [table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table). `UPDATE` is one of the fine-grained DML privileges, a least-privilege alternative to `MODIFY`. See [Fine-grained DML privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/fine-grained-dml-privileges).

### USE CATALOG   ^[dbxdoc-unity-catalog-privileges-reference#s53]

- **Applicable container objects: `CATALOG`**

`USE CATALOG` is a [usage privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges). Generally, users need this privilege to interact with any object within the [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog). `USE CATALOG` does not grant access to the catalog itself or to any specific objects within it.

For example, to read from a table, a user needs `SELECT` on the table, `USE CATALOG` on the parent catalog, and `USE SCHEMA` on the parent schema.

`USE CATALOG` also provides an important access control boundary for catalog owners. Even if a table owner grants `SELECT` on a table to another user, that user cannot access the table unless they also have `USE CATALOG` on the parent catalog. Because only catalog owners or users with `MANAGE` on the catalog can grant `USE CATALOG`, catalog owners retain control over which users can access their objects, regardless of what individual table or schema owners grant.

`USE CATALOG` is not required to discover or read object metadata if the user has the [`BROWSE`](#browse) privilege on that catalog.

### USE CONNECTION   ^[dbxdoc-unity-catalog-privileges-reference#s54]

- **Applicable object types: `CONNECTION`**

Allows a user to list and view details about [connections](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#connection) to external databases in a [Lakehouse Federation](https://docs.databricks.com/aws/en/query-federation/) scenario. `USE CONNECTION` is also required to use the [`remote_query` function](https://docs.databricks.com/aws/en/query-federation/remote-queries) to run SQL queries directly on external databases.

### USE SCHEMA   ^[dbxdoc-unity-catalog-privileges-reference#s55]

- **Applicable container objects: `SCHEMA`, `CATALOG`**

`USE SCHEMA` is a [usage privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges). Generally, users need this privilege to interact with any object within the [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema). `USE SCHEMA` does not grant access to the schema itself or to any specific objects within it.

For example, to read from a table, a user needs `SELECT` on the table, `USE SCHEMA` on the parent schema, and `USE CATALOG` on the parent catalog.

`USE SCHEMA` also provides an important access control boundary for schema owners. Even if a table owner grants `SELECT` on a table to another user, that user cannot access the table unless they also have `USE SCHEMA` on the parent schema. Because only schema owners or users with `MANAGE` on the schema can grant `USE SCHEMA`, schema owners retain control over which users can access their objects, regardless of what individual table owners grant.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `USE SCHEMA` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `USE SCHEMA` on all current and future schemas in the catalog.

`USE SCHEMA` is not required to discover or read object metadata if the user has the [`BROWSE`](#browse) privilege on the parent catalog.

### WRITE FILES   ^[dbxdoc-unity-catalog-privileges-reference#s56]

- **Applicable object types: `EXTERNAL LOCATION`**

Allows a user to write files directly to cloud object storage configured as an [external location](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#external-location). Databricks recommends against writing files directly to cloud object storage. Instead, manage write access to data in cloud object storage using [volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume) and the `WRITE VOLUME` privilege. For more guidance, see [Managed and external volumes](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices#managed-external-volumes).

> [!note]
> `WRITE FILES` requires `READ FILES` to also be granted on the same external location. Write operations on cloud object storage involve metadata checks and path validation that require read access.

### WRITE FLOW   ^[dbxdoc-unity-catalog-privileges-reference#s57]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

- **Applicable object types: `FLOW`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to reset or rewind a [flow](https://docs.databricks.com/aws/en/data-governance/unity-catalog/flows) 's streaming checkpoint. The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `WRITE FLOW` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) or [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant it on all current and future flows in the schema or catalog.

### WRITE SECRET   ^[dbxdoc-unity-catalog-privileges-reference#s58]

- **Applicable object types: `SECRET`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to update a secret value, without access to the current value. The user must also have `USE SCHEMA` on the parent schema and `USE CATALOG` on the parent catalog.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `WRITE SECRET` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) or [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant it on all current and future secrets in the schema or catalog. For more information about secrets, see [Secrets in Unity Catalog](https://docs.databricks.com/aws/en/security/secrets/unity-catalog-secrets).

### WRITE VOLUME   ^[dbxdoc-unity-catalog-privileges-reference#s59]

- **Applicable object types: `VOLUME`**
- **Applicable container objects: `SCHEMA`, `CATALOG`**

Allows a user to add, remove, or modify files and directories stored inside a [volume](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#volume). The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

Due to [privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance), you can grant `WRITE VOLUME` on a [schema](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#schema) to automatically grant `WRITE VOLUME` on all current and future volumes in the schema. Similarly, you can grant `WRITE VOLUME` on a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) to automatically grant `WRITE VOLUME` on all current and future volumes in the catalog.

## Privileges that apply only to OpenSharing or Databricks Marketplace   ^[dbxdoc-unity-catalog-privileges-reference#s60]

This section provides details about the privileges that apply only to OpenSharing.

### CREATE PROVIDER   ^[dbxdoc-unity-catalog-privileges-reference#s61]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create an OpenSharing [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) object in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). A provider identifies an organization or group of users that shares data using OpenSharing. Provider objects are created by a user in the [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) 's Databricks account. See [What is OpenSharing?](https://docs.databricks.com/aws/en/opensharing/).

### CREATE RECIPIENT   ^[dbxdoc-unity-catalog-privileges-reference#s62]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create an OpenSharing [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) object in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). A recipient identifies an organization or group of users that receives shared data using OpenSharing. Recipient objects are created by a user in the [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) 's Databricks account. See [What is OpenSharing?](https://docs.databricks.com/aws/en/opensharing/).

### CREATE SHARE   ^[dbxdoc-unity-catalog-privileges-reference#s63]

- **Applicable container objects: Unity Catalog metastore**

Allows a user to create a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore). A share is a logical grouping of [tables](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) and other assets that a [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) intends to share using OpenSharing.

### SET SHARE PERMISSION   ^[dbxdoc-unity-catalog-privileges-reference#s64]

- **Applicable container objects: Unity Catalog metastore**

In OpenSharing, `SET SHARE PERMISSION` allows a [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) user to set permissions on a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share), including granting [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) access. To grant a [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) access to a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share), the user must also have `USE SHARE`, and either `USE RECIPIENT` or ownership of the [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) object. Only a metastore admin can transfer ownership of a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share). See [Update shares](https://docs.databricks.com/aws/en/opensharing/manage-share#update).

### USE MARKETPLACE ASSETS   ^[dbxdoc-unity-catalog-privileges-reference#s65]

- **Applicable container objects: Unity Catalog metastore**

*Enabled by default for all Unity Catalog [metastores](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore).* In Databricks Marketplace, `USE MARKETPLACE ASSETS` allows a user to get or request access to data products in Marketplace listings. It also allows a user to access the read-only [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog) that is created when a [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) shares a data product.

Without this privilege, users must have the `CREATE CATALOG` and `USE PROVIDER` privileges, or the metastore admin role. Granting `USE MARKETPLACE ASSETS` instead allows administrators to limit the number of users with those more powerful privileges.

### USE PROVIDER   ^[dbxdoc-unity-catalog-privileges-reference#s66]

- **Applicable container objects: Unity Catalog metastore**

In OpenSharing, `USE PROVIDER` allows a [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) user to view all [providers](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) and their associated [shares](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) (read-only). Combined with `CREATE CATALOG`, `USE PROVIDER` also allows a [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) user who is not a metastore admin to mount a [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) as a [catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#catalog). This allows administrators to limit the number of users with the metastore admin role.

### USE RECIPIENT   ^[dbxdoc-unity-catalog-privileges-reference#s67]

- **Applicable container objects: Unity Catalog metastore**

In OpenSharing, `USE RECIPIENT` allows a [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) user to view all [recipients](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) (read-only), including recipient details, authentication status, and the [shares](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) the [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) has shared with each [recipient](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient). A [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) user does not need to be a metastore admin to use this privilege.

In [Databricks Marketplace](https://docs.databricks.com/aws/en/marketplace/), `USE RECIPIENT` allows [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) users to view listings and consumer requests in the Provider console.

### USE SHARE   ^[dbxdoc-unity-catalog-privileges-reference#s68]

- **Applicable container objects: Unity Catalog metastore**

In OpenSharing, `USE SHARE` allows a [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) user to view all [shares](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) in the [metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore) (read-only), including the assets ([tables](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#table) and notebooks) in each [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) and the [share](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#share) 's [recipients](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#recipient). A [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) user does not need to be a metastore admin to use this privilege.

In [Databricks Marketplace](https://docs.databricks.com/aws/en/marketplace/), `USE SHARE` allows [provider](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#provider) users to view details about the data shared in a listing.

## Liên kết
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#ACCESS]] — mục con *ACCESS*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#ALL PRIVILEGES]] — mục con *ALL PRIVILEGES*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#APPLY TAG]] — mục con *APPLY TAG*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#BROWSE]] — mục con *BROWSE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE CATALOG]] — mục con *CREATE CATALOG*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE CLEAN ROOM]] — mục con *CREATE CLEAN ROOM*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE CONNECTION]] — mục con *CREATE CONNECTION*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE EXTERNAL LOCATION]] — mục con *CREATE EXTERNAL LOCATION*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE EXTERNAL METADATA]] — mục con *CREATE EXTERNAL METADATA*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE EXTERNAL TABLE]] — mục con *CREATE EXTERNAL TABLE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE EXTERNAL VOLUME]] — mục con *CREATE EXTERNAL VOLUME*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE FEATURE]] — mục con *CREATE FEATURE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE FLOW]] — mục con *CREATE FLOW*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE FOREIGN CATALOG]] — mục con *CREATE FOREIGN CATALOG*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE FOREIGN SECURABLE]] — mục con *CREATE FOREIGN SECURABLE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE FUNCTION]] — mục con *CREATE FUNCTION*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE MANAGED STORAGE]] — mục con *CREATE MANAGED STORAGE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE MATERIALIZED VIEW]] — mục con *CREATE MATERIALIZED VIEW*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE MODEL]] — mục con *CREATE MODEL*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE MODEL VERSION]] — mục con *CREATE MODEL VERSION*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE SCHEMA]] — mục con *CREATE SCHEMA*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE SECRET]] — mục con *CREATE SECRET*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE SERVICE]] — mục con *CREATE SERVICE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE SERVICE CREDENTIAL]] — mục con *CREATE SERVICE CREDENTIAL*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE STORAGE CREDENTIAL]] — mục con *CREATE STORAGE CREDENTIAL*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE TABLE]] — mục con *CREATE TABLE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#CREATE VOLUME]] — mục con *CREATE VOLUME*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#DELETE]] — mục con *DELETE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#EXECUTE]] — mục con *EXECUTE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#EXECUTE CLEAN ROOM TASK]] — mục con *EXECUTE CLEAN ROOM TASK*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#EXTERNAL USE LOCATION]] — mục con *EXTERNAL USE LOCATION*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#EXTERNAL USE SCHEMA]] — mục con *EXTERNAL USE SCHEMA*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#INSERT]] — mục con *INSERT*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#MANAGE]] — mục con *MANAGE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#MANAGE ACCESS CONTROL]] — mục con *MANAGE ACCESS CONTROL*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#MANAGE ALLOWLIST]] — mục con *MANAGE ALLOWLIST*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#MODIFY]] — mục con *MODIFY*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#MODIFY CLEAN ROOM]] — mục con *MODIFY CLEAN ROOM*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#READ FEATURE]] — mục con *READ FEATURE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#READ FILES]] — mục con *READ FILES*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#READ FLOW]] — mục con *READ FLOW*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#READ METADATA]] — mục con *READ METADATA*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#READ SECRET]] — mục con *READ SECRET*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#READ VOLUME]] — mục con *READ VOLUME*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#REFRESH]] — mục con *REFRESH*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#REFRESH FLOW]] — mục con *REFRESH FLOW*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#SELECT]] — mục con *SELECT*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#UPDATE]] — mục con *UPDATE*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#USE CATALOG]] — mục con *USE CATALOG*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#USE CONNECTION]] — mục con *USE CONNECTION*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#USE SCHEMA]] — mục con *USE SCHEMA*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#WRITE FILES]] — mục con *WRITE FILES*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#WRITE FLOW]] — mục con *WRITE FLOW*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#WRITE SECRET]] — mục con *WRITE SECRET*
- [[#Detailed Unity Catalog privileges reference]] **DETAILS** → [[#WRITE VOLUME]] — mục con *WRITE VOLUME*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#CREATE PROVIDER]] — mục con *CREATE PROVIDER*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#CREATE RECIPIENT]] — mục con *CREATE RECIPIENT*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#CREATE SHARE]] — mục con *CREATE SHARE*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#SET SHARE PERMISSION]] — mục con *SET SHARE PERMISSION*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#USE MARKETPLACE ASSETS]] — mục con *USE MARKETPLACE ASSETS*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#USE PROVIDER]] — mục con *USE PROVIDER*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#USE RECIPIENT]] — mục con *USE RECIPIENT*
- [[#Privileges that apply only to OpenSharing or Databricks Marketplace]] **DETAILS** → [[#USE SHARE]] — mục con *USE SHARE*

## Liên quan
- [[dbx-unity-catalog-securable-objects-reference]] — trang gốc có link tới trang *Unity Catalog securable objects reference*
- [[dbx-manage-privileges-in-unity-catalog]] — trang gốc có link tới trang *Manage privileges in Unity Catalog*
- [[dbx-unity-catalog-permissions-model-concepts]] — trang gốc có link tới trang *Unity Catalog permissions model concepts*
- [[dbx-attribute-based-access-control-in-unity-catalog]] — trang gốc có link tới trang *Attribute-based access control in Unity Catalog*
- [[dbx-unity-catalog-best-practices]] — trang gốc có link tới trang *Unity Catalog best practices*
- [[dbx-row-filters-and-column-masks]] — trang gốc có link tới trang *Row filters and column masks*
- [[dbx-connect-to-external-databases-and-catalogs]] — trang gốc có link tới trang *Connect to external databases and catalogs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-unity-catalog-privileges-reference]] (silver) — https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference
