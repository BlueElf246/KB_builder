---
topic: databricks-docs
sources: [dbxdoc-adaptive-query-execution#s0-s18]
updated: 2026-11-30
---

# Adaptive query execution

Trang tài liệu chính thức Databricks (AWS): Adaptive query execution (AQE) re-optimizes Spark queries at runtime in Databricks, coalescing partitions, switching join strategies, and handling skew. Bài giữ nguyên nội dung gốc (tiếng Anh) của 19 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-adaptive-query-execution#s0]

Adaptive query execution (AQE) is query re-optimization that occurs during query execution.

Before a query runs, the optimizer chooses a query plan based on estimates of the data size. Those estimates might be wrong if table statistics are missing or stale, if the data is skewed, or for later steps in a complex query. A plan built on wrong estimates might use a slow join strategy, create too many small tasks after a shuffle, or create a few oversized tasks that hold up the whole stage. AQE fixes these problems by re-optimizing the plan while the query runs, based on the actual size of the data.

At the end of each shuffle or broadcast exchange, Databricks has accurate statistics for the data produced so far. AQE uses these statistics to choose a better physical strategy, pick an optimal number and size of post-shuffle partitions, or apply optimizations that otherwise require query hints, such as skew join handling.

AQE is enabled by default. You don't need to change your queries to benefit from it. Check whether AQE changed a query plan when you troubleshoot a slow query. Tune AQE settings only when the defaults don't fit your workload. See [Query plans](#query-plans) and [Configuration](#configuration).

## Capabilities   ^[dbxdoc-adaptive-query-execution#s1]

AQE has four major features:

- Dynamically changes sort merge join into broadcast hash join.
- Dynamically coalesces partitions (combine small partitions into reasonably sized partitions) after shuffle exchange. Very small tasks have worse I/O throughput and tend to suffer more from scheduling overhead and task setup overhead. Combining small tasks saves resources and improves cluster throughput.
- Dynamically handles skew in sort merge join and shuffle hash join by splitting (and replicating if needed) skewed tasks into roughly evenly sized tasks.
- Dynamically detects and propagates empty relations, which are parts of a query that return no rows.

## Supported queries   ^[dbxdoc-adaptive-query-execution#s2]

AQE applies to queries that meet both of these conditions:

- The query isn't a streaming query.
- The query contains at least one exchange (usually from a join, aggregate, or window), at least one subquery, or both.

AQE re-optimizes every supported query, but the result might be the same plan that the optimizer compiled before the query ran. To check whether AQE changed a query's plan, see [Query plans](#query-plans).

## Query plans   ^[dbxdoc-adaptive-query-execution#s3]

AQE-applied queries contain one or more `AdaptiveSparkPlan` nodes, usually as the root node of each main query or sub-query. Each `AdaptiveSparkPlan` node has an `isFinalPlan` flag. The flag is `false` before and during query execution, and changes to `true` when the query finishes.

To view a query plan, use the Spark UI, `DataFrame.explain()`, or `SQL EXPLAIN`. Each one shows different information about how AQE changes the plan.

### Spark UI   ^[dbxdoc-adaptive-query-execution#s4]

The query plan diagram in the Spark UI shows the most current plan and updates as the query runs. Nodes that have already run, and have metrics, don't change. Nodes that haven't run yet might change as AQE re-optimizes the plan.

This example shows a query plan diagram:

![[bronze/attachments/e832adff072052e371e297833119a080_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/query-plan-diagram-31052f893975d5fc24b7c95baec7338b.png)

### DataFrame.explain()   ^[dbxdoc-adaptive-query-execution#s5]

`DataFrame.explain()` shows two plans under each `AdaptiveSparkPlan` node: the initial plan, before AQE applies any optimizations, and the current plan. The current plan changes as the query runs and becomes the final plan when the query finishes.

The output includes data statistics for each shuffle and broadcast stage. The statistics depend on whether the stage has run:

- Before and during the stage run, `isRuntime` is `false` and the statistics are compile-time estimates. For example, `Statistics(sizeInBytes=1024.0 KiB, rowCount=4, isRuntime=false)`.
- After the stage runs, `isRuntime` is `true` and the statistics are runtime measurements. For example, `Statistics(sizeInBytes=658.1 KiB, rowCount=2.81E+4, isRuntime=true)`.

These screenshots show `DataFrame.explain()` output before, during, and after execution:

- Before execution
	![[bronze/attachments/5be25cf5a2389f7e3f06b05ea05bcec3_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/before-execution-9351c2cb63902859bea83305d55b6176.png)
- During execution
	![[bronze/attachments/e9f7495bbfe96f6a2e64d950086762f0_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/during-execution-ac037939ba4c4a70c705e6ce8fe2e085.png)
- After execution
	![[bronze/attachments/49ef5217483ddfd4395aa7d87c757243_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/after-execution-bc4cca60a3b899c024495cd206cdfbbe.png)

### SQL EXPLAIN   ^[dbxdoc-adaptive-query-execution#s6]

`SQL EXPLAIN` doesn't run the query, so AQE can't re-optimize it. The output shows only the initial plan, which might differ from the plan that AQE runs.

This example shows `SQL EXPLAIN` output:

![[bronze/attachments/89974e04e1eee052cf414438b5871ba7_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/sql-explain-5fa9699d34844b53e878ebf50e511f17.png)

## Identify applied optimizations in a query plan   ^[dbxdoc-adaptive-query-execution#s7]

When AQE applies an optimization, the query plan changes. To identify which optimizations took effect, compare the current or final plan with the initial plan. Each optimization changes the plan in a specific way:

- **Join strategy change.** The current or final plan has a different physical join node than the initial plan.
	![[bronze/attachments/e3378702d8f4b64bf2b362832e796f06_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/join-strategy-string-affc7dbd33f6770b98eef178722c1393.png)
- **Partition coalescing.** The plan contains a `CustomShuffleReader` node with the `Coalesced` property.
	![[bronze/attachments/efeb4539645ea99646fb617b0ad856e7_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/custom-shuffle-reader-9292ee70aa66b5036ef09962857c2af2.png)
	![[bronze/attachments/d8752c10984464e565f6f18c44a18bd2_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/custom-shuffle-reader-string-8d1ca1c19e1e47320b341188ea5c0e5a.png)
- **Skew join handling.** The plan contains a `SortMergeJoin` node with the `isSkew` field set to `true`.
	![[bronze/attachments/f3012b44c920f657299c5450ad4edf53_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/skew-join-plan-aba2daad3908b0d694b0b6577307ab9b.png)
	![[bronze/attachments/6eeb1ddcea086056935138f8e5d7d524_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/skew-join-string-ee207e0f9ee603f2630e5ac2ff025b26.png)
- **Empty relation propagation.** A `LocalTableScan` node with an empty relation field replaces part or all of the plan.
	![[bronze/attachments/a3ca19dbf24e7fb5a88229022bca25e0_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/local-table-scan-d6e92098435a2f0fa8a00cf2fc8cfa6d.png)
	![[bronze/attachments/4dc5238b3162c170176332ea7fdf29fe_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/local-table-scan-string-68f32e1ff0e75ee66e41af50a93e0576.png)

## Configuration   ^[dbxdoc-adaptive-query-execution#s8]

These Apache Spark configuration properties control AQE. Most workloads don't need to change the defaults.

### Enable AQE and tune individual optimizations   ^[dbxdoc-adaptive-query-execution#s9]

Use these properties to turn AQE on or off and to tune auto-optimized shuffle, broadcast join switching, and empty relation propagation:

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| `spark.databricks.optimizer.adaptive.enabled` | `Boolean` | `true` | Turns adaptive query execution on or off. |
| `spark.sql.shuffle.partitions` | `Integer` | `200` | The default number of partitions to use when shuffling data for joins or aggregations. Set it to `auto` to enable auto-optimized shuffle, which sets this number based on the query plan and the query input data size.  For Structured Streaming, you can't change this value between query restarts from the same checkpoint location. |
| `spark.databricks.adaptive.autoBroadcastJoinThreshold` | `Byte String` | `30MB` | The size threshold for switching a sort merge join to a broadcast hash join at runtime. |
| `spark.databricks.adaptive.emptyRelationPropagation.enabled` | `Boolean` | `true` | Turns dynamic empty relation propagation on or off. |

### Dynamically coalesce partitions   ^[dbxdoc-adaptive-query-execution#s10]

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| `spark.sql.adaptive.coalescePartitions.enabled` | `Boolean` | `true` | Turns partition coalescing on or off. |
| `spark.sql.adaptive.advisoryPartitionSizeInBytes` | `Byte String` | `64MB` | The target size after coalescing. Coalesced partitions are close to, but no larger than, this size. |
| `spark.sql.adaptive.coalescePartitions.minPartitionSize` | `Byte String` | `1MB` | The minimum size of partitions after coalescing. Coalesced partitions are no smaller than this size. |
| `spark.sql.adaptive.coalescePartitions.minPartitionNum` | `Integer` | Two times the number of cluster cores | The minimum number of partitions after coalescing. Don't set this property, because setting it overrides `spark.sql.adaptive.coalescePartitions.minPartitionSize`. |

### Dynamically handle skew join   ^[dbxdoc-adaptive-query-execution#s11]

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| `spark.sql.adaptive.skewJoin.enabled` | `Boolean` | `true` | Turns skew join handling on or off. |
| `spark.sql.adaptive.skewJoin.skewedPartitionFactor` | `Integer` | `5` | The multiplier for the median partition size that a partition must exceed to be considered skewed. |
| `spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes` | `Byte String` | `256MB` | The minimum size that a partition must exceed to be considered skewed. |

AQE treats a partition as skewed only when both of these conditions are true: `(partition size > skewedPartitionFactor * median partition size)` and `(partition size > skewedPartitionThresholdInBytes)`.

## Frequently asked questions (FAQ)   ^[dbxdoc-adaptive-query-execution#s12]

### Why didn't AQE broadcast a small join table?   ^[dbxdoc-adaptive-query-execution#s13]

If the table is smaller than `spark.databricks.adaptive.autoBroadcastJoinThreshold` but AQE doesn't broadcast it, check these causes:

- **The join type doesn't support broadcast.** Some join types can't broadcast one side. For example, AQE can't broadcast the left side of a `LEFT OUTER JOIN`.
- **The table has many empty partitions.** Most tasks in the sort merge join finish quickly, or skew join handling optimizes the join. AQE doesn't change a sort merge join to a broadcast hash join if the percentage of non-empty partitions is lower than `spark.sql.adaptive.nonEmptyPartitionRatioForBroadcastJoin`.

### Should I still use a broadcast join hint with AQE enabled?   ^[dbxdoc-adaptive-query-execution#s14]

Yes, if you know your query well. A broadcast join that the optimizer plans before the query runs usually performs better than one that AQE plans at runtime. AQE might not switch to a broadcast join until after it shuffles both sides of the join, which is when it learns the actual table sizes.

AQE respects query hints the same way that static optimization does, and still applies the dynamic optimizations that the hints don't affect.

### Should I use the skew join hint or AQE skew join handling?   ^[dbxdoc-adaptive-query-execution#s15]

Use AQE skew join handling. It's automatic and usually performs better than the skew join hint.

### Why didn't AQE reorder my joins?   ^[dbxdoc-adaptive-query-execution#s16]

AQE doesn't reorder joins at runtime. To improve the join order, collect table statistics so that the cost-based optimizer can choose a better plan. See [Cost-based optimizer](https://docs.databricks.com/aws/en/optimizations/cbo).

### Why didn't AQE detect my data skew?   ^[dbxdoc-adaptive-query-execution#s17]

AQE treats a partition as skewed only when both of these conditions are true:

- The partition is larger than `spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes` (default `256MB`).
- The partition is larger than `spark.sql.adaptive.skewJoin.skewedPartitionFactor` (default `5`) times the median partition size.

AQE also handles skew only in shuffle-based joins, which are sort merge joins and shuffle hash joins. It never optimizes skew in broadcast joins. For shuffle-based joins, the join type determines which side AQE can optimize:

| Join type | Skew optimized on left side | Skew optimized on right side |
| --- | --- | --- |
| `INNER` | Yes | Yes |
| `CROSS` | Yes | Yes |
| `LEFT OUTER` | Yes | No |
| `RIGHT OUTER` | No | Yes |
| `LEFT SEMI` | Yes | No |
| `LEFT ANTI` | Yes | No |
| `FULL OUTER` | No | No |

## Legacy   ^[dbxdoc-adaptive-query-execution#s18]

Spark 1.6 introduced a feature called adaptive execution, but AQE in Spark 3.0 is a different feature. Spark 1.6 adaptive execution only coalesces partitions dynamically. AQE is a framework that plans and replans queries based on runtime statistics, and it supports all of the optimizations on this page.

## Liên kết
- [[#Query plans]] **DETAILS** → [[#Spark UI]] — mục con *Spark UI*
- [[#Query plans]] **DETAILS** → [[#DataFrame.explain()]] — mục con *DataFrame.explain()*
- [[#Query plans]] **DETAILS** → [[#SQL EXPLAIN]] — mục con *SQL EXPLAIN*
- [[#Configuration]] **DETAILS** → [[#Enable AQE and tune individual optimizations]] — mục con *Enable AQE and tune individual optimizations*
- [[#Configuration]] **DETAILS** → [[#Dynamically coalesce partitions]] — mục con *Dynamically coalesce partitions*
- [[#Configuration]] **DETAILS** → [[#Dynamically handle skew join]] — mục con *Dynamically handle skew join*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Why didn't AQE broadcast a small join table?]] — mục con *Why didn't AQE broadcast a small join table?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Should I still use a broadcast join hint with AQE enabled?]] — mục con *Should I still use a broadcast join hint with AQE enabled?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Should I use the skew join hint or AQE skew join handling?]] — mục con *Should I use the skew join hint or AQE skew join handling?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Why didn't AQE reorder my joins?]] — mục con *Why didn't AQE reorder my joins?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Why didn't AQE detect my data skew?]] — mục con *Why didn't AQE detect my data skew?*

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-adaptive-query-execution]] (silver) — https://docs.databricks.com/aws/en/optimizations/aqe
