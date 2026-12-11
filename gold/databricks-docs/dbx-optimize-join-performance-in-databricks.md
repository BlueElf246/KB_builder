---
topic: databricks-docs
sources: [dbxdoc-optimize-join-performance-in-databricks#s0]
updated: 2026-11-30
---

# Optimize join performance in Databricks

Trang tài liệu chính thức Databricks (AWS): Optimize join performance in Databricks: avoid cross joins, order joins smallest-first, save intermediate results, and keep fresh table statistics. Bài giữ nguyên nội dung gốc (tiếng Anh) của 1 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-optimize-join-performance-in-databricks#s0]

With Databricks you can create joins across your batch or streaming tables. Some joins can be expensive. The following can help you optimize your joins.

For more information about joins, see [Work with joins on Databricks](https://docs.databricks.com/aws/en/transform/join).

Compute with Photon enabled always selects the best join type. See [What is Photon?](https://docs.databricks.com/aws/en/compute/photon). Using a recent Databricks Runtime version with Photon enabled generally provides good join performance, but you should also consider the following recommendations:

- Cross joins are expensive. Remove cross joins from workloads and queries that require low latency or frequent recomputation.
- Join order matters. When performing multiple joins, always join your smallest tables first and then join the result with larger tables.
- The optimizer can struggle on queries with many joins and aggregations. Saving out intermediate results can accelerate query planning and computing results.
- Keep fresh statistics to improve performance. Predictive optimization automatically updates and maintains statistics. See [Predictive optimization for Unity Catalog managed tables](https://docs.databricks.com/aws/en/optimizations/predictive-optimization).
	You can also run the query `ANALYZE TABLE table_name COMPUTE STATISTICS` to update statistics in the query planner.

> [!note]
> In Databricks Runtime 14.3 LTS and above, you can modify the columns that Delta Lake collects stats on for data skipping and then recompute existing statistics in the Delta log. See [Specify statistics columns](https://docs.databricks.com/aws/en/tables/data-skipping#stats-cols).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-work-with-joins-on-databricks]] — trang gốc có link tới trang *Work with joins on Databricks*
- [[dbx-predictive-optimization-for-unity-catalog-managed-tables]] — trang gốc có link tới trang *Predictive optimization for Unity Catalog managed tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-optimize-join-performance-in-databricks]] (silver) — https://docs.databricks.com/aws/en/transform/optimize-joins
