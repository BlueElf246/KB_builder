---
doc_id: dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior
title: "SQL warehouse sizing, scaling, and queuing behavior"
bronze: "bronze/databricks-docs-de-associate/SQL warehouse sizing, scaling, and queuing behavior.md"
bronze_sha1: 52510359c064
source_url: https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# SQL warehouse sizing, scaling, and queuing behavior

Trang tài liệu chính thức Databricks (AWS). Learn about SQL warehouse sizing, autoscaling, and queuing behavior. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This article explains how to size, scale, and manage query queues for Databricks SQL warehouses to optimize performance and cost. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Giới thiệu]] |
| s1 | Serverless SQL warehouse management | L15-18 | prose | Serverless SQL warehouses use *Intelligent Workload Management* (IWM) to automatically manage query workloads. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Serverless SQL warehouse management]] |
| s2 | › Intelligent Workload Management and autoscaling | L19-34 | prose, list | IWM uses machine learning models to dynamically manage compute resources: When a new query arrives, IWM predicts its resource requirements and checks available capacity. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Intelligent Workload Management and autoscaling]] |
| s3 | › Sizing a serverless SQL warehouse | L35-47 | prose, list, callout | Cluster size (for example, X-Small, Medium, Large) determines the compute resources available for a single cluster. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Sizing a serverless SQL warehouse]] |
| s4 | Statement timeout | L48-55 | prose | You can set a statement timeout on a single SQL warehouse so that long-running queries on that warehouse are timed out after a duration you specify. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Statement timeout]] |
| s5 | Monitoring warehouse performance | L56-63 | prose, list | You can monitor and right-size any SQL warehouse using these tools. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Monitoring warehouse performance]] |
| s6 | Classic and pro SQL warehouses | L64-67 | prose | Classic and pro warehouses use a manual scaling model where you configure the number of clusters. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Classic and pro SQL warehouses]] |
| s7 | › Sizing and cluster provisioning | L68-89 | prose, table, callout | The 5X-Large cluster size is in Public Preview for pro and serverless SQL warehouses in all regions. Contains table columns Cluster size, Driver instance type, Worker count. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Sizing and cluster provisioning]] |
| s8 | Availability zones (AZ) for pro and classic SQL warehouses | L90-96 | prose, callout | For SQL warehouses, AWS availability zones are set to auto (Auto-AZ), where the AZ is automatically selected based on available IPs in the workspace subnets. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Availability zones (AZ) for pro and classic SQL warehouses]] |
| s9 | › Queuing and autoscaling logic | L97-110 | prose, list | For classic and pro warehouses, autoscaling adds clusters based on the estimated time to process all running and queued queries: 2-6 minutes of query load: Add 1 cluster. | [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior#Queuing and autoscaling logic]] |
