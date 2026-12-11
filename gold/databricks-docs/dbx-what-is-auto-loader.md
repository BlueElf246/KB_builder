---
topic: databricks-docs
sources: [dbxdoc-what-is-auto-loader#s0-s13]
updated: 2026-11-30
---

# What is Auto Loader?

Trang tài liệu chính thức Databricks (AWS): Learn how to ingest data to the lakehouse with Auto Loader. Bài giữ nguyên nội dung gốc (tiếng Anh) của 14 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-what-is-auto-loader#s0]

Auto Loader incrementally and efficiently processes new data files as they arrive in cloud storage without any additional setup.

## How does Auto Loader work?   ^[dbxdoc-what-is-auto-loader#s1]

Auto Loader incrementally and efficiently processes new data files as they arrive in cloud storage. It provides a Structured Streaming source called `cloudFiles`. Given an input directory path on the cloud file storage, the `cloudFiles` source automatically processes new files as they arrive, with the option of also processing existing files in that directory. Auto Loader has support for both Python and SQL in Lakeflow pipelines.

You can use Auto Loader to process billions of files to migrate or backfill a table. Auto Loader scales to support near real-time ingestion of millions of files per hour.

## Supported Auto Loader sources   ^[dbxdoc-what-is-auto-loader#s2]

Auto Loader can load data files from the following sources:

- Amazon S3 (`s3://`)
- Azure Data Lake Storage (ADLS, `abfss://`)
- Google Cloud Storage (GCS, `gs://`)
- Unity Catalog volumes (`/Volumes/`)
- Azure Blob Storage (`wasbs://`)
	> [!note]
	> The legacy Windows Azure Storage Blob driver (WASB) has been deprecated. ABFS has numerous benefits over WASB. See [Azure documentation on ABFS](https://learn.microsoft.com/azure/storage/blobs/data-lake-storage-abfs-driver). For documentation for working with the legacy WASB driver, see [Connect to Azure Blob Storage with WASB (legacy)](https://docs.databricks.com/aws/en/archive/storage/wasb-blob).

Auto Loader can ingest `JSON`, `CSV`, `XML`, `PARQUET`, `AVRO`, `ORC`, `TEXT`, and `BINARYFILE` file formats. Auto Loader also supports reading pre-compressed files in these formats. For supported compression types by format, see [Data format options](https://docs.databricks.com/aws/en/query/formats/).

Available in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types), you can ingest files as `FILE` references. For example, you can continuously ingest documents or images from a directory into a table as new files arrive. See [Ingest files as the FILE type](https://docs.databricks.com/aws/en/ingestion/file).

## How does Auto Loader track ingestion progress?   ^[dbxdoc-what-is-auto-loader#s3]

As files are discovered, their metadata is persisted in a scalable key-value store (RocksDB) in the *checkpoint location* of your Auto Loader pipeline. This key-value store ensures that data is processed exactly once.

In case of failures, Auto Loader can resume from where it left off by information stored in the checkpoint location and continue to provide exactly-once guarantees when writing data into Delta Lake. You don't need to maintain or manage any state yourself to achieve fault tolerance or exactly-once semantics.

## Incremental ingestion using Auto Loader with Lakeflow pipelines   ^[dbxdoc-what-is-auto-loader#s4]

Databricks recommends Auto Loader in Lakeflow pipelines for incremental data ingestion. You do not need to provide a schema or checkpoint location because Lakeflow pipelines automatically manage these settings for your pipelines. See [Configure Auto Loader for production workloads](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/production) for recommended configuration.

Databricks also recommends Auto Loader whenever you use Apache Spark Structured Streaming to ingest data from cloud object storage. APIs are available in Python and Scala.

## Get started with Databricks Auto Loader   ^[dbxdoc-what-is-auto-loader#s5]

See the following articles to get started configuring incremental data ingestion using Auto Loader with Lakeflow pipelines:

- [Tutorial: Build an ETL pipeline with Lakeflow pipelines](https://docs.databricks.com/aws/en/getting-started/data-pipeline-get-started)
- [Set up incremental ingestion from Amazon S3](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/onboard-data)
- [Load data from cloud object storage into streaming tables using Auto Loader (Databricks SQL Editor)](https://docs.databricks.com/aws/en/sql/mv-st/streaming)

## Examples: Common Auto Loader patterns   ^[dbxdoc-what-is-auto-loader#s6]

For examples of common Auto Loader patterns, see [Common data loading patterns](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/patterns).

## Configure Auto Loader options   ^[dbxdoc-what-is-auto-loader#s7]

For a complete reference of the configuration options that control how Auto Loader reads and processes files, see [Auto Loader](https://docs.databricks.com/aws/en/spark/api-options#stream-reader-al).

## Customize Auto Loader   ^[dbxdoc-what-is-auto-loader#s8]

You can tune Auto Loader based on data volume, variety, and velocity.

- [Configure schema inference and evolution in Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema): Configure how Auto Loader infers and evolves the schema of your data over time, including handling new columns and type changes.
- [Automatic type widening with Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/type-widening)
- [Configure Auto Loader for production workloads](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/production): Optimize Auto Loader for reliability and performance in production, including checkpointing, error handling, and file retention management.
- [Source data retention](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/production#retention-management): Automatically archive or delete files after ingestion to reduce storage costs and speed up file discovery.
- [Monitor and observe Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/observability): Monitor key metrics, query file-level ingestion state, build observability dashboards, and troubleshoot common issues.

If you encounter unexpected performance, see [Auto Loader FAQ](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/faq).

## Configure Auto Loader file detection modes   ^[dbxdoc-what-is-auto-loader#s9]

Auto Loader supports two [file detection modes](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-detection-modes). By default, Auto Loader uses directory listing mode. However, Databricks recommends file notification mode using file events for most workloads. See:

- [Configure Auto Loader streams in directory listing mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/directory-listing-mode)
- [Configure Auto Loader streams in file notification mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-notification-mode)

## Handle out-of-order data   ^[dbxdoc-what-is-auto-loader#s10]

Auto Loader does not guarantee the order in which files are discovered or processed, regardless of whether you use directory listing or file notification mode. Use the following strategies to design your pipelines to handle out-of-order file arrivals.

### Lakeflow pipelines with AUTO CDC   ^[dbxdoc-what-is-auto-loader#s11]

If you use Lakeflow pipelines with Auto Loader and [`AUTO CDC`](https://docs.databricks.com/aws/en/ldp/cdc), configure tombstone retention so that deleted records are retained long enough to handle out-of-order file arrivals. Set the `pipelines.cdc.tombstoneGCThresholdInSeconds` table property on the target streaming table to a value that exceeds the maximum expected delay between event arrival and pipeline execution. The default retention is two days. For details, see [create\_auto\_cdc\_flow](https://docs.databricks.com/aws/en/ldp/developer/ldp-python-ref-apply-changes).

### Structured Streaming without Lakeflow pipelines   ^[dbxdoc-what-is-auto-loader#s12]

If you use Apache Spark Structured Streaming directly with Auto Loader (without Lakeflow pipelines), consider the following patterns to handle out-of-order data:

- Prefer soft deletes over hard deletes: Track a `deleted` flag and timestamp instead of removing rows, so that a late-arriving delete does not conflict with earlier records.
- Compare timestamps before applying updates: When upserting, compare the incoming record's update timestamp against the target row's current timestamp to avoid overwriting with stale data.

## Benefits of Auto Loader over using Structured Streaming directly on files   ^[dbxdoc-what-is-auto-loader#s13]

In Apache Spark, you can read files incrementally using `spark.readStream.format(fileFormat).load(directory)`. Auto Loader provides the following benefits over the file source:

- Scalability: Auto Loader can discover billions of files efficiently. Backfills can be performed asynchronously to avoid wasting any compute resources.
- Performance: The cost of discovering files with Auto Loader scales with the number of files that are being ingested instead of the number of directories that the files may land in. See [Configure Auto Loader streams in directory listing mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/directory-listing-mode).
- Schema inference and evolution support: Auto Loader can detect schema drifts, notify you when schema changes happen, and rescue data that would have been otherwise ignored or lost. See [How does Auto Loader schema inference work?](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema#schema-inference).
- Cost: Auto Loader uses native cloud APIs to get lists of files that exist in storage. In addition, Auto Loader's file notification mode can help reduce your cloud costs further by avoiding directory listing altogether. Auto Loader can automatically set up file notification services on storage to make file discovery much cheaper.

## Liên kết
- [[#Handle out-of-order data]] **DETAILS** → [[#Lakeflow pipelines with AUTO CDC]] — mục con *Lakeflow pipelines with AUTO CDC*
- [[#Handle out-of-order data]] **DETAILS** → [[#Structured Streaming without Lakeflow pipelines]] — mục con *Structured Streaming without Lakeflow pipelines*

## Liên quan
- [[dbx-common-data-loading-patterns]] — trang gốc có link tới trang *Common data loading patterns*
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader]] — trang gốc có link tới trang *Configure schema inference and evolution in Auto Loader*
- [[dbx-compare-auto-loader-file-detection-modes]] — trang gốc có link tới trang *Compare Auto Loader file detection modes*
- [[dbx-configure-auto-loader-streams-in-directory-listing-mode]] — trang gốc có link tới trang *Configure Auto Loader streams in directory listing mode*
- [[dbx-configure-auto-loader-streams-in-file-notification-mode]] — trang gốc có link tới trang *Configure Auto Loader streams in file notification mode*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-what-is-auto-loader]] (silver) — https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader
