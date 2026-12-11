---
doc_id: dbxdoc-adaptive-query-execution
title: "Adaptive query execution"
bronze: "bronze/databricks-docs-de-associate/Adaptive query execution.md"
bronze_sha1: fc43bc577310
source_url: https://docs.databricks.com/aws/en/optimizations/aqe
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Adaptive query execution

Trang tài liệu chính thức Databricks (AWS). Adaptive query execution (AQE) re-optimizes Spark queries at runtime in Databricks, coalescing partitions, switching join strategies, and handling skew. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose | Adaptive query execution (AQE) is query re-optimization that occurs during query execution. | [[dbx-adaptive-query-execution#Giới thiệu]] |
| s1 | Capabilities | L21-29 | prose, list | AQE has four major features: Dynamically changes sort merge join into broadcast hash join. | [[dbx-adaptive-query-execution#Capabilities]] |
| s2 | Supported queries | L30-38 | prose, list | AQE applies to queries that meet both of these conditions: The query isn't a streaming query. | [[dbx-adaptive-query-execution#Supported queries]] |
| s3 | Query plans | L39-44 | prose | AQE-applied queries contain one or more AdaptiveSparkPlan nodes, usually as the root node of each main query or sub-query. | [[dbx-adaptive-query-execution#Query plans]] |
| s4 | › Spark UI | L45-53 | prose, image | The query plan diagram in the Spark UI shows the most current plan and updates as the query runs. | [[dbx-adaptive-query-execution#Spark UI]] |
| s5 | › DataFrame.explain() | L54-74 | prose, list, image | DataFrame.explain() shows two plans under each AdaptiveSparkPlan node: the initial plan, before AQE applies any optimizations, and the current plan. | [[dbx-adaptive-query-execution#DataFrame.explain()]] |
| s6 | › SQL EXPLAIN | L75-83 | prose, image | SQL EXPLAIN doesn't run the query, so AQE can't re-optimize it. | [[dbx-adaptive-query-execution#SQL EXPLAIN]] |
| s7 | Identify applied optimizations in a query plan | L84-106 | prose, list, image | When AQE applies an optimization, the query plan changes. | [[dbx-adaptive-query-execution#Identify applied optimizations in a query plan]] |
| s8 | Configuration | L107-110 | prose | These Apache Spark configuration properties control AQE. | [[dbx-adaptive-query-execution#Configuration]] |
| s9 | › Enable AQE and tune individual optimizations | L111-121 | prose, table | Use these properties to turn AQE on or off and to tune auto-optimized shuffle, broadcast join switching, and empty relation propagation: Contains table columns Property, Type, Default, Description. | [[dbx-adaptive-query-execution#Enable AQE and tune individual optimizations]] |
| s10 | › Dynamically coalesce partitions | L122-130 | table | Contains table columns Property, Type, Default, Description. | [[dbx-adaptive-query-execution#Dynamically coalesce partitions]] |
| s11 | › Dynamically handle skew join | L131-140 | prose, table | AQE treats a partition as skewed only when both of these conditions are true: (partition size > skewedPartitionFactor * median partition size) and (partition size > skewedPartitionThresholdInBytes). Contains table columns Property, Type, Default, Description. | [[dbx-adaptive-query-execution#Dynamically handle skew join]] |
| s12 | Frequently asked questions (FAQ) | L141-142 | — | Heading only; sub-sections: Why didn't AQE broadcast a small join table?, Should I still use a broadcast join hint with AQE enabled?, Should I use the skew join hint or AQE skew join handling?, Why didn't AQE reorder my joins?, Why didn't AQE detect my data skew?. | [[dbx-adaptive-query-execution#Frequently asked questions (FAQ)]] |
| s13 | › Why didn't AQE broadcast a small join table? | L143-149 | prose, list | If the table is smaller than spark.databricks.adaptive.autoBroadcastJoinThreshold but AQE doesn't broadcast it, check these causes: The join type doesn't support broadcast. | [[dbx-adaptive-query-execution#Why didn't AQE broadcast a small join table?]] |
| s14 | › Should I still use a broadcast join hint with AQE enabled? | L150-155 | prose | Yes, if you know your query well. | [[dbx-adaptive-query-execution#Should I still use a broadcast join hint with AQE enabled?]] |
| s15 | › Should I use the skew join hint or AQE skew join handling? | L156-159 | prose | Use AQE skew join handling. | [[dbx-adaptive-query-execution#Should I use the skew join hint or AQE skew join handling?]] |
| s16 | › Why didn't AQE reorder my joins? | L160-163 | prose | AQE doesn't reorder joins at runtime. | [[dbx-adaptive-query-execution#Why didn't AQE reorder my joins?]] |
| s17 | › Why didn't AQE detect my data skew? | L164-182 | prose, list, table | AQE treats a partition as skewed only when both of these conditions are true: The partition is larger than spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes (default 256MB). Contains table columns Join type, Skew optimized on left side, Skew optimized on right side. | [[dbx-adaptive-query-execution#Why didn't AQE detect my data skew?]] |
| s18 | Legacy | L183-186 | prose | Spark 1.6 introduced a feature called adaptive execution, but AQE in Spark 3.0 is a different feature. | [[dbx-adaptive-query-execution#Legacy]] |
