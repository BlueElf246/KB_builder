---
doc_id: dbxdoc-override-with-target-settings
title: "Override with target settings"
bronze: "bronze/databricks-docs-de-associate/Override with target settings.md"
bronze_sha1: b57a723c553d
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/overrides
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Override with target settings

Trang tài liệu chính thức Databricks (AWS). Learn how to override or join top-level settings with target settings in Declarative Automation Bundles. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Variables và overrides của Declarative Automation Bundles theo môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page describes how to override or join top-level settings with target settings in Declarative Automation Bundles. | [[dbx-override-with-target-settings#Giới thiệu]] |
| s1 | Artifact settings override | L15-34 | prose, code:yaml | You can override the artifact settings in a top-level artifacts mapping with the artifact settings in a targets mapping, for example: If any artifact setting is defined both in the top-level artifacts mapping and the… Contains code yaml. | [[dbx-override-with-target-settings#Artifact settings override]] |
| s2 | › Example 1: Artifact settings defined only in the top-level artifacts mapping | L35-63 | prose, code:yaml, code:json | To demonstrate how this works in practice, in the following example, path is defined in the top-level artifacts mapping, which defines all of the settings for the artifact: When you run databricks bundle validate for… Contains code yaml, json. | [[dbx-override-with-target-settings#Example 1: Artifact settings defined only in the top-level artifacts mapping]] |
| s3 | › Example 2: Conflicting artifact settings defined in multiple artifact mappings | L64-98 | prose, code:yaml, code:json | In this example, path is defined both in the top-level artifacts mapping and in the artifacts mapping in targets. Contains code yaml, json. | [[dbx-override-with-target-settings#Example 2: Conflicting artifact settings defined in multiple artifact mappings]] |
| s4 | Cluster settings overrides | L99-157 | prose, code:yaml×2 | You can override or join the job or pipeline cluster settings for a target. Contains code yaml×2. | [[dbx-override-with-target-settings#Cluster settings overrides]] |
| s5 | › Example 1: New job cluster settings defined in multiple resource mappings and with no settings conflicts | L158-211 | prose, code:yaml, code:json | In this example, spark_version in the top-level resources mapping is combined with node_type_id and num_workers in the resources mapping in targets to define the settings for the job_cluster_key named my-cluster:… Contains code yaml, json. | [[dbx-override-with-target-settings#Example 1: New job cluster settings defined in multiple resource mappings and with no settings conflicts]] |
| s6 | › Example 2: Conflicting new job cluster settings defined in multiple resource mappings | L212-267 | prose, code:yaml, code:json | In this example, spark_version, and num_workers are defined both in the top-level resources mapping and in the resources mapping in targets. Contains code yaml, json. | [[dbx-override-with-target-settings#Example 2: Conflicting new job cluster settings defined in multiple resource mappings]] |
| s7 | › Example 3: Pipeline cluster settings defined in multiple resource mappings and with no settings conflicts | L268-313 | prose, code:yaml, code:json | In this example, node_type_id in the top-level resources mapping is combined with num_workers in the resources mapping in targets to define the settings for the label named default: When you run databricks bundle… Contains code yaml, json. | [[dbx-override-with-target-settings#Example 3: Pipeline cluster settings defined in multiple resource mappings and with no settings conflicts]] |
| s8 | › Example 4: Conflicting pipeline cluster settings defined in multiple resource mappings | L314-360 | prose, code:yaml, code:json | In this example, num_workers is defined both in the top-level resources mapping and in the resources mapping in targets. Contains code yaml, json. | [[dbx-override-with-target-settings#Example 4: Conflicting pipeline cluster settings defined in multiple resource mappings]] |
| s9 | Job task settings override | L361-391 | prose, code:yaml | You can use the tasks mapping within a job definition to join the job tasks settings in a top-level resources mapping with the job task settings in a targets mapping, for example: To join the top-level resources… Contains code yaml. | [[dbx-override-with-target-settings#Job task settings override]] |
| s10 | › Example 1: Job task settings defined in multiple resource mappings and with no settings conflicts | L392-445 | prose, code:yaml, code:json | In this example, spark_version in the top-level resources mapping is combined with node_type_id and num_workers in the resources mapping in targets to define the settings for the task_key named my-task: When you run… Contains code yaml, json. | [[dbx-override-with-target-settings#Example 1: Job task settings defined in multiple resource mappings and with no settings conflicts]] |
| s11 | › Example 2: Conflicting job task settings defined in multiple resource mappings | L446-501 | prose, code:yaml, code:json | In this example, spark_version, and num_workers are defined both in the top-level resources mapping and in the resources mapping in targets. Contains code yaml, json. | [[dbx-override-with-target-settings#Example 2: Conflicting job task settings defined in multiple resource mappings]] |
