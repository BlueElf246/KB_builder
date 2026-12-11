---
topic: databricks-docs
sources: [dbxdoc-create-catalogs#s0-s3]
updated: 2026-12-03
---

# Create catalogs

Trang tài liệu chính thức Databricks (AWS): Learn how to create catalogs in Unity Catalog using Catalog Explorer or SQL statements. Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 4 khối code.

## Giới thiệu   ^[dbxdoc-create-catalogs#s0]

This article shows how to create catalogs in Unity Catalog. A catalog contains [schemas (databases)](https://docs.databricks.com/aws/en/schemas/), and a schema contains tables, views, volumes, models, and functions.

To learn more about catalogs, see [What are catalogs in Databricks?](https://docs.databricks.com/aws/en/catalogs/).

> [!note]
> To learn how to create a *foreign catalog*, a Unity Catalog object that mirrors a database in an external data system, see [Create a foreign catalog](https://docs.databricks.com/aws/en/query-federation/database-federation#foreign-catalog). See also [Manage and work with foreign catalogs](https://docs.databricks.com/aws/en/query-federation/foreign-catalogs).

## Requirements   ^[dbxdoc-create-catalogs#s1]

To create a catalog, regardless of catalog type:

- You must have the `CREATE CATALOG` privilege on the metastore.
- The compute resource that you use to run a notebook to create a catalog must be on Databricks Runtime 11.3 or above and must use a Unity Catalog-compliant access mode. See [Access modes](https://docs.databricks.com/aws/en/compute/configure#access-mode). SQL warehouses always support Unity Catalog.

To create a *shared catalog*:

- The OpenSharing share must already exist in your workspace. See [How do I make shared data available to my team?](https://docs.databricks.com/aws/en/opensharing/read-data-databricks#overview).
- You must have the `USE PROVIDER` privilege on the metastore or own the provider object that includes the share.

To create a *standard catalog*:

- If you specify a managed storage location for the catalog, you must have the `CREATE MANAGED STORAGE` privilege on the target external location.
- If no metastore-level managed storage exists, then you *must* specify a managed storage location for the catalog.

To create a *foreign catalog*:

- You must be either the owner of the connection that you use to create the foreign catalog or have the `CREATE FOREIGN CATALOG` privilege on the connection.
- You must use compute on Databricks Runtime 13.1 or above. SQL warehouses must be Pro or Serverless.

## Create a catalog   ^[dbxdoc-create-catalogs#s2]

To create a catalog, you can use Catalog Explorer, a SQL command, the REST API, the Databricks CLI, or Terraform. When you create a catalog, two schemas (databases) are automatically created: `default` and `information_schema`.

**Catalog Explorer**

1. Log in to a workspace that is linked to the metastore.
2. Click **Data icon.** **Catalog**.
3. Click **Catalogs** below **Quick access**.
4. Click **Create catalog**.
5. On the **Create a new catalog** dialog, enter a **Catalog name** and select the catalog **Type** that you want to create:
	- **Standard** catalog: a securable object that organizes data and AI assets that are managed by Unity Catalog. For all use cases except Lakehouse Federation and catalogs created from OpenSharing shares.
	- **Foreign** catalog: a securable object that mirrors a database in an external data system using Lakehouse Federation. See [Overview of query federation setup](https://docs.databricks.com/aws/en/query-federation/database-federation#setup-overview).
	- **Shared** catalog: a securable object that organizes data and other assets that are shared with you as an OpenSharing *share*. Creating a catalog from a share makes those assets available for users in your workspace to read. See [What is a share?](https://docs.databricks.com/aws/en/opensharing/#share).
6. Depending on the catalog type, specify the following options:
	- **For standard catalogs**: It is optional but strongly recommended that you specify a managed **Storage location**. You must have the `CREATE MANAGED STORAGE` privilege on the target external location that you use as a managed storage location. See [Specify a managed storage location in Unity Catalog](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/managed-storage).
		You can optionally specify a subpath of a defined external location. If you don't have an external location defined, you can create one by clicking **Create a new external location**.
		> [!important]
		> If your workspace does not have a metastore-level storage location, you *must* specify a managed storage location when you create a catalog.
	- **For foreign catalogs**: You must select a **Connection**, which is a securable object in Unity Catalog that specifies a path and credentials for accessing an external database system. See [Overview of query federation setup](https://docs.databricks.com/aws/en/query-federation/database-federation#setup-overview).
		When you've selected the connection, enter the name of the **Database** or other Databricks **Catalog** that you want to mirror.
		Requirements differ depending on the data source:
		- MySQL uses a two-layer namespace and therefore does not require a database name.
		- For connections to a catalog in another Databricks workspace, enter the Databricks **Catalog** name instead of a database name.
		If you don't have a connection defined, you can create one by clicking **Create a new connection**.
	- **For shared catalogs**: You must select a **Provider** and a **Share**. Once you have selected the provider, you can select one of the provider's shares.
		If you aren't sure which provider and share you want, you might find it easier to browse or search for providers and shares using the Catalog Explorer browser. See [View providers](https://docs.databricks.com/aws/en/opensharing/manage-provider#view-providers) and [View shares that a provider has shared with you](https://docs.databricks.com/aws/en/opensharing/manage-provider#view-shares).
7. Click **Create**.
8. On the **Catalog created!** dialog, click **View catalog** to accept the catalog as automatically configured, or click **Configure catalog** (recommended) to configure catalog permissions, workspace bindings, and metadata.
	If you click **View catalog**, the catalog will be accessible to all workspaces attached to the metastore, and the `BROWSE` privilege will be granted to all account users. You can skip the rest of the steps in this procedure and proceed to adding schemas to the catalog. See [Create schemas](https://docs.databricks.com/aws/en/schemas/create-schema).
	You can return to the catalog details page in Catalog Explorer at any time to update the owner, tags, comments, workspace bindings, permissions, and schemas.
9. On the **Configure catalog > Workspaces** page, specify the workspace that the catalog is bound to.
	By default, the catalog is shared with all workspaces attached to the current metastore. If the catalog will contain data that should be restricted to specific workspaces, clear the **All workspaces have access** option and use the **Assign to workspaces** button to add those workspaces. The current workspace must be included.
	After you assign a workspace, you can optionally change its default *Read & Write* access level to *Read Only*: select the workspace from the list and click the **Manage Access Level** button.
	For more information, see [Workspace-catalog binding](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/workspace-catalog-binding).
10. Click **Next** to assign **Permissions** for your catalog.
	All account users have the `BROWSE` privilege by default, giving them the ability to discover catalog metadata without having read access to the data.
	To grant a privilege to a user, group, or service principal, click **Grant** and follow the instructions in [Unity Catalog privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference).
11. Click **Next** to add optional tag and comment **Metadata**.
	**Tags** are key-value pairs that you can use to organize and categorize catalogs to simplify search and discovery of your data assets. Values are optional. See [Apply tags to Unity Catalog securable objects](https://docs.databricks.com/aws/en/database-objects/tags).
	A **Comment** is an open-ended field that is often used to provide a description to help users discover the data assets in the catalog. See [Add comments to data and AI assets](https://docs.databricks.com/aws/en/comments/).
12. Click **Save**.
13. Add schemas and data objects to the catalog.
	See [Create schemas](https://docs.databricks.com/aws/en/schemas/create-schema).

You can use Catalog Explorer to update the owner, tags, comments, workspace bindings, and permissions any time after you have created the catalog.

**SQL**

**To create a standard catalog**, run the following SQL command in a notebook or SQL query editor. Items in square brackets are optional. Replace the placeholder values:

- `<catalog-name>`: A name for the catalog.
- `<location-path>`: Optional but strongly recommended. Provide a storage location path if you want managed tables in this catalog to be stored in a location that is different than the default root storage configured for the metastore.
	> [!important]
	> If your workspace does not have a metastore-level storage location, you must specify a managed storage location when you create a catalog.
	This path must be defined in an external location configuration, and you must have the `CREATE MANAGED STORAGE` privilege on the external location configuration. You can use the path that is defined in the external location configuration or a subpath (in other words, `'s3://depts/finance'` or `'s3://depts/finance/product'`).
- `<comment>`: Optional description or other comment.
```sql
CREATE CATALOG [ IF NOT EXISTS ] <catalog-name>
   [ MANAGED LOCATION '<location-path>' ]
   [ COMMENT <comment> ];
```

For example, to create a catalog named `example`:

```sql
CREATE CATALOG IF NOT EXISTS example;
```

**To create a shared catalog**, run the following command in a notebook or SQL query editor. Items in square brackets are optional.

```sql
CREATE CATALOG [IF NOT EXISTS] <catalog-name>
USING SHARE <provider-name>.<share-name>;
[ COMMENT <comment> ];
```

**To create a foreign catalog**, run the following command in a notebook or SQL query editor. Items in square brackets are optional. Replace the placeholder values:

- `<catalog-name>`: Name for the catalog in Databricks.
- `<connection-name>`: The [connection object](https://docs.databricks.com/aws/en/query-federation/database-federation#connection) that specifies the data source, path, and access credentials.
- `<database-name>`: Name of the database you want to mirror as a catalog in Databricks. Not required for MySQL, which uses a two-layer namespace. For *Databricks-to-Databricks* Lakehouse Federation, use `catalog '<external-catalog-name>'` instead.
- `<external-catalog-name>`: *Databricks-to-Databricks* only: Name of the catalog in the external Databricks workspace that you are mirroring. See [Run federated queries on another Databricks workspace](https://docs.databricks.com/aws/en/query-federation/databricks).
```sql
CREATE FOREIGN CATALOG [IF NOT EXISTS] <catalog-name> USING CONNECTION <connection-name>
OPTIONS [(database '<database-name>') | (catalog '<external-catalog-name>')];
```

See also [Create a foreign catalog](https://docs.databricks.com/aws/en/query-federation/database-federation#foreign-catalog).

**To limit catalog access to specific workspaces in your account**, also known as workspace-catalog binding, see [Workspace-catalog binding](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/workspace-catalog-binding).

**For detailed parameter descriptions**, see [CREATE CATALOG](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-catalog).

After you've created the catalog, assign privileges to the catalog. See [Unity Catalog privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference).

**Other**

**Terraform**: You can create a catalog using the [Databricks Terraform provider](https://docs.databricks.com/aws/en/dev-tools/terraform/) and [databricks\_catalog](https://registry.terraform.io/providers/databricks/databricks/latest/docs/resources/catalog). You can retrieve information about catalogs using [databricks\_catalogs](https://registry.terraform.io/providers/databricks/databricks/latest/docs/data-sources/catalogs).

**REST API**: Use [POST /api/2.1/unity-catalog/catalogs](https://docs.databricks.com/api/workspace/catalogs/create).

**Databricks CLI**: `databricks catalogs create <catalog-name> [options]` For a list of options, run `databricks catalogs create -h`. Options are also described in the API reference. Follow the API link in the preceding paragraph.

After you've created the catalog, assign privileges to the catalog. See [Unity Catalog privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference).

## More information   ^[dbxdoc-create-catalogs#s3]

- [Manage catalogs](https://docs.databricks.com/aws/en/catalogs/manage-catalog)
- [Manage the default catalog](https://docs.databricks.com/aws/en/catalogs/default)
- [Workspace-catalog binding](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/workspace-catalog-binding)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-unity-catalog-privileges-reference]] — trang gốc có link tới trang *Unity Catalog privileges reference*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-create-catalogs]] (silver) — https://docs.databricks.com/aws/en/catalogs/create-catalog
