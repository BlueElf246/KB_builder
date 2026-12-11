---
topic: databricks-docs
sources: [dbxdoc-unity-catalog-securable-objects-reference#s0-s24]
updated: 2026-11-30
---

# Unity Catalog securable objects reference

Trang tài liệu chính thức Databricks (AWS): Learn about securable objects in Unity Catalog. Bài giữ nguyên nội dung gốc (tiếng Anh) của 25 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-unity-catalog-securable-objects-reference#s0]

This page describes all securable objects in Unity Catalog. A [securable object](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#securable-objects) is an object defined in Unity Catalog on which privileges can be granted to a principal (user, service principal, or group).

## The Unity Catalog object hierarchy   ^[dbxdoc-unity-catalog-securable-objects-reference#s1]

Securable objects in Unity Catalog are hierarchical. This hierarchical structure provides the foundation for access control in Unity Catalog.

The [metastore](#metastore) is the top-level securable object. Within this metastore, your data assets live in a three-level namespace that defines its [catalog](#catalog), [schema](#schema), and type of asset, such as [table](#table) (`catalog.schema.table`). The following diagram highlights these securable objects.

![[bronze/attachments/6fafc54dd8e6691c0c190798d3b2a736_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/object-hierarchy-data-objects-f3cc8c2008f012e7deb38e87387dfa64.png)

The preceding diagram shows the following:

- [**Catalogs**](#catalog) are the top-level layer for your data assets. Catalogs exist directly under the metastore. They are used to organize your data and AI assets, typically by organizational units or software development lifecycle scopes.
	- [**Schemas**](#schema) exist within catalogs. They organize data and AI assets into categories that are more granular than catalogs. A schema may represent a single use case, project, or team sandbox.
		- [**Tables**](#table) are collections of structured data organized by rows and columns.
		- [**Views**](#view) are saved queries against other tables or views.
		- [**Volumes**](#volume) represent collections of unstructured data in cloud object storage.
		- [**Functions**](#function) are units of reusable logic that return a scalar value or set of rows.
		- [**Models**](#model) are versioned or unversioned AI models registered in Unity Catalog.
		- [**Services**](#service) are governed, invocable AI assets, such as model services and MCP services.
		- [**Secrets**](#secret) store sensitive values, such as credentials and tokens, that you can govern in Unity Catalog and use in code without exposing the value.
		- [**Flows**](#flow) (Beta) are pipeline queries that incrementally load and process data into a target table.

There are also many other securable objects in Unity Catalog. All of these objects exist directly under the metastore. The following diagram highlights these securable objects.

![[bronze/attachments/d9e8a59bc81def0187eca80f92fcd268_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/object-hierarchy-non-data-objects-d9b05f9acf0bf1cb79120b7c88944e85.png)

These securable objects can be broadly categorized into two groups. The first group includes objects that manage access to cloud storage and other external data sources and services:

- [**Storage credentials**](#storage-credential) are objects that represent the authentication information required to access a specific path in cloud storage.
- [**External locations**](#external-location) are objects that represent a specific path in cloud storage. It also includes a reference to the storage credential required to access that path.
- An [**external metadata**](#external-metadata) object is used to define custom data lineage relationships for systems that operate outside of Unity Catalog.
- [**Service credentials**](#service-credential) are objects that represent the authentication information required to access external cloud services.
- [**Connections**](#connection) are objects that represent a connection to an external database system.

The second group includes objects that manage access to data and AI asset sharing across metastore or organizational boundaries:

- [**Shares**](#share) are objects that represent a logical grouping of data assets that you intend to share with external [recipients](#recipient).
- [**Providers**](#provider) are objects that represent an external organization or group of users that has shared data with your organization.
- [**Recipients**](#recipient) are objects that represent an external organization or group of users that a [provider](#provider) shares data with.
- [**Clean rooms**](#clean-room) are objects that represent a secure environment for collaborating with other organizations without exposing underlying data.

The following sections describe each securable object in greater detail.

## Metastore   ^[dbxdoc-unity-catalog-securable-objects-reference#s2]

The **metastore** is the top-level securable object in Unity Catalog. A metastore contains all securable objects registered in Unity Catalog in a single cloud region. These objects include not only the catalogs that organize your data, but also objects that control how data is accessed and shared, such as service credentials, storage credentials, external locations, connections, shares, recipients, providers, and clean rooms.

The following table summarizes important details about the metastore:

| Detail | Description |
| --- | --- |
| Scope | A metastore is scoped to a single cloud region. Your organization requires one metastore per region in which it operates. A single metastore can be attached to multiple workspaces in the same region. Permission grants in a metastore apply to all workspaces attached to that metastore. In other words, a privilege granted in one workspace is effective in all other workspaces sharing that metastore. |
| Metastore privileges | Privileges on the metastore allow operations at the metastore level. For example, `CREATE CATALOG` allows a user to create a catalog within the metastore. However, this doesn't grant the user access to data within the catalog. For the complete list of applicable privileges, see the [privilege types table](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference#privilege-types).  Importantly, privileges granted at the metastore level do not inherit to child objects in the hierarchy. Metastore-level grants are scoped to metastore-level operations only. This differs from the privilege inheritance behavior for catalog and schema grants, where inherited privileges automatically apply to all current and future child objects. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |
| Metastore admins | The metastore admin is an optional role in Databricks. It is assigned by account admins. Certain capabilities are available only to metastore admins, including deleting the metastore, managing workspace assignments, and taking ownership of any object in the metastore, which gives indirect access to all data in the metastore. These capabilities cannot be granted through standard privilege grants. See [Metastore admins](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/admin-privileges#metastore-admins).  When a workspace is enabled for Unity Catalog automatically, workspace admins receive a default set of metastore-level privileges, including `CREATE CATALOG`, `CREATE STORAGE CREDENTIAL`, and `CREATE EXTERNAL LOCATION`. These do not transfer to other workspaces attached to the same metastore. See [Workspace admin privileges when workspaces are enabled for Unity Catalog automatically](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/admin-privileges#workspace-admins-auto). |

## Catalog   ^[dbxdoc-unity-catalog-securable-objects-reference#s3]

Within a [metastore](#metastore), a **catalog** is the first and highest-level layer for your data assets. Catalogs are [container objects](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#container-objects). A catalog contains schemas, which in turn contain tables, views, volumes, and functions.

We frequently refer to the "three-level namespace" (`catalog`.`schema`.`table`) for data in Unity Catalog. Here, the catalog is the first layer of the three-level namespace.

The following table summarizes important details about catalogs:

| Detail | Description |
| --- | --- |
| Inheritance | Privileges granted on a catalog automatically apply to all current and future schemas, tables, views, volumes, and functions within it. For example, granting `SELECT` on a catalog allows a user to read any table in that catalog (with the appropriate `USE CATALOG` and `USE SCHEMA` [usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)). See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance).  Due to inheritance, catalog-level privileges are broad. Be careful when granting them to users. |
| Usage privilege (`USE CATALOG`) | The `USE CATALOG` [usage privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges) is required before a user can interact with any object in a catalog. This is regardless of what privileges they hold on child objects. |
| The `BROWSE` privilege | Granting the `BROWSE` privilege to a user on a catalog allows them to discover and view metadata for all objects in the catalog, including child schemas, tables, views, volumes, and functions, without granting access to data. `BROWSE` can be granted at the catalog level only.  Databricks recommends granting `BROWSE` to the `All account users` group so users can discover data and request access as needed. |
| Workspace binding | By default, a catalog is accessible from all workspaces attached to the same metastore. You can restrict this by binding the catalog to specific workspaces, optionally as read-only. Workspace binding supersedes individual privilege grants. Even a user with an explicit `SELECT` grant cannot access an object in a catalog that is not bound to their workspace. See [Workspace-catalog binding](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/workspace-catalog-binding). |

For more information about catalogs, see [What are catalogs in Databricks?](https://docs.databricks.com/aws/en/catalogs/).

## Schema   ^[dbxdoc-unity-catalog-securable-objects-reference#s4]

Within a [catalog](#catalog), a **schema** (also called a database) is the second layer of the object hierarchy for your data assets. Schemas are [container objects](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#container-objects). A schema contains tables, views, volumes, and functions.

We frequently refer to the *three-level namespace* (that is, `catalog`.`schema`.`table`) for data in Unity Catalog. Here, the schema is the second layer of the three-level namespace.

The following table summarizes important details about schemas:

| Detail | Description |
| --- | --- |
| Inheritance | Privileges granted on a schema automatically apply to all current and future tables, views, volumes, and functions within it. For example, granting `SELECT` on a schema allows a user to read any table in that schema (with the appropriate `USE CATALOG` and `USE SCHEMA` [usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)). See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance).  Due to inheritance, schema-level privileges can be broad. Review what objects are contained in the schema before granting privileges to users. |
| Usage privilege (`USE SCHEMA`) | The `USE SCHEMA` [usage privilege](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges) is required before a user can interact with any object in a schema. This is in addition to `USE CATALOG` on the schema's parent catalog. A `USE SCHEMA` grant does not by itself provide access to data in the schema. |

For more information about schemas, see [Schemas](https://docs.databricks.com/aws/en/schemas/).

## Table   ^[dbxdoc-unity-catalog-securable-objects-reference#s5]

Within a [schema](#schema), a **table** is the primary securable object for structured data in Unity Catalog. Following are the types of tables in Databricks:

- **Managed tables** are tables where the storage location path is determined by Unity Catalog. Importantly, the data itself still lives in your cloud account. Databricks recommends using managed tables to take advantage of the latest table features. See [Unity Catalog managed tables for Delta Lake and Apache Iceberg](https://docs.databricks.com/aws/en/tables/managed).
- **External tables** are tables where you specify the storage location path. Unity Catalog continues to manage the table's metadata, but doesn't manage the data's lifecycle, optimization, storage location, or layout. See [Work with external tables](https://docs.databricks.com/aws/en/tables/external).
- **Foreign tables** are tables from a foreign catalog that are registered in Unity Catalog. See [Work with foreign tables](https://docs.databricks.com/aws/en/tables/foreign).

The following table summarizes important details about tables:

| Detail | Description |
| --- | --- |
| Usage privileges | To access a table, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to the relevant table-level privilege such as `SELECT` or `MODIFY`. |
| Inheritance | Table privileges can be inherited from the parent schema or catalog. For example, granting `SELECT` on a schema automatically grants `SELECT` on all current and future tables in that schema. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |
| Read and write access | Use `SELECT` to grant read access and `MODIFY` to grant write access. Alternatively, grant finer-grained write access with the `INSERT`, `UPDATE`, and `DELETE` privileges ([Beta](https://docs.databricks.com/aws/en/release-notes/release-types)). See [Fine-grained DML privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/fine-grained-dml-privileges). Foreign tables accessed through [Lakehouse Federation](https://docs.databricks.com/aws/en/query-federation/) are read-only and do not support write access. |

For more information about tables, see [Databricks tables](https://docs.databricks.com/aws/en/tables/).

## View   ^[dbxdoc-unity-catalog-securable-objects-reference#s6]

Within a [schema](#schema), a **view** is a read-only object defined by a stored SQL query over one or more tables or other views. Views recompute results on every query.

The following table summarizes important details about views:

| Detail | Description |
| --- | --- |
| Usage privileges | To access a view, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to `SELECT` on the view.  The user doesn't need privileges on the underlying tables that the view queries. The view owner's privileges are used to resolve the underlying tables at query time. For table owners, this makes views useful for restricting access to specific rows or columns without exposing the underlying tables directly. |
| Inheritance | `SELECT` granted at the schema or catalog level applies to all current and future views in that schema or catalog. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |

For more information about views, see [What is a view?](https://docs.databricks.com/aws/en/views/).

### Materialized view   ^[dbxdoc-unity-catalog-securable-objects-reference#s7]

A **materialized view** is a view that pre-computes and stores its query results. Results reflect the state of data at the time the materialized view was last refreshed.

The permissions model for materialized views is the same as that of standard views. In addition to `SELECT` and `MANAGE`, materialized views support the `REFRESH` privilege, which allows a user to trigger a refresh of the materialized view's results. Users with only `SELECT` and the appropriate [usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges) can query the stored results but cannot trigger a refresh.

See [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views).

### Metric view   ^[dbxdoc-unity-catalog-securable-objects-reference#s8]

A **metric view** is a read-only object that defines a set of reusable metric definitions based on one or more tables, views, or SQL queries. Users query a metric view as they would a standard view.

The permissions model for materialized views is the same as that of standard views. Users need `SELECT` and the appropriate [usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges) to query the metric view. The metric view owner's privileges are used to resolve the underlying data sources at query time.

For more information about metric views, see [Unity Catalog metric views](https://docs.databricks.com/aws/en/uc-semantics/metric-views/).

## Flow   ^[dbxdoc-unity-catalog-securable-objects-reference#s9]

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

To participate in the Beta, contact your Databricks account team.

Within a [schema](#schema), a **flow** is a securable object that represents a query in an Lakeflow pipeline that incrementally loads and processes data into a target streaming table or materialized view. The pipeline that defines the flow creates and manages it, and a single target table can receive data from more than one flow.

The following table summarizes important details about flows:

| Detail | Description |
| --- | --- |
| Usage privileges | To access a flow, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to a privilege on the flow. |
| Flow privileges | Use `READ FLOW` to grant the ability to describe a flow and read its state, `REFRESH FLOW` to refresh it, and `WRITE FLOW` to reset or rewind its streaming checkpoint. `MANAGE` allows a user to manage privileges on the flow, rename it, and drop it. To create a flow, a user needs `CREATE FLOW` on the schema and `MODIFY` on the target table. |
| Inheritance | Flow privileges granted at the schema or catalog level apply to all current and future flows in that schema or catalog. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |

For more information about flows in Unity Catalog, see [Flows in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/flows).

## Volume   ^[dbxdoc-unity-catalog-securable-objects-reference#s10]

Within a [schema](#schema), a **volume** is a securable object for unstructured data in cloud storage. Volumes can be managed (storage location determined by Unity Catalog) or external (you specify the storage path). Unlike tables and views, volumes do not support SQL query operations — they provide file-level read and write access to data in cloud storage. Following are the types of volumes in Databricks:

- **Managed volumes** are volumes where the storage location path is determined by Unity Catalog. Importantly, the data itself still lives in your cloud account. Databricks recommends using managed volumes to have Unity Catalog automatically govern all data access.
- **External volumes** are volumes where you specify the storage location path. You can use external volumes if you require external system access outside of Databricks, but be wary that external systems can bypass Unity Catalog governance.

The following table summarizes important details about volumes:

| Detail | Description |
| --- | --- |
| Usage privileges | To access files in a volume, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to `READ VOLUME` or `WRITE VOLUME` on the volume. |
| Read and write access | Use `READ VOLUME` to grant the ability to read files and directories stored in a volume, and `WRITE VOLUME` to grant the ability to add, modify, or delete files. |
| Inheritance | `READ VOLUME` and `WRITE VOLUME` granted at the schema or catalog level apply to all current and future volumes in that schema or catalog. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |

For more information about volumes, see [What are Unity Catalog volumes?](https://docs.databricks.com/aws/en/volumes/).

## Function   ^[dbxdoc-unity-catalog-securable-objects-reference#s11]

Within a [schema](#schema), a **function** is a securable object in Unity Catalog that represents reusable, executable logic. Functions include user-defined functions (UDFs), stored procedures, and registered models (MLflow models registered in Unity Catalog).

- **User-defined functions (UDFs)** are custom functions written in SQL or Python that can be called in SQL queries and notebooks. See [What are user-defined functions (UDFs)?](https://docs.databricks.com/aws/en/udf/).
- **Stored procedures** are user-defined routines that execute a sequence of SQL statements and may include side effects such as inserting or updating data.
- **Registered models** are MLflow machine learning models registered in Unity Catalog. In Unity Catalog, registered models are implemented as a type of function. See [Manage model lifecycle in Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/).

The following table summarizes important details about functions:

| Detail | Description |
| --- | --- |
| Usage privileges | To execute a function or load a registered model, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to `EXECUTE` on the function. |
| The `EXECUTE` privilege | Granting `EXECUTE` to a user on a function allows them to call the function and view its definition and metadata. For registered models, `EXECUTE` also allows the user to view metadata for all versions of the registered model and to download model files. |
| Inheritance | `EXECUTE` granted at the schema or catalog level applies to all current and future functions in that schema or catalog. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |

### Model   ^[dbxdoc-unity-catalog-securable-objects-reference#s12]

A **model** is a versioned or unversioned AI model stored in Unity Catalog. A model is a container that can hold multiple versions. If you use MLflow to train the model, the artifacts and metadata for each training run are stored as **model versions** within it.

The permissions model for registered models is the same as that of functions. The following additional privileges apply specifically to models:

- `APPLY TAG`: Allows adding and editing tags on a model and its versions. The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.
- `CREATE MODEL VERSION`: Allows a user to register new versions of a model without granting the ability to execute, modify, or add tags to the model. The user must also have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema.

Creating a model requires the `CREATE MODEL` privilege on the parent schema or catalog. Granting `CREATE MODEL` on a catalog allows creating models in any schema in that catalog.

For more information about models, see [Manage model lifecycle in Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/).

## Service   ^[dbxdoc-unity-catalog-securable-objects-reference#s13]

Within a [schema](#schema), a **service** is a securable object that represents a governed, invocable AI asset. Services let you manage access to AI traffic with the same privileges you use for data. Unity Catalog supports the following service types, currently in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types):

- **Model services** expose LLM endpoints that you can invoke and share across workspaces. See [Custom model services](https://docs.databricks.com/aws/en/ai-gateway/model-services).
- **Model provider services** store connection details and encrypted credentials for external model providers, so teams can query external models without accessing those credentials. See [Model providers external to Databricks](https://docs.databricks.com/aws/en/ai-gateway/model-provider-services).
- **MCP services** register MCP servers so you can govern which tools agents use. See [MCPs](https://docs.databricks.com/aws/en/agents/mcp-tools/).
- **Agent services** register agents so you can govern who can invoke them. See [Register agents (agent services)](https://docs.databricks.com/aws/en/ai-gateway/agent-services).

The following table summarizes important details about services:

| Detail | Description |
| --- | --- |
| Usage privileges | To invoke a service, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to `EXECUTE` on the service. |
| The `CREATE SERVICE` privilege | Creating a service requires the `CREATE SERVICE` privilege on the parent schema or catalog. |
| The `EXECUTE` privilege | Granting `EXECUTE` on a service allows a user to invoke it. This is the same privilege used for functions and models. |

For more information about governing AI services, see [AI governance in Unity Catalog](https://docs.databricks.com/aws/en/ai-gateway/).

## Secret   ^[dbxdoc-unity-catalog-securable-objects-reference#s14]

Within a [schema](#schema), a **secret** is a securable object that stores a sensitive value, such as a credential or an API token. Secrets let you govern access to sensitive values in Unity Catalog and use them in code and UDFs without exposing the value. Secrets are part of the three-level namespace (`catalog.schema.secret`).

The following table summarizes important details about secrets:

| Detail | Description |
| --- | --- |
| Usage privileges | To use a secret, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to the relevant secret-level privilege. |
| Secret privileges | `CREATE SECRET` allows a user to create secrets in a schema. `READ SECRET` allows a user to retrieve a secret value. `WRITE SECRET` allows a user to update a secret value. `READ METADATA` allows a user to see a secret and its metadata, including its grants, without access to its value. `APPLY TAG` allows a user to add and edit tags on a secret. |
| Inheritance | Secret privileges granted at the catalog or schema level apply to all current and future secrets in that catalog or schema. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |

For more information about secrets in Unity Catalog, see [Secrets in Unity Catalog](https://docs.databricks.com/aws/en/security/secrets/unity-catalog-secrets).

## Feature   ^[dbxdoc-unity-catalog-securable-objects-reference#s15]

Within a [schema](#schema), a **feature** is a securable object in Unity Catalog that represents the stored definition of a machine learning feature: its source data, its computation logic, and the time windows used to compute it. As the governed source of truth for a feature, a single definition can be reused across training, materialization, and serving, with Unity Catalog tracking lineage to its source data and the models that use it.

Defining a feature is a metadata-only operation: no feature data is computed until the feature is materialized.

For more information about features, see [Feature Views](https://docs.databricks.com/aws/en/machine-learning/feature-store/feature-views).

The following table summarizes important details about features:

| Detail | Description |
| --- | --- |
| Usage privileges | To read a feature, a user must have `USE CATALOG` on the parent catalog and `USE SCHEMA` on the parent schema ([usage privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#usage-privileges)), in addition to `READ FEATURE` on the feature. |
| Create access | To create a feature in a schema, a user must have the `CREATE FEATURE` privilege on the schema, along with `USE CATALOG` on the parent catalog and `USE SCHEMA` on the schema. |
| Read access | `READ FEATURE` grants the ability to read a feature's metadata. It does not grant access to feature data in source or materialized output tables. To read that data for model inference or training, the user must also have `SELECT` on the applicable tables. |
| Inheritance | `READ FEATURE` granted at the schema or catalog level applies to all current and future features in that schema or catalog. See [Privilege inheritance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts#inheritance). |

## Storage credential   ^[dbxdoc-unity-catalog-securable-objects-reference#s16]

Within a [metastore](#metastore), a **storage credential** is a securable object that stores the authentication information required to access a specific path in cloud storage. The stored authentication method depends on the cloud provider: an IAM role on AWS, a service principal on Azure, or a service account on GCP.

Storage credentials are most commonly used as a building block for [external locations](#external-location), which pair a storage credential with a specific cloud storage path. A storage credential can also be used directly to create external tables.

To create a storage credential, a user needs the `CREATE STORAGE CREDENTIAL` privilege on the Unity Catalog metastore.

For more information about storage credentials, see [Overview of storage credentials](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/#storage-credentials).

## External location   ^[dbxdoc-unity-catalog-securable-objects-reference#s17]

Within a [metastore](#metastore), an **external location** is a securable object that pairs a [storage credential](#storage-credential) with a cloud storage path. It governs access to a specific path in cloud storage.

To create an external location, a user needs the `CREATE EXTERNAL LOCATION` privilege on the Unity Catalog metastore.

After creating an external location, users need the `READ FILES` privilege to read files directly from the storage path, and the `WRITE FILES` privilege to write files. However, Databricks recommends managing cloud storage access through [volumes](#volume) and the `READ VOLUME` and `WRITE VOLUME` privileges rather than granting `READ FILES` and `WRITE FILES` directly on external locations.

For more information about external locations, see [Overview of external locations](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/#external-locations).

## External metadata   ^[dbxdoc-unity-catalog-securable-objects-reference#s18]

Within a [metastore](#metastore), an **external metadata** object is a securable object used to define custom data lineage relationships for systems that operate outside of Unity Catalog's native lineage tracking.

To create an external metadata object, a user needs the `CREATE EXTERNAL METADATA` privilege on the Unity Catalog metastore. To add or modify lineage relationships on the object, the user needs `MODIFY` on the external metadata object, plus the appropriate privileges on any Unity Catalog objects referenced in the relationship.

For more information about external metadata, see [Lineage in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-lineage).

## Service credential   ^[dbxdoc-unity-catalog-securable-objects-reference#s19]

Within a [metastore](#metastore), a **service credential** is a securable object that stores authentication information for accessing external cloud services. This is unlike [storage credentials](#storage-credential), which govern access to cloud storage.

To create a service credential, a user needs the `CREATE SERVICE CREDENTIAL` privilege on the Unity Catalog metastore.

The `ACCESS` privilege allows a user to use the service credential to access an external service. `CREATE CONNECTION` on a service credential (combined with `CREATE CONNECTION` on the metastore) allows a user to create a connection to an external database using that credential.

For more information about service credentials, see [Create service credentials](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-services/service-credentials).

## Connection   ^[dbxdoc-unity-catalog-securable-objects-reference#s20]

Within a [metastore](#metastore), a **connection** is a securable object that stores the endpoint and credentials needed to access an external system. Connections support the following scenarios:

- [Query federation](https://docs.databricks.com/aws/en/query-federation/database-federation)
- [Catalog federation](https://docs.databricks.com/aws/en/query-federation/catalog-federation)
- [Managed ingestion](https://docs.databricks.com/aws/en/connect/managed-ingestion)
- [JDBC access](https://docs.databricks.com/aws/en/connect/jdbc-connection)
- [HTTP services](https://docs.databricks.com/aws/en/query-federation/http)

To create a connection, a user needs the `CREATE CONNECTION` privilege on the Unity Catalog metastore. If the connection uses a [service credential](#service-credential), the user also needs `CREATE CONNECTION` on that service credential.

The `USE CONNECTION` privilege allows a user to list and view connection details and use the connection for its supported scenario.

For more information, see [Unity Catalog connections](https://docs.databricks.com/aws/en/connect/uc-connections).

## Share   ^[dbxdoc-unity-catalog-securable-objects-reference#s21]

Within a [metastore](#metastore), a **share** is a securable object in OpenSharing that represents a logical grouping of data assets (tables, views, and volumes). A [provider](#provider) can then make the share available to external [recipients](#recipient).

The `SELECT` privilege on a share is granted to a recipient (not to individual users) to allow that recipient to read the assets in the share. To create a share, a user needs the `CREATE SHARE` privilege on the Unity Catalog metastore.

For more information about shares, see [Create shares for OpenSharing](https://docs.databricks.com/aws/en/opensharing/create-share).

## Provider   ^[dbxdoc-unity-catalog-securable-objects-reference#s22]

Within a [metastore](#metastore), a **provider** is a securable object in OpenSharing that represents an external organization that has shared data with your organization. Provider objects are created in the recipient's Unity Catalog metastore. The `USE PROVIDER` privilege allows a user to view all providers and their shares, and, combined with `CREATE CATALOG`, to mount a shared catalog without requiring the metastore admin role.

To create a provider, a user needs the `CREATE PROVIDER` privilege on the Unity Catalog metastore.

For more information about providers, see [What is OpenSharing?](https://docs.databricks.com/aws/en/opensharing/).

## Recipient   ^[dbxdoc-unity-catalog-securable-objects-reference#s23]

Within a [metastore](#metastore), a **recipient** is a securable object in OpenSharing that represents an external organization or group of users that a provider shares data with. Recipient objects are created in the provider's Unity Catalog metastore. No privileges can be granted on a recipient object itself. Access to shared data is controlled by granting `SELECT` on a [share](#share) to the recipient.

To create a recipient, a user needs the `CREATE RECIPIENT` privilege on the Unity Catalog metastore.

For more information about recipients, see [Create data recipients for OpenSharing (Databricks-to-Databricks sharing)](https://docs.databricks.com/aws/en/opensharing/create-recipient).

## Clean room   ^[dbxdoc-unity-catalog-securable-objects-reference#s24]

Within a [metastore](#metastore), a **clean room** is a securable object that provides a secure environment for collaborating with other organizations on shared data without either party exposing their underlying data to the other.

To create a clean room, a user needs the `CREATE CLEAN ROOM` privilege on the Unity Catalog metastore.

The `EXECUTE CLEAN ROOM TASK` privilege allows a user to run notebooks inside the clean room and view clean room details. The `MODIFY CLEAN ROOM` privilege allows a user to update the clean room, including adding or removing data assets, notebooks, and comments.

For more information about clean rooms, see [What is Databricks Clean Rooms?](https://docs.databricks.com/aws/en/clean-rooms/).

## Liên kết
- [[#View]] **DETAILS** → [[#Materialized view]] — mục con *Materialized view*
- [[#View]] **DETAILS** → [[#Metric view]] — mục con *Metric view*
- [[#Function]] **DETAILS** → [[#Model]] — mục con *Model*

## Liên quan
- [[dbx-unity-catalog-permissions-model-concepts]] — trang gốc có link tới trang *Unity Catalog permissions model concepts*
- [[dbx-unity-catalog-privileges-reference]] — trang gốc có link tới trang *Unity Catalog privileges reference*
- [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] — trang gốc có link tới trang *Unity Catalog managed tables for Delta Lake and Apache Iceberg*
- [[dbx-work-with-external-tables]] — trang gốc có link tới trang *Work with external tables*
- [[dbx-connect-to-external-databases-and-catalogs]] — trang gốc có link tới trang *Connect to external databases and catalogs*
- [[dbx-what-is-a-view]] — trang gốc có link tới trang *What is a view?*
- [[dbx-materialized-views]] — trang gốc có link tới trang *Materialized views*
- [[dbx-jdbc-connection]] — trang gốc có link tới trang *JDBC connection*
- [[dbx-unity-catalog-connections]] — trang gốc có link tới trang *Unity Catalog connections*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-unity-catalog-securable-objects-reference]] (silver) — https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects
