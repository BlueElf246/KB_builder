---
topic: databricks-docs
sources: [dbxdoc-ingest-data-from-cloud-object-storage#s0-s7]
updated: 2026-11-30
---

# Ingest data from cloud object storage

Trang tài liệu chính thức Databricks (AWS): Learn about options for data ingestion from cloud object storage. Bài giữ nguyên nội dung gốc (tiếng Anh) của 8 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-ingest-data-from-cloud-object-storage#s0]

This article lists the ways you can configure incremental ingestion from cloud object storage.

With Auto Loader in [Lakeflow pipelines](https://docs.databricks.com/aws/en/getting-started/data-pipeline-get-started), you can ingest new files incrementally while pipelines manage schema and checkpoint settings. On [serverless compute](https://docs.databricks.com/aws/en/ldp/serverless), Databricks also manages the compute infrastructure.

## Add data UI   ^[dbxdoc-ingest-data-from-cloud-object-storage#s1]

To learn how to use the add data UI to create a managed table from data in cloud object storage, see [Load data using a Unity Catalog external location](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/add-data-external-locations).

## Notebook or SQL editor   ^[dbxdoc-ingest-data-from-cloud-object-storage#s2]

This section describes options for configuring incremental ingestion from cloud object storage using a notebook or the Databricks SQL editor.

### Auto Loader   ^[dbxdoc-ingest-data-from-cloud-object-storage#s3]

[Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) incrementally and efficiently processes new data files as they arrive in cloud storage without additional setup. Auto Loader provides a Structured Streaming source called `cloudFiles`. Given an input directory path on the cloud file storage, the `cloudFiles` source automatically processes new files as they arrive, with the option of also processing existing files in that directory.

### COPY INTO   ^[dbxdoc-ingest-data-from-cloud-object-storage#s4]

With [COPY INTO](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/), SQL users can idempotently and incrementally ingest data from cloud object storage into Delta tables. You can use `COPY INTO` in Databricks SQL, notebooks, and Lakeflow Jobs.

### When to use COPY INTO and when to use Auto Loader   ^[dbxdoc-ingest-data-from-cloud-object-storage#s5]

Here are a few things to consider when choosing between Auto Loader and `COPY INTO`:

- If you're going to ingest files in the order of thousands over time, you can use `COPY INTO`. If you are expecting files in the order of millions or more over time, use Auto Loader. Auto Loader requires fewer total operations to discover files compared to `COPY INTO` and can split the processing into multiple batches, which means that Auto Loader is less expensive and more efficient at scale.
- If your data schema is going to evolve frequently, Auto Loader provides better primitive data types around schema inference and evolution. See [Configure schema inference and evolution in Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema) for more details.
- Loading a subset of re-uploaded files can be a bit easier to manage with `COPY INTO`. With Auto Loader, it's harder to reprocess a select subset of files. However, you can use `COPY INTO` to reload the subset of files while an Auto Loader stream is running simultaneously.
- For an even more scalable and robust file ingestion experience, Auto Loader enables SQL users to leverage streaming tables. See [Use standalone streaming tables](https://docs.databricks.com/aws/en/sql/mv-st/streaming).

For a brief overview and demonstration of Auto Loader and `COPY INTO`, watch the following YouTube video (2 minutes).

![](https://www.youtube.com/watch?v=Wte44wRZKDk)

### Automate ETL with Lakeflow pipelines and Auto Loader   ^[dbxdoc-ingest-data-from-cloud-object-storage#s6]

You can simplify deployment of scalable, incremental ingestion infrastructure with Auto Loader and Lakeflow pipelines. Lakeflow pipelines do not use the standard interactive execution found in notebooks; instead, they emphasize deployment of infrastructure ready for production.

- [Tutorial: Build an ETL pipeline with Lakeflow pipelines](https://docs.databricks.com/aws/en/getting-started/data-pipeline-get-started)
- [Set up incremental ingestion from Amazon S3](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/onboard-data)
- [Streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables)

## Third-party ingestion tools   ^[dbxdoc-ingest-data-from-cloud-object-storage#s7]

Databricks validates technology partner integrations that enable you to ingest from various sources, including cloud object storage. These integrations enable low-code, scalable data ingestion from a variety of sources into Databricks. See [Technology partners](https://docs.databricks.com/aws/en/integrations/). Some technology partners are featured in [What is Databricks Partner Connect?](https://docs.databricks.com/aws/en/partner-connect/), which provides a UI that simplifies connecting third-party tools to your lakehouse data.

## Liên kết
- [[#Notebook or SQL editor]] **DETAILS** → [[#Auto Loader]] — mục con *Auto Loader*
- [[#Notebook or SQL editor]] **DETAILS** → [[#COPY INTO]] — mục con *COPY INTO*
- [[#Notebook or SQL editor]] **DETAILS** → [[#When to use COPY INTO and when to use Auto Loader]] — mục con *When to use COPY INTO and when to use Auto Loader*
- [[#Notebook or SQL editor]] **DETAILS** → [[#Automate ETL with Lakeflow pipelines and Auto Loader]] — mục con *Automate ETL with Lakeflow pipelines and Auto Loader*

## Liên quan
- [[dbx-what-is-auto-loader]] — trang gốc có link tới trang *What is Auto Loader?*
- [[dbx-get-started-using-copy-into-to-load-data]] — trang gốc có link tới trang *Get started using COPY INTO to load data*
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader]] — trang gốc có link tới trang *Configure schema inference and evolution in Auto Loader*
- [[dbx-streaming-tables]] — trang gốc có link tới trang *Streaming tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-ingest-data-from-cloud-object-storage]] (silver) — https://docs.databricks.com/aws/en/ingestion/cloud-object-storage
