---
topic: databricks-docs
sources: [dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s0-s9]
updated: 2026-11-30
---

# Create and manage row filter and column mask policies

Trang tài liệu chính thức Databricks (AWS): Create, edit, view, and delete ABAC row filter and column mask policies in Unity Catalog using Catalog Explorer, SQL, and REST APIs. Bài giữ nguyên nội dung gốc (tiếng Anh) của 10 mục, gồm 19 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "ABAC policy của Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s0]

This page describes how to create, edit, view, and delete ABAC row filter and column mask policies in Unity Catalog. To create and manage GRANT policies, see [ABAC GRANT policies](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/grant-policies). To create and manage DENY policies (Beta), see [ABAC DENY policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/deny-policies). To attach policies at the metastore level so they apply across every catalog, see [Metastore-level ABAC policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/metastore-policies). For an overview of policy concepts, see [Core concepts for ABAC](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/core-concepts).

## Requirements   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s1]

Modifying policies (create, edit, delete) requires `MANAGE` on the securable object or object ownership. Viewing policies (show, describe) requires `READ METADATA` or `MANAGE` on the securable object, or object ownership. Creating a policy also requires the following:

- Databricks Runtime 16.4 or above, or serverless compute. See [Compute requirements](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/requirements#compute-requirements).
- For the filtering or masking logic, a user-defined function (UDF) in Unity Catalog that you have `EXECUTE` on, or a SQL function that you define inline when creating the policy.
- Governed tags applied to target objects. See [Governed tags](https://docs.databricks.com/aws/en/admin/governed-tags/).

## Create a policy   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s2]

You can create a policy using the Catalog Explorer UI, the [`CREATE POLICY`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-policy) SQL statement, or the Databricks REST APIs, SDKs, and Terraform.

To create a policy, you must have `MANAGE` on the securable object where the policy is attached (catalog, schema, or table) or own the securable object, and `EXECUTE` on the UDF that implements the filtering or masking logic. To attach a policy at the metastore level, you must be a metastore admin. See [Metastore-level ABAC policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/metastore-policies).

**Catalog Explorer**

1. In your Databricks workspace, click **Data icon.** **Catalog**.
2. Select the object that determines the policy scope, such as a catalog, schema, or table.
3. Click the **Policies** tab.
4. Click **New policy**.
5. Complete the **Policy identification** section. The following table summarizes each field:
	| Field | Description | Example |
	| --- | --- | --- |
	| **Name** | A name for the policy. Must be unique among all policies defined on the same securable object. | `hide_eu_customers`, `mask_ssn` |
	| **Description** | Optional. A description for the policy. Appears in audit logs and helps administrators understand policy intent. | `Restrict EU customer rows from US analysts`, `Mask SSN for all account users` |
6. Complete the **Principals and scope** section. The following table summarizes each field:
	| Field | Description | Example |
	| --- | --- | --- |
	| **Applied to...** | The users, groups, or service principals subject to the policy. When these principals query tables in scope, the row filter or column mask is applied. To apply the policy to all principals in the account, select `All account users`. | `us_analysts`, `All account users` |
	| **Except for** | Principals exempt from the policy. Exempt principals are not subject to filtering or masking and see the full, unmodified data. | `admins`, `compliance_team` |
	| **Scope** | The securable object where the policy is attached. The policy evaluates against all tables within the selected scope. Select a catalog, schema, or table. To attach a policy across every catalog in the metastore, create it from the metastore view. See [Metastore-level ABAC policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/metastore-policies). Databricks recommends attaching policies at the highest applicable level. | Select catalog `prod`, then select schema `customers`. |
	| **Table condition** | Determines which tables within the scope the policy applies to. **No condition**: Applies the policy to all tables in scope. **Tables matching any of these tags**: Applies the policy to the specified list of tag keys or tag key-value pairs. Tables that have any of these match the policy. **Tables matching a custom expression**: You can build a boolean expression using `has_tag` and `has_tag_value`, combined with `AND`, `OR`, and `NOT` for more complex matching logic. Applies the policy to tables where the expression evaluates to `TRUE` and matches the policy. If a table in scope does not match the condition, the policy does not apply to that table. | Select **Tables matching any of these tags**, then choose tag key `sensitivity` with value `high` to restrict the policy to sensitive tables only. |
	![[bronze/attachments/b21c733ed4d6a3ba3f996803b4d8f61b_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/abac-ui-principals-and-scope-a4af88618e1306ded74701ebec04d6a3.png)
7. For **Policy type**, choose the type of access control to enforce:
	| Option | Description | Use when |
	| --- | --- | --- |
	| **Row filter** | Creates a row filter policy. The UDF evaluates each row and returns a boolean. Rows where the UDF returns `FALSE` are excluded from query results. | Access depends on the values in each row, such as filtering by the values in a column that contains geographic regions. |
	| **Column mask** | Creates a column mask policy. The UDF takes the column value as input and returns the original or a masked version. The return type must be castable to the target column's data type. | You need to redact sensitive fields, such as SSNs, phone numbers, or email addresses, while still allowing the principal to query the table. |
8. The next few sections depend on your **Policy type** selection. Expand the section that matches your selection:
	Row filter
	In the **Row filter function** section, choose how to specify the row filter function:
	- **Select existing**: Select a UDF already defined in Unity Catalog. The UDF evaluates each row and returns a boolean. Rows where the function returns `FALSE` are excluded from query results. You must have `EXECUTE` on the UDF.
	- **Create**: Define a SQL function to use as the row filter logic.
	![[bronze/attachments/99fe956fc44bd7c43cedaf8bed738182_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/abac-ui-row-filter-function-eu-c412f639a89b9a07c167475013b29606.png)
	In the **Function inputs** section, provide a value for each function parameter. Each input can be a column matched by tags, a column matched by a custom expression, or a constant value.
	![[bronze/attachments/3f398e55b5e284cec00bbd2965a02ed6_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/abac-ui-function-inputs-eu-21362a99c4bcbdaf8a063f8f147c08ab.png)
	Column mask
	In the **Column conditions** section, choose how to identify the columns to mask:
	- **Columns matching any of these tags**: Specify a list of tag keys or tag key-value pairs. Columns that have any of these are masked by the policy.
	- **Columns matching a custom expression**: Build a boolean expression using `has_tag` and `has_tag_value`, combined with `AND`, `OR`, and `NOT` for more complex matching logic. Columns where the expression evaluates to `TRUE` are masked.
	![[bronze/attachments/ea29b594b52857edc2b55c3e3dd8abd0_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/abac-ui-column-conditions-ssn-9fb549989ac6c78c37fa002c551fddd2.png)
	Then, choose the **Masking function** to apply to the matched columns:
	- **Select existing**: Select a UDF already defined in Unity Catalog. The UDF returns the original or masked value. The return type must be castable to the target column's data type. You must have `EXECUTE` on the UDF.
	- **Create**: Define a SQL function to use as the column masking logic.
	![[bronze/attachments/6cf7e0074c49eac977eb0d915a18badb_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/abac-ui-masking-function-ssn-d923f031cca590b358bffb6b335a768a.png)
	In the **Function inputs** section, provide a value for each additional function parameter. Each input can be a column matched by tags, a column matched by a custom expression, or a constant value.
	This example uses a constant value of `4` to show the last 4 characters of the SSN.
	![[bronze/attachments/94302b7739dc484d50c5267812f31522_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/abac-ui-function-inputs-ssn-e9aa9c4f645d1e9b905c60854f68f50e.png)
9. Click **Create policy**.

**SQL**

For complete documentation, see [CREATE POLICY](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-policy).

```sql
CREATE [OR REPLACE] POLICY policy_name
ON { METASTORE | CATALOG catalog_name | SCHEMA schema_name | TABLE table_name }
[COMMENT description]
{ row_filter_body | column_mask_body }
```

Row filter body:

```sql
ROW FILTER function_name
TO principal [, ...]
[EXCEPT principal [, ...]]
FOR TABLES
[WHEN condition]
[MATCH COLUMNS condition [[AS] alias] [, ...]]
[USING COLUMNS (function_arg [, ...])]
```

Column mask body:

```sql
COLUMN MASK function_name
TO principal [, ...]
[EXCEPT principal [, ...]]
FOR TABLES
[WHEN condition]
[MATCH COLUMNS condition [[AS] alias] [, ...]]
ON COLUMN alias
[USING COLUMNS (function_arg [, ...])]
```

Parameters:

- `policy_name`: A name for the policy. Must be unique among all policies defined on the same securable object.
- `ON { METASTORE | CATALOG | SCHEMA | TABLE }`: The scope where the policy is attached. The policy evaluates against all tables, including views, that are descendants of this securable object. Use `ON METASTORE` to apply the policy across every catalog in the metastore. `ON METASTORE` takes no name and targets the metastore you are currently operating in. See [Metastore-level ABAC policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/metastore-policies).
- `function_name`: The fully qualified name of the UDF that implements the filtering or masking logic.
- `TO principal [, ...]`: The users, groups, or service principals the policy applies to.
- `EXCEPT principal [, ...]`: Principals exempt from the policy. Exempt principals are not subject to filtering or masking.
- `FOR TABLES`: Specifies that the policy targets tables, including views. Because Unity Catalog considers views as tables, use `ON TABLE view_name` to target a specific view. There is no separate `FOR VIEWS` or `ON VIEW` syntax. Applying policies to views is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).
- `WHEN condition`: A boolean expression that determines which tables the policy applies to, based on their tags. Uses built-in functions `has_tag('tag_name')` and `has_tag_value('tag_name', 'tag_value')`. If omitted, defaults to `TRUE` (applies to all tables in scope).
- `MATCH COLUMNS condition [[AS] alias] [, ...]`: Column conditions that identify which columns the policy targets. Each condition is a boolean expression built from `has_tag('tag_name')` and `has_tag_value('tag_name', 'tag_value')`, optionally combined with `AND`, `OR`, and `NOT`. Each condition can be assigned an alias for use in `ON COLUMN` and `USING COLUMNS`. A row filter policy can include up to six `MATCH COLUMNS` expressions, and a column mask policy can include up to three. All expressions must match for the policy to apply.
- `ON COLUMN alias`: For column mask policies, specifies the matched column to mask, referenced by its alias from `MATCH COLUMNS`.
- `USING COLUMNS (function_arg [, ...])`: Arguments passed to the UDF. Each argument can be an alias from `MATCH COLUMNS` or a constant literal.

Example: column mask policy. Mask all columns tagged with `pii:ssn` in the `prod.customers` schema, showing only the last 4 characters. The policy applies to `us_analysts` except `admins`.

```sql
CREATE FUNCTION ssn_to_last_nr (ssn STRING, nr INT) RETURNS STRING
  RETURN right(ssn, nr);

CREATE POLICY mask_ssn
ON SCHEMA prod.customers
COLUMN MASK ssn_to_last_nr
TO us_analysts EXCEPT admins
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'ssn') AS ssn
ON COLUMN ssn
USING COLUMNS (4);
```

Example: row filter policy. Exclude rows with European customers from tables tagged with `sensitivity:high` in the `prod.customers` schema. The policy applies to `us_analysts` and filters rows based on a `geo_region` column.

```sql
CREATE FUNCTION non_eu_region (geo_region STRING) RETURNS BOOLEAN
  RETURN geo_region <> 'eu';

CREATE POLICY hide_eu_customers
ON SCHEMA prod.customers
COMMENT 'Exclude rows with European customers from sensitive tables'
ROW FILTER non_eu_region
TO us_analysts
FOR TABLES
WHEN has_tag_value('sensitivity', 'high')
MATCH COLUMNS has_tag('geo_region') AS region
USING COLUMNS (region);
```

**Python SDK**

For complete documentation, see the [Databricks SDK for Python documentation](https://databricks-sdk-py.readthedocs.io/en/stable/workspace/catalog/policies.html).

This example creates a row filter policy that excludes rows with European customers for US-based analysts:

```python
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.catalog import (
    FunctionArgument,
    MatchColumn,
    PolicyInfo,
    PolicyType,
    RowFilterOptions,
    SecurableType,
)

w = WorkspaceClient()

w.policies.create_policy(PolicyInfo(
    name="hide_eu_customers",
    comment="Exclude rows with European customers from sensitive tables",
    on_securable_type=SecurableType.SCHEMA,
    on_securable_fullname="prod.customers",
    for_securable_type=SecurableType.TABLE,
    policy_type=PolicyType.POLICY_TYPE_ROW_FILTER,
    to_principals=["us_analysts"],
    match_columns=[
        MatchColumn(condition="has_tag('geo_region')", alias="region"),
    ],
    row_filter=RowFilterOptions(
        function_name="prod.customers.non_eu_region",
        using=[FunctionArgument(alias="region")],
    ),
))
```

This example creates a column mask policy that masks social security numbers for US analysts, except those in the `admins` group:

```python
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.catalog import (
    ColumnMaskOptions,
    FunctionArgument,
    MatchColumn,
    PolicyInfo,
    PolicyType,
    SecurableType,
)

w = WorkspaceClient()

w.policies.create_policy(PolicyInfo(
    name="mask_ssn",
    comment="Mask social security numbers",
    on_securable_type=SecurableType.SCHEMA,
    on_securable_fullname="prod.customers",
    for_securable_type=SecurableType.TABLE,
    policy_type=PolicyType.POLICY_TYPE_COLUMN_MASK,
    to_principals=["us_analysts"],
    except_principals=["admins"],
    match_columns=[
        MatchColumn(condition="has_tag_value('pii', 'ssn')", alias="ssn"),
    ],
    column_mask=ColumnMaskOptions(
        function_name="prod.customers.ssn_to_last_nr",
        on_column="ssn",
        using=[FunctionArgument(constant="4")],
    ),
))
```

## Edit a policy   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s3]

**Catalog Explorer**

1. In your Databricks workspace, click **Data icon.** **Catalog**.
2. Select the object the policy is attached to.
3. Click the **Policies** tab.
4. Select the policy you want to edit.
5. Update any fields you want to change. You can modify the description, principals, policy type, conditions, and function input mappings. The policy name and the securable object where the policy is applied cannot be edited. For field descriptions, see [Create a policy](#create-policy).
6. Click **Update policy**.

**SQL**

[`CREATE OR REPLACE POLICY`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-policy) replaces the entire policy definition. Specify all clauses, not just the fields you want to change. The replacement policy must have the same name and be on the same securable object.

```sql
CREATE OR REPLACE POLICY mask_ssn
ON SCHEMA prod.customers
COLUMN MASK ssn_to_last_nr
TO us_analysts EXCEPT admins, compliance_team
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'ssn') AS ssn
ON COLUMN ssn
USING COLUMNS (4);
```

**Python SDK**

Unlike `CREATE OR REPLACE POLICY` in SQL, `update_policy` supports partial updates. Use the `update_mask` parameter to specify which fields to change. Only those fields are updated. If `update_mask` is `"*"` or empty, all fields in `policy_info` are applied.

```python
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.catalog import PolicyInfo

w = WorkspaceClient()

w.policies.update_policy(
    on_securable_type="SCHEMA",
    on_securable_fullname="prod.customers",
    name="mask_ssn",
    policy_info=PolicyInfo(
        except_principals=["admins", "compliance_team"],
    ),
    update_mask="except_principals",
)
```

## Delete a policy   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s4]

**Catalog Explorer**

1. In your Databricks workspace, click **Data icon.** **Catalog**.
2. Select the object the policy is attached to.
3. Click the **Policies** tab.
4. Select the policy.
5. Click **Delete policy**.

**SQL**

Use [`DROP POLICY`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-drop-policy) to delete a policy.

```sql
DROP POLICY policy_name ON { METASTORE | CATALOG | SCHEMA | TABLE } securable_name
```

Examples:

```sql
DROP POLICY mask_ssn ON SCHEMA prod.customers;
DROP POLICY hide_eu_customers ON SCHEMA prod.customers;
```

**Python SDK**

```python
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()

w.policies.delete_policy(
    on_securable_type="SCHEMA",
    on_securable_fullname="prod.customers",
    name="mask_ssn",
)
```

## Show policies   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s5]

Use [`SHOW POLICIES`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-show-policies) to list the policies defined on a securable object. Use `SHOW EFFECTIVE POLICIES` to also include policies from parent scopes, such as catalog-level policies that affect a table.

```sql
SHOW [EFFECTIVE] POLICIES ON { METASTORE | CATALOG | SCHEMA | TABLE } securable_name
```

The result includes policy name, policy type, and the catalog, schema, or table where each policy is defined.

Viewing effective policies for a table does not require permissions on the parent catalog or schema. This allows a table admin to see the rules that apply without having read access to sibling tables' policies.

Example:

```sql
SHOW EFFECTIVE POLICIES ON SCHEMA prod.customers;
```

| policy\_name | policy\_type | catalog | schema | comment |
| --- | --- | --- | --- | --- |
| hide\_eu\_customers | ROW FILTER | prod | customers |  |
| mask\_ssn | COLUMN MASK | prod | customers |  |

## Describe a policy   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s6]

Use [`DESCRIBE POLICY`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-describe-policy) to view the details of a specific policy. Requires `READ METADATA` or `MANAGE` on the target securable object, or object ownership.

```sql
{ DESC | DESCRIBE } POLICY policy_name ON { METASTORE | CATALOG | SCHEMA | TABLE } securable_name
```

The result shows the policy's properties as key-value pairs, including name, securable object type, securable object name, principals, conditions, function name, and timestamps.

Example:

```sql
DESCRIBE POLICY hide_eu_customers ON SCHEMA prod.customers;
```

| info\_name | info\_value |
| --- | --- |
| Name | hide\_eu\_customers |
| On Securable Type | SCHEMA |
| On Securable | prod.customers |
| To Principals | us\_analysts |
| For Securable Type | TABLE |
| Match Columns | has\_tag('geo\_region') AS region |
| Policy Type | ROW\_FILTER |
| Function Name | prod.customers.non\_eu\_region |
| Using Columns | region |

## Query ABAC policy definitions   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s7]

[`INFORMATION_SCHEMA.ABAC_POLICY_DEFINITIONS`](https://docs.databricks.com/aws/en/sql/language-manual/information-schema/abac_policy_definitions) returns ABAC policy definitions in the current catalog. To query policies across catalogs, use `SYSTEM.INFORMATION_SCHEMA.ABAC_POLICY_DEFINITIONS`.

You can use these views to audit your policy inventory at scale, including where policies are attached, which principals they apply to, and what actions each policy takes.

> [!note]
> You only see policies when you have `MANAGE` on the securable where the policy is attached.

```sql
-- View all grant policies in a metastore.
SELECT *
FROM system.information_schema.abac_policy_definitions
WHERE policy_type = 'GRANT'
ORDER BY policy_name;
```
```sql
-- List all row filter and column mask policies in a catalog.
SELECT *
FROM <catalog-name>.information_schema.abac_policy_definitions
WHERE policy_type IN ('ROW_FILTER', 'COLUMN_MASK')
ORDER BY policy_type, policy_name;
```

## Audit logging   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s8]

Databricks logs governed tag and ABAC policy operations in the audit log system table. Below are example queries. For more information, see [Audit logs](https://docs.databricks.com/aws/en/admin/system-tables/audit-logs).

```sql
-- All tag assignment and deletion events from the audit log
SELECT
  event_time,
  action_name,
  user_identity.email AS actor,
  request_params.workspace_id,
  request_params.metastore_id,
  request_params.tag_assignment,
  response.status_code,
  source_ip_address
FROM system.access.audit
WHERE service_name = 'unityCatalog'
  AND action_name IN (
    'createEntityTagAssignment',
    'deleteEntityTagAssignment'
  )
ORDER BY event_time DESC;

-- All ABAC policy CRUD operations
SELECT
  event_time,
  action_name,
  user_identity.email AS actor,
  request_params.name AS policy_name,
  request_params.on_securable_type,
  request_params.on_securable_fullname,
  request_params.policy_info,
  response.status_code
FROM system.access.audit
WHERE service_name = 'unityCatalog'
  AND action_name IN ('createPolicy', 'deletePolicy', 'getPolicy', 'listPolicies')
ORDER BY event_time DESC;
```

## Additional resources   ^[dbxdoc-create-and-manage-row-filter-and-column-mask-policies#s9]

- [Core concepts for ABAC](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/core-concepts)
- [Row filter and column mask policy evaluation and runtime behavior](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/policy-evaluation)
- [Performance considerations for row filter and column mask policies](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/performance)
- [ABAC tutorials](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/tutorial)
- [Governed tags](https://docs.databricks.com/aws/en/admin/governed-tags/)
- [Unity Catalog user-defined functions](https://docs.databricks.com/aws/en/udf/unity-catalog)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-core-concepts-for-attribute-based-access-control-abac]] — trang gốc có link tới trang *Core concepts for attribute-based access control (ABAC)*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-create-and-manage-row-filter-and-column-mask-policies]] (silver) — https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/policies
