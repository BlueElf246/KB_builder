---
doc_id: dbxdoc-spark-api-options-reference
title: "Spark API options reference"
bronze: "bronze/databricks-docs-de-associate/Spark API options reference.md"
bronze_sha1: cc0929fb4ed6
source_url: https://docs.databricks.com/aws/en/spark/api-options
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-07
---

# Spark API options reference

Trang tài liệu chính thức Databricks (AWS). Reference documentation for Spark DataFrameReader, DataFrameWriter, DataStreamReader, and DataStreamWriter options on Databricks.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | The Spark DataFrameReader, DataFrameWriter, DataStreamReader, and DataStreamWriter APIs accept input and output options that control how Databricks reads and writes data. | [[dbx-spark-api-options-reference#Giới thiệu]] |
| s1 | DataFrameReader options | L15-18 | prose | Use these options with DataFrameReader.option(), DataFrameReader.options(), read_files, COPY INTO, and Auto Loader to control how Databricks reads data files. | [[dbx-spark-api-options-reference#DataFrameReader options]] |
| s2 | › › Example | L19-40 | prose, code:python, code:scala, code:sql | The following example sets multiLine to True for reading JSON files: *Python *Scala *SQL Contains code python, scala, sql. | [[dbx-spark-api-options-reference#Example]] |
| s3 | › Common | L41-54 | prose, table | The following options apply to all file formats. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Common]] |
| s4 | › Avro | L55-71 | prose, table | The following options apply when reading Avro files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Avro]] |
| s5 | › CSV | L72-120 | prose, table | The following options apply when reading CSV files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#CSV]] |
| s6 | › Excel | L121-134 | prose, table | The following options apply when reading Excel files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Excel]] |
| s7 | › JSON | L135-171 | prose, table | The following options apply when reading JSON files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#JSON]] |
| s8 | › Kafka | L172-181 | prose, table | For the full list of Kafka reader options, see DataStreamReader Kafka options. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Kafka]] |
| s9 | › ORC | L182-189 | prose, table | The following options apply when reading ORC files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#ORC]] |
| s10 | › Parquet | L190-201 | prose, table | The following options apply when reading Parquet files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Parquet]] |
| s11 | › State store | L202-220 | prose, table | Use these options with spark.read.format("statestore") or the read_statestore table-valued function to read Structured Streaming state data. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#State store]] |
| s12 | › Text | L221-230 | prose, table | The following options apply when reading text files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Text]] |
| s13 | › XML | L231-259 | prose, table | The following options apply when reading XML files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#XML]] |
| s14 | DataStreamReader options | L260-267 | prose | Use these options with DataStreamReader.option() to configure streaming reads from Delta Lake tables and other file-based sources. | [[dbx-spark-api-options-reference#DataStreamReader options]] |
| s15 | › › Example | L268-283 | prose, code:python, code:scala | The following example sets maxFilesPerTrigger to 10 for a Delta Lake table stream: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (2)]] |
| s16 | › Common | L284-298 | prose, table | The following options apply to Delta Lake tables and other file-based streaming sources. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Common (2)]] |
| s17 | › Auto Loader | L299-302 | prose | Use these options with the cloudFiles source to configure Auto Loader for streaming ingestion from cloud storage. | [[dbx-spark-api-options-reference#Auto Loader]] |
| s18 | › › Common | L303-326 | prose, table | The following options apply to all Auto Loader configurations. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Common (3)]] |
| s19 | › › Directory listing | L327-334 | prose, table | The following option applies when using directory listing mode. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Directory listing]] |
| s20 | › › File notification | L335-347 | prose, table | For information about configuring file notification mode, including required cloud permissions, setup instructions, and authentication methods, see Configure Auto Loader streams in file notification mode. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#File notification]] |
| s21 | › › › Cloud provider resource tags | L348-360 | prose, list | Auto Loader adds the following key-value tag pairs by default on a best-effort basis: vendor: Databricks; path: The location from where the data is loaded. | [[dbx-spark-api-options-reference#Cloud provider resource tags]] |
| s22 | › › Cloud-specific | L361-364 | prose | Auto Loader has options for configuring cloud infrastructure for file notification mode. | [[dbx-spark-api-options-reference#Cloud-specific]] |
| s23 | › › › AWS | L365-401 | prose, table | Specify the following options only if you choose cloudFiles.useNotifications = true and you want Auto Loader to set up the notification services for you: Specify the following option only if you choose… Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#AWS]] |
| s24 | › › › Azure | L402-426 | prose, table | You must specify values for all of the following options if you specify cloudFiles.useNotifications = true and you want Auto Loader to set up the notification services for you: If a Databricks service credential is… Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Azure]] |
| s25 | › › › GCP | L427-450 | prose, table | Auto Loader can automatically set up notification services for you by leveraging Databricks service credentials. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#GCP]] |
| s26 | › Delta Lake | L451-470 | prose, table | The following options apply when reading from a Delta Lake table using spark.readStream. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Delta Lake]] |
| s27 | › Kafka | L471-505 | prose, table | Use these options with either spark.readStream.format("kafka") or spark.read.format("kafka"): The following options apply only to streaming reads with spark.readStream.format("kafka"): For offset options that apply… Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Kafka (2)]] |
| s28 | › › Authentication | L506-530 | prose, table | Databricks recommends using a Unity Catalog service credential to authenticate to cloud-managed Kafka services (AWS MSK, Azure Event Hubs, or Google Cloud Managed Kafka). Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Authentication]] |
| s29 | › Kinesis | L531-575 | prose, table | Use these options with spark.readStream.format("kinesis") to read from Amazon Kinesis Data Streams. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Kinesis]] |
| s30 | › Pub/Sub | L576-597 | prose, table | Use these options with spark.readStream.format("pubsub") to subscribe to Google Pub/Sub. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Pub/Sub]] |
| s31 | › Pulsar | L598-634 | prose, table | Use these options with spark.readStream.format("pulsar") to stream from Apache Pulsar. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Pulsar]] |
| s32 | › › Authentication | L635-663 | prose, table | Databricks supports truststore and keystore authentication to Pulsar. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Authentication (2)]] |
| s33 | DataFrameWriter options | L664-667 | prose | Use these options with DataFrameWriter.option() and DataFrameWriterV2.option() to control how Databricks writes data. | [[dbx-spark-api-options-reference#DataFrameWriter options]] |
| s34 | › › Example | L668-683 | prose, code:python, code:scala | The following example sets mergeSchema to True for writing a Delta Lake table: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (3)]] |
| s35 | › Avro | L684-696 | prose, table | The following options apply when writing Avro files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Avro (2)]] |
| s36 | › Delta Lake and Apache Iceberg | L697-715 | prose, table | The following options apply when writing Delta Lake and Apache Iceberg tables. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Delta Lake and Apache Iceberg]] |
| s37 | › CSV | L716-740 | prose, table | The following options apply when writing CSV files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#CSV (2)]] |
| s38 | › Excel | L741-752 | prose, table | The following options apply when writing Excel files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Excel (2)]] |
| s39 | › JSON | L753-770 | prose, table | The following options apply when writing JSON files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#JSON (2)]] |
| s40 | › ORC | L771-778 | prose, table | The following options apply when writing ORC files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#ORC (2)]] |
| s41 | › Parquet | L779-787 | prose, table | The following options apply when writing Parquet files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Parquet (2)]] |
| s42 | › Text | L788-797 | prose, table | The following options apply when writing text files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Text (2)]] |
| s43 | › XML | L798-820 | prose, table | The following options apply when writing XML files. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#XML (2)]] |
| s44 | DataStreamWriter options | L821-824 | prose | Use these options with DataStreamWriter.option() to configure streaming writes. | [[dbx-spark-api-options-reference#DataStreamWriter options]] |
| s45 | › › Example | L825-846 | prose, code:python, code:scala | The following example sets the checkpoint location for a stream: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (4)]] |
| s46 | › Common | L847-855 | prose, table | The following options apply to all streaming write operations. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Common (4)]] |
| s47 | › Console sink | L856-864 | prose, table | The following options apply when writing streams to the console sink. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Console sink]] |
| s48 | › Delta Lake | L865-873 | prose, table | The following options apply when writing a stream to a Delta Lake table using format("delta"). Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Delta Lake (2)]] |
| s49 | › File sink | L874-881 | prose, table | The following option applies when writing a stream to file-based formats (Parquet, JSON, CSV, ORC, text). Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#File sink]] |
| s50 | › Kafka sink | L882-891 | prose, table | The following options apply when writing to Kafka. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Kafka sink]] |
| s51 | › Memory sink | L892-900 | prose, table | The following options apply when writing streams to the memory sink. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Memory sink]] |
| s52 | › PostgreSQL sink | L901-904 | prose | The following options apply when writing a stream to a Lakebase or PostgreSQL database using format("postgresql"). | [[dbx-spark-api-options-reference#PostgreSQL sink]] |
| s53 | › › Common | L905-918 | prose, table | The following options apply to all connection methods: Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Common (5)]] |
| s54 | › › Lakebase tables not registered with Unity Catalog | L919-928 | prose, table | The following options apply when you write to a Lakebase table not registered with Unity Catalog: Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#Lakebase tables not registered with Unity Catalog]] |
| s55 | › › External PostgreSQL with Unity Catalog credentials | L929-941 | prose, table, callout | This feature is in Public Preview. Contains table columns Key, Default, Valid values, Description. | [[dbx-spark-api-options-reference#External PostgreSQL with Unity Catalog credentials]] |
| s56 | Spark function options | L942-945 | prose | Some Spark SQL built-in functions accept an options map that controls parsing or serialization behavior. | [[dbx-spark-api-options-reference#Spark function options]] |
| s57 | › › Example | L946-969 | prose, code:python, code:scala | The following example parses a JSON column while dropping malformed records: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (5)]] |
| s58 | › Avro | L970-976 | prose, list | Avro functions accept the same options as the corresponding DataFrame options: from_avro and schema_of_avro use DataFrameReader Avro options. | [[dbx-spark-api-options-reference#Avro (3)]] |
| s59 | › › Example | L977-1003 | prose, table, code:python, code:scala | The following example decodes an Avro column with schema evolution enabled: *Python *Scala In addition, the Schema Registry variants of from_avro and to_avro accept the following options: Contains table columns Key, Default, Valid values, Description; code python, scala. | [[dbx-spark-api-options-reference#Example (6)]] |
| s60 | › CSV | L1004-1010 | prose, list | CSV functions accept the same options as the corresponding DataFrame options: from_csv and schema_of_csv use DataFrameReader CSV options. | [[dbx-spark-api-options-reference#CSV (3)]] |
| s61 | › › Example | L1011-1034 | prose, code:python, code:scala | The following example reads CSV with a custom separator and NULL value: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (7)]] |
| s62 | › JSON | L1035-1041 | prose, list | JSON functions accept the same options as the corresponding DataFrame options: from_json and schema_of_json use DataFrameReader JSON options. | [[dbx-spark-api-options-reference#JSON (3)]] |
| s63 | › › Example | L1042-1061 | prose, code:python, code:scala | The following example writes JSON with NULL fields ignored and pretty formatting enabled: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (8)]] |
| s64 | › Protobuf | L1062-1065 | prose | from_protobuf and to_protobuf do not use a file-based DataSource. | [[dbx-spark-api-options-reference#Protobuf]] |
| s65 | › › Example | L1066-1105 | prose, table, code:python, code:scala | The following example decodes a Protobuf column using PERMISSIVE mode: *Python *Scala Protobuf functions use the following options: Contains table columns Key, Default, Valid values, Description; code python, scala. | [[dbx-spark-api-options-reference#Example (9)]] |
| s66 | › XML | L1106-1112 | prose, list | XML functions accept the same options as the corresponding DataFrame options: from_xml and schema_of_xml use DataFrameReader XML options. | [[dbx-spark-api-options-reference#XML (3)]] |
| s67 | › › Example | L1113-1132 | prose, code:python, code:scala | The following example writes XML with custom root and row tags: *Python *Scala Contains code python, scala. | [[dbx-spark-api-options-reference#Example (10)]] |
