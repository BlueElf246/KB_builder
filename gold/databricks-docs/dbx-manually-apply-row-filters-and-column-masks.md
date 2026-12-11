---
topic: databricks-docs
sources: [dbxdoc-manually-apply-row-filters-and-column-masks#s0-s10]
updated: 2026-11-30
---

# Manually apply row filters and column masks

Trang tài liệu chính thức Databricks (AWS): Apply row filters and column masks using mapping tables. Bài giữ nguyên nội dung gốc (tiếng Anh) của 11 mục, gồm 41 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Column masking và row-level security" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s0]

This page provides guidance and examples for using row filters, column masks, and mapping tables to filter sensitive data in your tables. These features require Unity Catalog.

If you're looking for a centralized tag-based approach to filtering and masking, see [Attribute-based access control in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/). ABAC enables you to manage policies using governed tags and apply them consistently across many tables.

## Requirements   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s1]

To add row filters and column masks to tables, you must have:

- A workspace that is enabled for Unity Catalog.
- A SQL UDF that is registered in Unity Catalog. To use Python or Scala logic, first create a Python or Scala UDF, then create a SQL UDF that calls it. The SQL UDF is what you apply as the row filter or column mask. For an example, see [Column mask with Python UDF](#wrapper-example). For best practices and limitations of UDFs, see [Row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/).

You must also meet the following requirements:

- To assign a function that adds row filters or column masks to a table, you must have the `EXECUTE` privilege on the function, `USE SCHEMA` on the schema, and `USE CATALOG` on the parent catalog.
- If you are adding filters or masks when you create a *new* table, you must have the `CREATE TABLE` privilege on the schema.
- If you are adding or removing filters or masks on an *existing* table, you must be the table owner, or have both the `MANAGE` and `SELECT` privileges on the table.
- If the same statement also changes the table schema (for example, adding a new column with a mask), you additionally need the `MODIFY` privilege on the table.

To access a table that has row filters or column masks, your compute resource must meet one of these requirements:

- A SQL warehouse.
- Standard access mode (formerly shared access mode) on Databricks Runtime 12.2 LTS or above.
- Dedicated access mode (formerly single user access mode) on Databricks Runtime 15.4 LTS or above.

You cannot read row filters or column masks using dedicated compute on Databricks Runtime 15.3 or below.

To take advantage of the data filtering provided in Databricks Runtime 15.4 LTS and above, you must also verify that your workspace is enabled for serverless compute, because the data filtering functionality that supports row filters and column masks runs on serverless compute. You might be charged for serverless compute resources when you use compute configured as dedicated access mode to read tables that use row filters or column masks. Write operations to these tables are only supported on Databricks Runtime 16.3 and above, and must use supported patterns such as `MERGE INTO`. See [Fine-grained access control on dedicated compute](https://docs.databricks.com/aws/en/compute/single-user-fgac).

> [!note]
> **Row filters and column masks are retained when replacing a table.**
> 
> If you run `REPLACE TABLE`, any existing row filter is retained regardless of schema changes. Column masks are also retained if the new table includes columns with the same names as those that had masks in the original table. In both cases, the policies are preserved even if they are not explicitly redefined. This prevents accidental loss of data access policies.
> 
> However, if a retained policy references a column that was removed or changed, subsequent queries might fail. To resolve this, update or drop the policy using `ALTER TABLE`.

## Apply a row filter   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s2]

To create a row filter, you write a function (UDF) to define the filter policy and then apply it to a table. Each table can have only one row filter. A row filter accepts zero or more input parameters where each input parameter binds to one column of the corresponding table.

> [!important]
> UDF parameter types must match the data types of the table columns passed to them. If a column type differs from the UDF parameter type, such as a `STRING` column passed to an `INT` parameter, the column value is implicitly cast. With ANSI mode disabled, values that can't be cast are silently converted to `NULL`, which can cause the filter to produce incorrect results without raising an error. For details, see [Data type mismatch behavior](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/#type-mismatch).

You can apply a row filter using Catalog Explorer or SQL commands. The Catalog Explorer instructions assume that you have already created a function and registered it in Unity Catalog. The SQL instructions include examples of creating a row filter function and applying it to a table.

> [!note]
> If you're using Lakeflow pipelines, you can use the Lakeflow pipelines Python API to create streaming tables or materialized views that use row filters and column masks. See [Publish tables with row filters and column masks](https://docs.databricks.com/aws/en/ldp/unity-catalog#row-filters-and-column-masks).

**Catalog Explorer**

1. In your Databricks workspace, click **Data icon.** **Catalog**.
2. Browse or search for the table you want to filter.
3. On the **Overview** tab, under **Row filter**, click **Add filter**.
4. On the **Add row filter** dialog, select the catalog and schema that contain the filter function, then select the function.
5. On the expanded dialog, view the function definition and select the table columns that match the columns included in the function statement.
6. Click **Add**.

To remove the filter from the table, click **fx Row filter** and click **Remove**.

**SQL**

To create a row filter, and then add it to an existing table, use `CREATE FUNCTION` and apply the function using `ALTER TABLE`. You can also apply a function when you create a table using `CREATE TABLE`.

1. Create the row filter:
	```sql
	CREATE FUNCTION <function_name> (<parameter_name> <parameter_type>, ...)
	RETURN {filter clause whose output must be a boolean};
	```
2. Apply the row filter to a table using a column name:
	```sql
	ALTER TABLE <table_name> SET ROW FILTER <function_name> ON (<column_name>, ...);
	```

**Additional syntax examples**:

- Apply the row filter to a table using a constant literal that matches a function parameter:
	```sql
	ALTER TABLE <table_name> SET ROW FILTER <function_name> ON (<constant_literal>, ...);
	```
- Remove a row filter from a table:
	```sql
	ALTER TABLE <table_name> DROP ROW FILTER;
	```
- Modify a row filter:
	```sql
	CREATE OR REPLACE FUNCTION <function_name> (<parameter_name> <parameter_type>, ...)
	RETURN {filter clause whose output must be a boolean};
	```
- Delete a row filter:
	```sql
	ALTER TABLE <table_name> DROP ROW FILTER;
	DROP FUNCTION <function_name>;
	```
	> [!note]
	> You must perform the `ALTER TABLE ... DROP ROW FILTER` command before you drop the function. If you don't, the table will be in an inaccessible state.
	> 
	> If the table becomes inaccessible in this way, alter the table and drop the orphaned row filter reference using `ALTER TABLE <table_name> DROP ROW FILTER;`.

See also [`ROW FILTER` clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-row-filter).

## Row filter examples   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s3]

This example creates a SQL user-defined function that applies to members of the group `admin` in the region `US`.

When this sample function is applied to the `sales` table, members of the `admin` group can access all records in the table. If the function is called by a non-admin, the `RETURN_IF` condition fails and the `region='US'` expression is evaluated, filtering the table to only show records in the `US` region.

```sql
CREATE FUNCTION us_filter(region STRING)
RETURN IF(IS_ACCOUNT_GROUP_MEMBER('admin'), true, region='US');
```

Apply the function to a table as a row filter. Subsequent queries from the `sales` table then return a subset of rows.

```sql
CREATE TABLE sales (region STRING, id INT);
ALTER TABLE sales SET ROW FILTER us_filter ON (region);
```

Disable the row filter. Future user queries from the `sales` table then return all of the rows in the table.

```sql
ALTER TABLE sales DROP ROW FILTER;
```

Create a table with the function applied as a row filter as part of the `CREATE TABLE` statement. Future queries from the `sales` table then each return a subset of rows.

```sql
CREATE TABLE sales (region STRING, id INT)
WITH ROW FILTER us_filter ON (region);
```

## Apply a column mask   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s4]

To apply a column mask, create a function (UDF) and apply it to a table column.

> [!important]
> UDF parameter types must match the data types of the columns passed to them. If a column type differs from the UDF parameter type, the column value is implicitly cast. With ANSI mode disabled, values that can't be cast are silently converted to `NULL`, which can cause the mask to produce incorrect results without raising an error. For details, see [Data type mismatch behavior](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/#type-mismatch).

You can apply a column mask using Catalog Explorer or SQL commands. The Catalog Explorer instructions assume that you have already created a function and registered it in Unity Catalog. The SQL instructions include examples of creating a column mask function and applying it to a table column.

> [!note]
> If you're using Lakeflow pipelines, you can use the Lakeflow pipelines Python API to create streaming tables or materialized views that use row filters and column masks. See [Publish tables with row filters and column masks](https://docs.databricks.com/aws/en/ldp/unity-catalog#row-filters-and-column-masks).

**Catalog Explorer**

1. In your Databricks workspace, click **Data icon.** **Catalog**.
2. Browse or search for the table.
3. On the **Overview** tab, find the row you want to apply the column mask to and click the **Edit icon** **Mask** edit icon.
4. On the **Add column mask** dialog, select the catalog and schema that contain the filter function, then select the function.
5. On the expanded dialog, view the function definition. If the function includes any parameters in addition to the column being masked, select the table columns in which you want to cast those additional function parameters.
6. Click **Add**.

To remove the column mask from the table, click **fx Column mask** in the table row and click **Remove**.

**SQL**

To create a column mask and add it to an existing table column, use `CREATE FUNCTION` and apply the masking function using `ALTER TABLE`. You can also apply a function when you create a table using `CREATE TABLE`.

You use `SET MASK` to apply the masking function. Within the `MASK` clause, you can use any of the Databricks built-in runtime functions or call other user-defined functions. Common use cases include inspecting the identity of the invoking user running the function by using `session_user()` or getting the groups they are a member of using `is_account_group_member()`. For details, see [Column `mask` clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-column-mask) and [Built-in functions](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-functions-builtin).

1. Create a column mask:
	```sql
	CREATE FUNCTION <function_name> (<parameter_name> <parameter_type>, ...)
	RETURN {expression with the same type as the first parameter};
	```
2. Apply the column mask to a column in an existing table:
	```sql
	ALTER TABLE <table_name> ALTER COLUMN <col_name> SET MASK <mask_func_name> USING COLUMNS <additional_columns>;
	```

**Additional syntax examples**:

- Apply the column mask to a column in an existing table using a constant literal that matches a function parameter:
	```sql
	ALTER TABLE <table_name> ALTER COLUMN <col_name> SET MASK <mask_func_name> USING COLUMNS (<constant_name>, ...);
	```
- Remove a column mask from a column in a table:
	```sql
	ALTER TABLE <table_name> ALTER COLUMN <column where mask is applied> DROP MASK;
	```
- Modify a column mask:
	```sql
	CREATE OR REPLACE FUNCTION <function_name> (<parameter_name> <parameter_type>, ...)
	RETURN {expression with the same type as the first parameter};
	```
- Delete a column mask:
	```sql
	ALTER TABLE <table_name> ALTER COLUMN <column where mask is applied> DROP MASK;
	DROP FUNCTION <function_name>;
	```
	> [!note]
	> You must perform the `ALTER TABLE` command before dropping the function or the table will be in an inaccessible state.
	> 
	> If the table becomes inaccessible in this way, alter the table and drop the orphaned mask reference using `ALTER TABLE <table_name> ALTER COLUMN <column where mask is applied> DROP MASK;`.

## Column mask examples   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s5]

In this example, you create a user-defined function that masks the `ssn` column so that only users who are members of the `HumanResourceDept` group can view values in that column.

```sql
CREATE FUNCTION ssn_mask(ssn STRING)
  RETURN CASE WHEN is_account_group_member('HumanResourceDept') THEN ssn ELSE '***-**-****' END;
```

Apply the new function to a table as a column mask. You can add the column mask when you create the table or later.

```sql
--Create the `users` table and apply the column mask in a single step:

CREATE TABLE users (
  name STRING,
  ssn STRING MASK ssn_mask);
```
```sql
--Create the `users` table and apply the column mask after:

CREATE TABLE users
  (name STRING, ssn STRING);

ALTER TABLE users ALTER COLUMN ssn SET MASK ssn_mask;
```

Queries on that table now return masked `ssn` column values when the querying user is not a member of the `HumanResourceDept` group:

```sql
SELECT * FROM users;
```

The query returns the masked `ssn` value:

```output
James  ***-**-****
```

To disable the column mask so that queries return the original values in the `ssn` column:

```sql
ALTER TABLE users ALTER COLUMN ssn DROP MASK;
```

### Column mask with Python UDF   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s6]

To use Python or Scala logic in a column mask, you must create a Python or Scala UDF, and then wrap it in a SQL UDF. The SQL wrapper function is what you apply as the column mask.

This example creates a Python UDF to mask email addresses, then wraps it in a SQL UDF:

```sql
-- Step 1: Create the Python UDF with masking logic
CREATE OR REPLACE FUNCTION email_mask_python(email STRING)
RETURNS STRING
LANGUAGE PYTHON
DETERMINISTIC
AS $$
import re
return re.sub(r'^[^@]+', lambda m: '*' * len(m.group()), email)
$$;

-- Step 2: Create a SQL wrapper function that calls the Python UDF
CREATE OR REPLACE FUNCTION email_mask_sql(email STRING)
RETURN email_mask_python(email);
```

Mark the Python UDF `DETERMINISTIC` where possible, as in this example. It improves performance and lets query filters run before the mask. See [Use deterministic, error-safe expressions](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/performance#deterministic-expressions).

Then, apply the SQL wrapper as the column mask to your table:

```sql
-- Create the `contacts` table and apply the SQL wrapper as the column mask
CREATE TABLE contacts (
  name STRING,
  email STRING MASK email_mask_sql);
```

> [!important]
> You must apply the SQL wrapper function (`email_mask_sql`) as the column mask, not the Python UDF directly. If you try to use the Python UDF (`email_mask_python`) directly as a column mask, you will receive a `[ROUTINE_NOT_FOUND]` error.

### Column mask with additional columns (USING COLUMNS)   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s7]

Use the `USING COLUMNS` clause when a masking function must reference static parameters or other columns in the table. `USING COLUMNS` enables conditional masking based on values beyond the column being masked.

The `USING COLUMNS` clause provides additional arguments to the masking function:

- The first parameter of the masking function always maps to the masked column itself.
- Supply additional parameters using `USING COLUMNS` with static values or column names from the same table.

The following example creates a column mask that redacts addresses differently based on the value in another column (`country`). The function takes an additional parameter that specifies the group. Only members of the resulting country-group pair can view addresses for that country.

```sql
-- Create a masking function that accepts two parameters:
-- 1. address (the masked column)
-- 2. country (an additional column used for conditional logic)
-- 3. group_suffix (group the user belongs to)
CREATE FUNCTION mask_address_by_country(address STRING, country STRING, group_suffix STRING DEFAULT '_address_viewers')
RETURN IF(
  is_account_group_member(country || group_suffix),
  address,
  'REDACTED'
);

-- Create a table and apply the mask using USING COLUMNS to pass the country column
CREATE TABLE customers (
  name STRING,
  address STRING MASK mask_address_by_country USING COLUMNS (country, '_address_viewers'),
  country STRING
);

-- Insert sample data
INSERT INTO customers VALUES
  ('Alice', '123 Main St, New York', 'US'),
  ('Bob', '456 High St, London', 'UK'),
  ('Charlie', '789 Rue de Rivoli, Paris', 'FR');
```

Query results depend on group membership. If the user is a member of `US_address_viewers`, they can see US addresses but not others:

```sql
-- As a member of 'US_address_viewers' group
SELECT * FROM customers;
```

The query returns US addresses in full and masks the rest:

```output
Alice    | 123 Main St, New York | US
Bob      | REDACTED              | UK
Charlie  | REDACTED              | FR
```

You can also apply the mask to an existing table:

```sql
-- Apply mask to existing column
ALTER TABLE customers
  ALTER COLUMN address
  SET MASK mask_address_by_country USING COLUMNS (country, '_address_viewers');
```

### Column mask for nested STRUCT fields   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s8]

You can apply column masks to nested `STRUCT` columns to selectively mask specific fields within the structure while preserving other fields. This is useful when a `STRUCT` contains both public and sensitive data, and you want to apply different access controls to individual fields based on user attributes.

To mask nested fields, create a masking function that reconstructs the STRUCT using `named_struct()`, replacing sensitive field values conditionally while keeping other fields intact.

This example creates a masking function for a STRUCT column that contains both a public `value` field and a sensitive `secret` field. The masking function uses `is_account_group_member()` to determine whether to show the full data or mask the sensitive field.

```sql
-- Create a masking function for nested STRUCT fields
CREATE FUNCTION mask_nested_field(data STRUCT<value: STRING, secret: STRING>)
RETURN IF(
  is_account_group_member('privileged_users'),
  data,
  named_struct('value', data.value, 'secret', 'REDACTED')
);
```

Apply the masking function when creating a table with a STRUCT column:

```sql
-- Create a table with a masked STRUCT column
CREATE TABLE sensitive_data (
  id INT,
  nested_column STRUCT<value: STRING, secret: STRING>
    MASK mask_nested_field
);

-- Insert sample data
INSERT INTO sensitive_data VALUES
  (1, named_struct('value', 'public_info', 'secret', 'private_info')),
  (2, named_struct('value', 'general_data', 'secret', 'confidential_data'));
```

Query the table to test the masking. Results vary based on group membership. If the user isn't a member of `privileged_users`, the secret is redacted:

```sql
-- As a non-member of 'privileged_users'
SELECT * FROM sensitive_data;
```

The query returns the `secret` field redacted:

```output
1  {"value":"public_info","secret":"REDACTED"}
2  {"value":"general_data","secret":"REDACTED"}
```

You can also apply the mask to an existing table:

```sql
-- Apply mask to existing STRUCT column
ALTER TABLE sensitive_data
  ALTER COLUMN nested_column
  SET MASK mask_nested_field;
```

> [!important]
> The masking function should return a value with the same STRUCT type as the masked column. This helps avoid confusing schema mismatches that can occur during `INSERT`, `MERGE`, and `UPDATE` operations. In this example, the function returns `STRUCT<value: STRING, secret: STRING>` to match the column type.

## Use mapping tables to create an access-control list   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s9]

To achieve row-level security, consider defining a mapping table (or access-control list). A comprehensive mapping table encodes which data rows in the original table are accessible to certain users or groups. Mapping tables are useful because they offer simple integration with your fact tables through direct joins.

This methodology addresses many use cases that include custom requirements. Examples include:

- Imposing restrictions based on the logged-in user while accommodating different rules for specific user groups.
- Creating intricate hierarchies, such as organizational structures, that require diverse sets of rules.
- Replicating complex security models from external source systems.

By adopting mapping tables, you can accomplish these challenging scenarios and ensure robust row-level and column-level security implementations.

## Mapping table examples   ^[dbxdoc-manually-apply-row-filters-and-column-masks#s10]

Use a mapping table to check if the current user is in a list:

```sql
USE CATALOG main;
```

Create a new mapping table:

```sql
DROP TABLE IF EXISTS valid_users;

CREATE TABLE valid_users(username string);
INSERT INTO valid_users
VALUES
  ('fred@databricks.com'),
  ('barney@databricks.com');
```

Create a new filter:

> [!note]
> All filters run with definer's rights except for functions that check user context (for example, the `SESSION_USER` and `IS_ACCOUNT_GROUP_MEMBER` functions) which run as the invoker.

In this example, the function checks whether the current user is in the `valid_users` table. If the user is found, the function returns true.

```sql
DROP FUNCTION IF EXISTS row_filter;

CREATE FUNCTION row_filter()
  RETURN EXISTS(
    SELECT 1 FROM valid_users v
    WHERE v.username = SESSION_USER()
);
```

The example below applies the row filter during table creation. You can also add the filter later using an `ALTER TABLE` statement. When applying the filter to unspecified columns, use the `ON ()` syntax. For a specific column, use `ON (column);`. For more details, see [Parameters](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-row-filter#parameters).

```sql
DROP TABLE IF EXISTS data_table;

CREATE TABLE data_table
  (x INT, y INT, z INT)
  WITH ROW FILTER row_filter ON ();

INSERT INTO data_table VALUES
  (1, 2, 3),
  (4, 5, 6),
  (7, 8, 9);
```

Select data from the table. This should only return data if the user is in the `valid_users` table.

```sql
SELECT * FROM data_table;
```

Create a mapping table comprising accounts that should always have access to view all the rows in the table, regardless of the column values:

```sql
CREATE TABLE valid_accounts(account string);
INSERT INTO valid_accounts
VALUES
  ('admin'),
  ('cstaff');
```

Now, create a SQL UDF that returns `true` if the values of all columns in the row are less than five or if the invoking user is a member of the above mapping table.

```sql
CREATE FUNCTION row_filter_small_values (x INT, y INT, z INT)
  RETURN (x < 5 AND y < 5 AND z < 5)
  OR EXISTS(
    SELECT 1 FROM valid_accounts v
    WHERE IS_ACCOUNT_GROUP_MEMBER(v.account));
```

Finally, apply the SQL UDF to the table as a row filter:

```sql
ALTER TABLE data_table SET ROW FILTER row_filter_small_values ON (x, y, z);
```

## Liên kết
- [[#Column mask examples]] **DETAILS** → [[#Column mask with Python UDF]] — mục con *Column mask with Python UDF*
- [[#Column mask examples]] **DETAILS** → [[#Column mask with additional columns (USING COLUMNS)]] — mục con *Column mask with additional columns (USING COLUMNS)*
- [[#Column mask examples]] **DETAILS** → [[#Column mask for nested STRUCT fields]] — mục con *Column mask for nested STRUCT fields*

## Liên quan
- [[dbx-attribute-based-access-control-in-unity-catalog]] — trang gốc có link tới trang *Attribute-based access control in Unity Catalog*
- [[dbx-row-filters-and-column-masks]] — trang gốc có link tới trang *Row filters and column masks*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-manually-apply-row-filters-and-column-masks]] (silver) — https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/manually-apply
