---
topic: databricks-docs
sources: [dbxdoc-create-materialized-view#s0-s10]
updated: 2026-11-30
---

# CREATE MATERIALIZED VIEW

Trang tài liệu chính thức Databricks (AWS): Create a materialized view with precomputed, refreshable query results with CREATE MATERIALIZED VIEW in Databricks SQL. Bài giữ nguyên nội dung gốc (tiếng Anh) của 11 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-create-materialized-view#s0]

**Applies to:** **check marked yes** Databricks SQL

A *[materialized view](https://docs.databricks.com/aws/en/sql/mv-st/materialized)* is a view where precomputed results are available for query and can be updated to reflect changes in the input. Each time a materialized view is refreshed, query results are recalculated to reflect changes in upstream datasets. All materialized views are backed by an ETL pipeline. You can refresh materialized views manually or on a schedule.

To learn more about how to perform a manual refresh, see [REFRESH (MATERIALIZED VIEW or STREAMING TABLE)](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-refresh-full).

To learn more about how to schedule a refresh, see [Examples](#examples) or [ALTER MATERIALIZED VIEW](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-materialized-view).

Materialized views can only be created using a Pro or Serverless SQL warehouse, or within a pipeline.

> [!note]
> Create and refresh operations on materialized views and streaming tables are powered by serverless Lakeflow pipelines. You can use Catalog Explorer to view details about the backing pipelines in the UI. See [What is Catalog Explorer?](https://docs.databricks.com/aws/en/catalog-explorer/).

## Syntax   ^[dbxdoc-create-materialized-view#s1]

```
{ CREATE OR REPLACE MATERIALIZED VIEW | CREATE MATERIALIZED VIEW [ IF NOT EXISTS ] }
  view_name
  [ column_list ]
  [ view_clauses ]
  AS query

column_list
   ( { column_name column_type column_properties } [, ...]
      [ CONSTRAINT expectation_name EXPECT (expectation_expr)
        [ ON VIOLATION { FAIL UPDATE | DROP ROW } ] ] [, ...]
      [ , table_constraint ] [...])

   column_properties
      { NOT NULL | COMMENT column_comment | column_constraint | MASK clause } [ ... ]

view_clauses
  { USING { DELTA | ICEBERG } |
    PARTITIONED BY (col [, ...]) |
    CLUSTER BY clause |
    COMMENT view_comment |
    DEFAULT COLLATION UTF8_BINARY |
    TBLPROPERTIES clause |
    REFRESH POLICY refresh_clause |
    SCHEDULE [ REFRESH ] schedule_clause |
    schedule |
    WITH { ROW FILTER clause } } [...]

schedule
  { SCHEDULE [ REFRESH ] schedule_clause |
    TRIGGER ON UPDATE [ AT MOST EVERY trigger_interval ] }

schedule_clause
  { EVERY number { HOUR | HOURS | DAY | DAYS | WEEK | WEEKS } |
    CRON cron_string [ AT TIME ZONE timezone_id ] }
```

## Parameters   ^[dbxdoc-create-materialized-view#s2]

- **REPLACE**
	If specified, replaces the view and its content if it already exists.
- **IF NOT EXISTS**
	Creates the view if it does not exist. If a view by this name already exists, the `CREATE MATERIALIZED VIEW` statement is ignored.
	You may specify at most one of `IF NOT EXISTS` or `OR REPLACE`.
- **[view\_name](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-names#view-name)**
	The name of the newly created view. The fully qualified view name must be unique.
- **column\_list**
	Optionally labels the columns in the query result of the view. If you provide a column list the number of column aliases must match the number of expressions in the query. If no column list is specified, aliases are derived from the body of the view.
	- **[column\_name](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-names#column-alias)**
		The column names must be unique and map to the output columns of the query.
	- **column\_type**
		Specifies the column's data type. Not all data types supported by Databricks are supported by materialized views.
	- **column\_comment**
		An optional `STRING` literal describing the column. This option must be specified along with `column_type`. If the column type is not specified, the column comment is skipped.
	- **column\_constraint**
		Adds an informational primary key or informational foreign key constraint to the column in a materialized view. If the column type is not specified, the column constraint is skipped.
	- **[MASK clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-column-mask)**
		Adds a column mask function to anonymize sensitive data. All subsequent queries from that column receive the result of evaluating that function over the column in place of the column's original value. This can be useful for fine-grained access control purposes where the function can inspect the identity or group memberships of the invoking user to determine whether to redact the value. If the column type is not specified, the column mask is skipped.
	- **CONSTRAINT expectation\_name EXPECT (expectation\_expr) \[ ON VIOLATION { FAIL UPDATE | DROP ROW } \]**
		Adds data quality expectations to the materialized view. These data quality expectations can be tracked over time and accessed through the materialized view's [event log](https://docs.databricks.com/aws/en/sql/language-manual/functions/event_log). A `FAIL UPDATE` expectation causes the processing to fail when both creating the materialized view and refreshing it. A `DROP ROW` expectation causes the entire row to be dropped if the expectation is not met.
		If you omit `ON VIOLATION`, the expectation uses the default `warn` action. Violating rows are retained and the number of violations is recorded in the event log's [`ExpectationMetrics` object](https://docs.databricks.com/aws/en/ldp/monitor-event-log-schema#expectationmetrics).
		`expectation_expr` may be composed of literals, column identifiers within the materialized view, and deterministic, built-in SQL functions or operators except:
		- [Aggregate functions](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-functions-builtin#aggregate-functions)
			- [Analytic window functions](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-functions-builtin#analytic-window-functions)
			- [Ranking window functions](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-functions-builtin#ranking-window-functions)
			- Table valued generator functions
		Also `expr` must not contain any [subquery](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-query).
		A materialized view whose definition includes expectations supports incremental refresh in most cases. For the specific cases that require a full refresh, see [Support for materialized view incremental refresh](https://docs.databricks.com/aws/en/ldp/incremental-refresh#enzyme-support).
- **table\_constraint**
	Adds an informational primary key or informational foreign key constraint to the table in a materialized view. If the column type is not specified, the table constraint is skipped.
- **view\_clauses**
	Optionally specify partitioning, comments, user defined properties, and a refresh schedule for the new materialized view. Each sub clause may only be specified once.
	- **USING DELTA**
		Specifies the data format. The default is DELTA.
		This clause is optional.
	- **USING ICEBERG**
		Creates a materialized view that is compatible with external Iceberg readers. After you create the materialized view, run `REPAIR TABLE <mv_name> SYNC METADATA`. The materialized view is read-only for external Iceberg readers. See [Create a materialized view compatible with external Iceberg readers](https://docs.databricks.com/aws/en/iceberg/#materialized-views).
		> [!preview]
		> Managed Iceberg materialized views are in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types). To enable this feature, reach out to your Databricks account team.
	- **[PARTITIONED BY](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-partition#partitioned-by)**
		An optional list of columns of the table to partition the table by.
		> [!note]
		> Liquid clustering provides a flexible, optimized solution for clustering. Consider using `CLUSTER BY` instead of `PARTITIONED BY` for materialized views.
	- **[CLUSTER BY](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-cluster-by)**
		An optional clause to cluster by a subset of columns. Use automatic liquid clustering with `CLUSTER BY AUTO`, and Databricks intelligently chooses clustering keys to optimize query performance. See [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering).
		Liquid clustering cannot be combined with `PARTITIONED BY`.
	- **COMMENT view\_comment**
		A `STRING` literal to describe the table.
	- **DEFAULT COLLATION UTF8\_BINARY**
		**Applies to:** **check marked yes** Databricks SQL **check marked yes** Databricks Runtime 17.1 and above
		Forces the default collation of the materialized view to `UTF8_BINARY`. This clause is mandatory if the schema in which the view is created has a default collation other than `UTF8_BINARY`. The default collation of the materialized view is used as the default collation within the view body.
	- **[TBLPROPERTIES](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-tblproperties#tblproperties)**
		Optionally sets one or more user defined properties.
		The `pipelines.channel` property, previously used to select a `PREVIEW` or `CURRENT` runtime channel, is no longer supported for standalone materialized views and has no effect. Standalone materialized views always run on the latest Databricks SQL runtime version. If an existing definition includes this property, it is safely ignored.
	- **[REFRESH POLICY](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-materialized-view-refresh-policy)**
		Optionally, sets a refresh policy for the materialized view.
	- **schedule**
		The schedule can either be a `SCHEDULE` statement or a `TRIGGER` statement.
		- **SCHEDULE \[ REFRESH \] schedule\_clause**
			- **`EVERY number { HOUR | HOURS | DAY | DAYS | WEEK | WEEKS }`**
				To schedule a refresh that occurs periodically, use `EVERY` syntax. If `EVERY` syntax is specified, the streaming table or materialized view is refreshed periodically at the specified interval based on the provided value, such as `HOUR`, `HOURS`, `DAY`, `DAYS`, `WEEK`, or `WEEKS`. The following table lists accepted integer values for `number`.
				| Time unit | Integer value |
				| --- | --- |
				| `HOUR or HOURS` | 1 <= H <= 72 |
				| `DAY or DAYS` | 1 <= D <= 31 |
				| `WEEK or WEEKS` | 1 <= W <= 8 |
				> [!note]
				> The singular and plural forms of the included time unit are semantically equivalent.
			- **`CRON cron_string [ AT TIME ZONE timezone_id ]`**
				To schedule a refresh using a [quartz cron](http://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/crontrigger.html) value. Valid [time\_zone\_values](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-conf-mgmt-set-timezone) are accepted. `AT TIME ZONE LOCAL` is not supported.
				The cron expression uses six space-separated fields in the order: `seconds minutes hours day-of-month month day-of-week`. Use `?` for either `day-of-month` or `day-of-week` to leave it unspecified.
				For example, `SCHEDULE CRON '0 0 0 * * ?' AT TIME ZONE 'UTC'` refreshes daily at midnight UTC.
				If `AT TIME ZONE` is absent, the session time zone is used. If `AT TIME ZONE` is absent and the session time zone is not set, an error is thrown. `SCHEDULE` is semantically equivalent to `SCHEDULE REFRESH`.
		- **TRIGGER ON UPDATE \[ AT MOST EVERY trigger\_interval \]**
			Optionally set the table to refresh when an upstream data source is updated, at most once every minute. Set a value for `AT MOST EVERY` to require at least a minimum time between refreshes.
			The upstream data sources must be either external or managed Delta tables (including materialized views or streaming tables), or managed views whose dependencies are limited to supported table types. OpenSharing shared tables are not supported as upstream sources.
			Enabling [file events](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/manage-external-locations#file-events) can make triggers more performant, and increases some of the limits on trigger updates.
			The `trigger_interval` is an [INTERVAL](https://docs.databricks.com/aws/en/sql/language-manual/data-types/interval-type) statement that is at least 1 minute.
			`TRIGGER ON UPDATE` has the following limitations
			- No more than 10 upstream data sources per materialized view when using TRIGGER ON UPDATE.
			- Maximum of 1000 streaming tables or materialized views can be specified with TRIGGER ON UPDATE.
			- The `AT MOST EVERY` clause defaults to 1 minute, and cannot be less than 1 minute.
	- **WITH [ROW FILTER clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-row-filter)**
		Adds a row filter function to the table. All subsequent queries from that table receive a subset of the rows for which the function evaluates to boolean TRUE. This can be useful for fine-grained access control purposes where the function can inspect the identity or group memberships of the invoking user to determine whether to filter certain rows.
- **AS [query](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-query)**
	A query that constructs the view from base tables or other views.

## Required permissions   ^[dbxdoc-create-materialized-view#s3]

The user who creates a materialized view (MV) is the MV owner and needs to have the following permissions:

- `SELECT` privilege over the base tables referenced by the MV.
- `USE CATALOG` privilege on the parent catalog and the `USE SCHEMA` privilege on the parent schema.
- `CREATE MATERIALIZED VIEW` privilege on the schema containing the materialized view.
- Pipelines using [legacy publishing mode](https://docs.databricks.com/aws/en/ldp/live-schema) also require the `CREATE TABLE` privilege.

For a user to be able to refresh the MV, they require:

- `USE CATALOG` privilege on the parent catalog and the `USE SCHEMA` privilege on the parent schema.
- Ownership of the MV, or both the `SELECT` and `REFRESH` privileges on the MV.
- The owner of the MV must have the `SELECT` privilege over the base tables referenced by the MV.

For a user to be able to query the MV, they require:

- `USE CATALOG` privilege on the parent catalog and the `USE SCHEMA` privilege on the parent schema.
- `SELECT` privilege over the materialized view.

## Row filters and column masks   ^[dbxdoc-create-materialized-view#s4]

Row filters let you specify a function that applies as a filter whenever a table scan fetches rows. These filters ensure that subsequent queries only return rows for which the filter predicate evaluates to true.

Column masks let you mask a column's values whenever a table scan fetches rows. All future queries involving that column will receive the result of evaluating the function over the column, replacing the column's original value.

For more information on how to use row filters and column masks, see [Row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/).

### Managing Row Filters and Column Masks   ^[dbxdoc-create-materialized-view#s5]

Row filters and column masks on materialized views should be added through the `CREATE` statement.

### Behavior   ^[dbxdoc-create-materialized-view#s6]

- **Refresh as Definer**: When the `REFRESH MATERIALIZED VIEW` statement refreshes a materialized view, row filter functions run with the definer's rights (as the table owner). This means the table refresh uses the security context of the user who created the materialized view.
- **Query**: While most filters run with the definer's rights, functions that check user context (such as `CURRENT_USER` and `IS_MEMBER`) are exceptions. These functions run as the invoker. This approach enforces user-specific data security and access controls based on the current user's context.

### Observability   ^[dbxdoc-create-materialized-view#s7]

Use `DESCRIBE EXTENDED`, `INFORMATION_SCHEMA`, or the Catalog Explorer to examine the existing row filters and column masks that apply to a given materialized view. This functionality allows users to audit and review data access and protection measures on materialized views.

## Limitations   ^[dbxdoc-create-materialized-view#s8]

- When a materialized view with a `sum` aggregate over a NULL-able column has the last non-NULL value removed from that column - and thus only `NULL` values remain in that column - the materialized view's resultant aggregate value returns zero instead of `NULL`.
- Column-reference does not require an alias. Non-column reference expressions require an alias, as in the following example:
	- Allowed: `SELECT col1, SUM(col2) AS sum_col2 FROM t GROUP BY col1`
	- Not Allowed: `SELECT col1, SUM(col2) FROM t GROUP BY col1`
- `NOT NULL` must be manually specified along with `PRIMARY KEY` in order to be a valid statement.
- Materialized views do not support identity columns or surrogate keys.
- Materialized views do not support `OPTIMIZE` and `VACUUM` commands. Maintenance happens automatically.
- Materialized views do not support `CLONE`. You cannot use a materialized view as the source or target of a deep or shallow clone. See [Clone a table on Databricks](https://docs.databricks.com/aws/en/tables/operations/clone).

## Examples   ^[dbxdoc-create-materialized-view#s9]

```sql
-- Create a materialized view if it doesn't exist
> CREATE MATERIALIZED VIEW IF NOT EXISTS subscribed_movies
  AS SELECT mo.member_id, mb.full_name, mo.movie_title
       FROM movies AS mo INNER JOIN members AS mb ON mo.member_id = mb.id;

-- Create and schedule a materialized view to be refreshed whenever the
-- upstream data is updated
> CREATE MATERIALIZED VIEW IF NOT EXISTS subscribed_movies
  TRIGGER ON UPDATE
  AS SELECT mo.member_id, mb.full_name, mo.movie_title
       FROM movies AS mo INNER JOIN members AS mb ON mo.member_id = mb.id;

-- Create and schedule a materialized view to be refreshed every day.
-- Note: All columns in a GROUP BY need to be explicitly aliased
> CREATE MATERIALIZED VIEW daily_sales
  COMMENT 'Daily sales numbers'
  SCHEDULE EVERY 1 DAY
  AS SELECT date AS date, sum(sales) AS sumOfSales
       FROM table1
       GROUP BY date;

-- Create and schedule a materialized view using a cron expression.
-- The cron expression uses six space-separated fields:
-- seconds minutes hours day-of-month month day-of-week
-- Use '?' for day-of-month or day-of-week to leave it unspecified.
-- This example refreshes daily at midnight UTC.
> CREATE MATERIALIZED VIEW daily_revenue
  SCHEDULE CRON '0 0 0 * * ?' AT TIME ZONE 'UTC'
  AS SELECT date AS date, sum(revenue) AS totalRevenue
       FROM orders
       GROUP BY date;

-- Create a materialized view with a table constraint
> CREATE MATERIALIZED VIEW IF NOT EXISTS subscribed_movies(
    member_id int NOT NULL,
    full_name string,
    movie_title string,
    CONSTRAINT movie_pk PRIMARY KEY(member_id)
  )
  AS SELECT mo.member_id, mb.full_name, mo.movie_title
       FROM movies AS mo INNER JOIN members AS mb ON mo.member_id = mb.id;

-- Create or replace the materialized view to remove the table constraint and add a partition
> CREATE OR REPLACE MATERIALIZED VIEW subscribed_movies
  PARTITIONED BY (member_id)
  AS SELECT mo.member_id, mb.full_name, mo.movie_title
       FROM movies AS mo INNER JOIN members AS mb ON mo.member_id = mb.id;

-- Create a materialized view with a row filter and a column mask
> CREATE MATERIALIZED VIEW masked_view (
    id int,
    name string,
    region string,
    ssn string MASK catalog.schema.ssn_mask_fn
  )
  WITH ROW FILTER catalog.schema.us_filter_fn ON (region)
  AS SELECT id, name, region, ssn
       FROM employees;
```

## Related articles   ^[dbxdoc-create-materialized-view#s10]

- [ALTER MATERIALIZED VIEW](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-materialized-view)
- [constraint clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-constraint)
- [DROP VIEW](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-drop-view)
- [SHOW CREATE TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-show-create-table)
- [Filtering sensitive table data with row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/)
- [DESCRIBE TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-describe-table)
- [REFRESH](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-refresh-full)

## Liên kết
- [[#Row filters and column masks]] **DETAILS** → [[#Managing Row Filters and Column Masks]] — mục con *Managing Row Filters and Column Masks*
- [[#Row filters and column masks]] **DETAILS** → [[#Behavior]] — mục con *Behavior*
- [[#Row filters and column masks]] **DETAILS** → [[#Observability]] — mục con *Observability*

## Liên quan
- [[dbx-use-liquid-clustering-for-tables]] — trang gốc có link tới trang *Use liquid clustering for tables*
- [[dbx-manage-external-locations]] — trang gốc có link tới trang *Manage external locations*
- [[dbx-row-filters-and-column-masks]] — trang gốc có link tới trang *Row filters and column masks*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-create-materialized-view]] (silver) — https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-materialized-view
