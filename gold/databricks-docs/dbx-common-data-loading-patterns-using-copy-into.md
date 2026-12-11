---
topic: databricks-docs
sources: [dbxdoc-common-data-loading-patterns-using-copy-into#s0-s8]
updated: 2026-11-30
---

# Common data loading patterns using COPY INTO

Trang tài liệu chính thức Databricks (AWS): Learn common patterns for using COPY INTO to load data to Delta Lake. Bài giữ nguyên nội dung gốc (tiếng Anh) của 9 mục, gồm 7 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s0]

Learn common patterns for using `COPY INTO` to load data from file sources into Delta Lake.

There are many options for using `COPY INTO`. You can also [use temporary credentials with COPY INTO](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/temporary-credentials) in combination with these patterns.

See [`COPY INTO`](https://docs.databricks.com/aws/en/sql/language-manual/delta-copy-into) for a full reference of all options.

## Create target tables for COPY INTO   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s1]

`COPY INTO` must target an existing Delta table.

```sql
CREATE TABLE IF NOT EXISTS my_table
[(col_1 col_1_type, col_2 col_2_type, ...)]
[COMMENT <table-description>]
[TBLPROPERTIES (<table-properties>)];
```

In Databricks Runtime 11.3 LTS and above, setting the schema for these tables is optional for formats that support [schema evolution](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema). See [Schema inference and evolution using `COPY INTO`](#schema-inference-and-evolution-using-copy-into) for details.

## Load JSON data using COPY INTO   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s2]

The following example loads JSON data from five files in Amazon S3 (S3) into the Delta table called `my_json_data`. This table must be created before `COPY INTO` can be executed. If any data was already loaded from one of the files, the data isn't reloaded for that file.

```sql
COPY INTO my_json_data
  FROM 's3://my-bucket/jsonData'
  FILEFORMAT = JSON
  FILES = ('f1.json', 'f2.json', 'f3.json', 'f4.json', 'f5.json')

-- The second execution will not copy any data since the first command already loaded the data
COPY INTO my_json_data
  FROM 's3://my-bucket/jsonData'
  FILEFORMAT = JSON
  FILES = ('f1.json', 'f2.json', 'f3.json', 'f4.json', 'f5.json')
```

## Load Avro data using COPY INTO   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s3]

The following example loads Avro data in S3 using additional SQL expressions as part of the `SELECT` statement.

```sql
COPY INTO my_delta_table
  FROM (SELECT to_date(dt) dt, event as measurement, quantity::double
          FROM 's3://my-bucket/avroData')
  FILEFORMAT = AVRO
```

## Load CSV files using COPY INTO   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s4]

The following example loads CSV files from S3 under `s3://bucket/base/path/folder1` into a Delta table.

```sql
COPY INTO target_table
  FROM (SELECT key, index, textData, 'constant_value'
          FROM 's3://bucket/base/path')
  FILEFORMAT = CSV
  PATTERN = 'folder1/file_[a-g].csv'
  FORMAT_OPTIONS('header' = 'true')

-- The example below loads CSV files without headers in S3 using COPY INTO.
-- By casting the data and renaming the columns, you can put the data in the schema you want
COPY INTO target_table
  FROM (SELECT _c0::bigint key, _c1::int index, _c2 textData
        FROM 's3://bucket/base/path')
  FILEFORMAT = CSV
  PATTERN = 'folder1/file_[a-g].csv'
```

## Schema inference and evolution using COPY INTO   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s5]

This section provides examples for common schema inference and evolution configurations using `COPY INTO`.

### Syntax   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s6]

```sql
COPY INTO my_table
FROM '/path/to/files'
FILEFORMAT = <format>
FORMAT_OPTIONS ('inferSchema' = 'true', `mergeSchema` = `true`)
COPY_OPTIONS ('mergeSchema' = 'true');
```

The following `FORMAT_OPTIONS` are available to infer the input schema automatically with `COPY INTO`:

- `inferSchema`: Whether to infer the data types of the parsed records or to assume all columns are of `StringType`.
- `mergeSchema`: Whether to infer the schema across multiple source files and to merge the schema of each source file.
	If the source files have the same schema, Databricks recommends using the default setting for `mergeSchema` in `FORMAT_OPTIONS` (`false`).

The following `COPY_OPTIONS` are available to evolve the target schema with `COPY INTO`:

- `mergeSchema`: Whether to evolve the schema of the target Delta table based on the input schema.
	If the input schema and the target schema are the same, `mergeSchema` can be `false` in `COPY_OPTIONS`.

### Infer and evolve CSV schema   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s7]

The following example creates a schemaless Delta table called `my_pipe_data` and loads pipe-delimited CSV with a header.

`mergeSchema` is `true` in `FORMAT_OPTIONS` because the input files might have header or delimiter differences.

```sql
CREATE TABLE IF NOT EXISTS my_pipe_data;

COPY INTO my_pipe_data
  FROM 's3://my-bucket/pipeData'
  FILEFORMAT = CSV
  FORMAT_OPTIONS ('mergeSchema' = 'true',
                  'delimiter' = '|',
                  'header' = 'true')
  COPY_OPTIONS ('mergeSchema' = 'true');
```

## Ignore corrupt files while loading data   ^[dbxdoc-common-data-loading-patterns-using-copy-into#s8]

If the data you're loading can't be read due to some corruption issue, those files can be skipped by setting `ignoreCorruptFiles` to `true` in the `FORMAT_OPTIONS`.

The result of the `COPY INTO` command returns how many files were skipped due to corruption in the `num_skipped_corrupt_files` column. This metric also shows up in the `operationMetrics` column under `numSkippedCorruptFiles` after running `DESCRIBE HISTORY` on the Delta table.

Corrupt files aren't tracked by `COPY INTO`, so they can be reloaded in a subsequent run if the corruption is fixed. You can see which files are corrupt by running `COPY INTO` in `VALIDATE` mode.

```sql
COPY INTO my_table
FROM '/path/to/files'
FILEFORMAT = <format>
[VALIDATE ALL]
FORMAT_OPTIONS ('ignoreCorruptFiles' = 'true')
```

> [!note]
> `ignoreCorruptFiles` is available in Databricks Runtime 11.3 LTS and above.

## Liên kết
- [[#Schema inference and evolution using COPY INTO]] **DETAILS** → [[#Syntax]] — mục con *Syntax*
- [[#Schema inference and evolution using COPY INTO]] **DETAILS** → [[#Infer and evolve CSV schema]] — mục con *Infer and evolve CSV schema*

## Liên quan
- [[dbx-copy-into]] — trang gốc có link tới trang *COPY INTO*
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader]] — trang gốc có link tới trang *Configure schema inference and evolution in Auto Loader*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-common-data-loading-patterns-using-copy-into]] (silver) — https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/examples
