---
topic: databricks-docs
sources: [dbxdoc-select-rows-to-ingest#s0-s8]
updated: 2026-12-03
---

# Select rows to ingest

Trang tài liệu chính thức Databricks (AWS): Learn how to filter rows during ingestion with Lakeflow Connect to improve performance and minimize data duplication. Bài giữ nguyên nội dung gốc (tiếng Anh) của 9 mục, gồm 13 khối code.

## Giới thiệu   ^[dbxdoc-select-rows-to-ingest#s0]

**Applies to**: **Green check icon** SaaS connectors **Red X icon** Database connectors **Green check icon** Query-based connectors

Row filtering allows you to ingest only the data you need by applying conditions similar to a SQL `WHERE` clause. This improves performance (especially for initial loads with historical data) and minimizes data duplication (especially in development environments).

## Supported connectors   ^[dbxdoc-select-rows-to-ingest#s1]

- Google Analytics
- Google Drive
- Salesforce
- ServiceNow
- SharePoint
- All [query-based connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-overview), including Oracle, Teradata, SQL Server, MySQL, MariaDB, and PostgreSQL

## How row filtering works   ^[dbxdoc-select-rows-to-ingest#s2]

Row filtering acts like a `WHERE` filter in SQL. You can compare values in the source against integers, booleans, strings, and other data types. You can also use complex combinations of clauses to pull only the data you need.

Row filtering applies during both the initial load and subsequent incremental updates.

## Limitations   ^[dbxdoc-select-rows-to-ingest#s3]

Row filtering has the following limitations:

- **Salesforce**: Row filtering is only supported on two columns: the primary key (ID, if available) and the cursor column. The connector selects the cursor column from the following list, in order of preference: `SystemModstamp`, `LastModifiedDate`, `CreatedDate`, and `LoginTime`.
- **ServiceNow**:
	- Only the `AND` operator is supported. The `OR` operator is not currently available. For example, `u_age = 40 AND u_active = TRUE` works, but `u_age = 40 OR u_active = TRUE` does not.
	- Timestamps in the filters must be in the following format: `YYYY-MM-DD HH: mm:SS` (for example, `2004-03-02 17:14:59`).
	- To filter on a [reference field](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/servicenow-reference#general-connector-behavior), compare its `value` subfield to the `sys_id` of the referenced record (for example, `assigned_to.value = '5137153cc611227c000bbd1bd8cd2005'`). The connector applies reference field filters after it fetches the rows from ServiceNow so the amount of data the connector reads from the source isn't limited.
- **Row or query updates**: The connector does not delete a row when it matches the filter on the initial load but either the row or the query is updated such that it no longer matches on a subsequent load. The connector also does not ingest a row that did not match the query in a previous pipeline update but now matches in a subsequent update.

## Configure row filtering   ^[dbxdoc-select-rows-to-ingest#s4]

To configure a pipeline with row filtering, add the `row_filter` config to your pipeline specification. For example:

```python
pipeline_spec = """
{
 "name": "...",
 "ingestion_definition": {
     "connection_name": "...",
     "objects": [
        {
          "table": {
            "source_schema": "...",
            "source_table": "...",
            "destination_catalog": "...",
            "destination_schema": "...",
            "destination_table": "...",
            "table_configuration": {
              "row_filter": "..."
            }
          }
        }
      ]
 },
 "channel": "PREVIEW"
}
"""
create_pipeline(pipeline_spec)
```

## Examples   ^[dbxdoc-select-rows-to-ingest#s5]

**Salesforce**

**Ingest data after a certain system timestamp**:

```json
"row_filter": "SystemModstamp > '2025-06-10T23:40:11.000-07:00'"
```

**Ingest a specific row**:

```json
"row_filter": "Id = 'a00Qy00000vps2NIAQ'"
```

**Google Analytics**

> [!note]
> Numeric columns such as `event_timestamp` (a `long`) must use unquoted numeric literals in the filter value (for example, `event_timestamp >= 1712224270703246`). Quoted numeric values prevent server-side filtering, resulting in slow initial loads. String columns such as `event_date` must be quoted (for example, `event_date >= '20240101'`).

**Ingest data after a certain event timestamp**:

```json
"row_filter": "event_timestamp >= 1712224270703246"
```

**Ingest data for a particular event date**:

```json
"row_filter": "event_date = '2025-01-01'"
```

**Ingest data for active users**:

```json
"row_filter": "is_active_user = TRUE"
```

**Ingest data for non-web platforms**:

```json
"row_filter": "platform != 'WEB'"
```

**Ingest data with multiple conditions**:

```json
"row_filter": "event_timestamp >= 1712224270703246 AND (platform != 'WEB' OR is_active_user = FALSE)"
```

**ServiceNow**

**Ingest data after a certain event timestamp**:

```json
"row_filter": "sys_updated_on > '2004-03-02 17:14:59'"
```

**Ingest data for active users**:

```json
"row_filter": "u_active = TRUE"
```

**Ingest data for specific users**:

```json
"row_filter": "u_name = 'johnsmith'"
```

**Ingest data with multiple conditions**:

```json
"row_filter": "u_active = TRUE AND u_name = 'johnsmith'"
```

**Ingest rows that reference a specific record**:

```json
"row_filter": "assigned_to.value = '5137153cc611227c000bbd1bd8cd2005'"
```

## Supported operators   ^[dbxdoc-select-rows-to-ingest#s6]

The following table shows which operators are supported for row filtering:

| Operator | Supported |
| --- | --- |
| `AND` | Yes |
| `OR` | Salesforce and Google Analytics only |
| `=` | Yes |
| `!=` | Yes |
| `LIKE` | No |
| `IN` | No |
| `<` `<=` | Yes |
| `>` `>=` | Yes |

## Row filtering behavior in edge cases   ^[dbxdoc-select-rows-to-ingest#s7]

The following table describes row filtering behavior in edge case scenarios.

| Scenario | Behavior | Refresh required |
| --- | --- | --- |
| A row fails to match the filter on the initial load, then is updated to match it on a subsequent load. | The row is ingested during the next pipeline update. | No |
| A row matches the filter on the initial load, then is updated to no longer match it. | The row is not deleted during the next pipeline update. | No |
| The query is updated, and a previously uningested row now matches. | The row is not ingested during the next pipeline update. | Yes (full refresh required) |
| The query is updated, and a previously ingested row no longer matches. | The row is not deleted during the next pipeline update. | No |

## Additional resources   ^[dbxdoc-select-rows-to-ingest#s8]

- [Ingest data from Salesforce](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/salesforce-pipeline)
- [Ingest data from ServiceNow](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/servicenow-pipeline)
- [Ingest data from Google Analytics 4](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/google-analytics-pipeline)
- [Select columns to ingest](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/column-selection)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-query-based-connectors]] — trang gốc có link tới trang *Query-based connectors*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-select-rows-to-ingest]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/row-filtering
