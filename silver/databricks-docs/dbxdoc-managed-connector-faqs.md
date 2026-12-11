---
doc_id: dbxdoc-managed-connector-faqs
title: "Managed connector FAQs"
bronze: "bronze/databricks-docs-de-associate/Managed connector FAQs.md"
bronze_sha1: 639dbe381533
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/faq
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Managed connector FAQs

Trang tài liệu chính thức Databricks (AWS). Find answers to frequently asked questions about managed connectors in Databricks Lakeflow Connect. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Find answers to frequently asked questions about managed connectors in Databricks Lakeflow Connect. | [[dbx-managed-connector-faqs#Giới thiệu]] |
| s1 | Which managed connectors does Databricks support? | L15-18 | prose | Lakeflow Connect offers managed connectors for Salesforce, SQL Server, ServiceNow, and Google Analytics. | [[dbx-managed-connector-faqs#Which managed connectors does Databricks support?]] |
| s2 | Which interfaces do managed connectors support? | L19-28 | prose, list | All managed connectors support pipeline creation using Databricks APIs and Declarative Automation Bundles. | [[dbx-managed-connector-faqs#Which interfaces do managed connectors support?]] |
| s3 | How do managed connectors handle schema evolution? | L29-41 | prose, list | Many managed connectors automatically handle new and deleted columns unless you opt out by explicitly specifying the columns that you'd like to ingest. | [[dbx-managed-connector-faqs#How do managed connectors handle schema evolution?]] |
| s4 | Can I customize managed connectors? | L42-45 | prose | You can choose the ingested objects, destination, schedule, permissions, notifications, and more. | [[dbx-managed-connector-faqs#Can I customize managed connectors?]] |
| s5 | What's the difference between managed connectors, Lakehouse Federation, and OpenSharing? | L46-58 | prose, list | Lakehouse Federation allows you to query external data sources without moving your data. | [[dbx-managed-connector-faqs#What's the difference between managed connectors, Lakehouse Federation, and OpenSharing?]] |
| s6 | What's the difference between managed connectors and Auto Loader? | L59-62 | prose | Managed connectors allow you to incrementally ingest data from SaaS applications like Salesforce and databases like SQL Server. | [[dbx-managed-connector-faqs#What's the difference between managed connectors and Auto Loader?]] |
| s7 | Can managed connectors write back to the data source? | L63-66 | prose | No. If you're interested in this functionality, reach out to your account team. | [[dbx-managed-connector-faqs#Can managed connectors write back to the data source?]] |
| s8 | Are managed connectors available in all regions? | L67-70 | prose | No. See Ingestion availability. | [[dbx-managed-connector-faqs#Are managed connectors available in all regions?]] |
| s9 | Can a pipeline write to multiple destination schemas? | L71-76 | prose | This feature is supported in the Lakeflow Connect API for all managed SaaS connectors, like Salesforce, Workday, and ServiceNow. | [[dbx-managed-connector-faqs#Can a pipeline write to multiple destination schemas?]] |
| s10 | Can I edit a pipeline created using Declarative Automation Bundles or the CLI in the UI? | L77-82 | prose | Yes. Use YAML or JSON mode to edit the pipeline. | [[dbx-managed-connector-faqs#Can I edit a pipeline created using Declarative Automation Bundles or the CLI in the UI?]] |
| s11 | Can I change the name of a table that I ingest? | L83-86 | prose | Yes, you can set a name for the destination table in the Databricks UI or using Databricks APIs. | [[dbx-managed-connector-faqs#Can I change the name of a table that I ingest?]] |
| s12 | What happens if a pipeline is still running (update N) when the next update is scheduled to run (update N+1)? | L87-90 | prose | Databricks skips update N+1 and picks up on update N+2, assuming that update N has completed in time. | [[dbx-managed-connector-faqs#What happens if a pipeline is still running (update N) when the next update is scheduled to run (update N+1)?]] |
| s13 | What happens to the destination tables when an ingestion pipeline is deleted? | L91-94 | prose | The destination tables are dropped when the ingestion pipeline is deleted. | [[dbx-managed-connector-faqs#What happens to the destination tables when an ingestion pipeline is deleted?]] |
| s14 | Can I use ALTER to modify streaming tables or materialized views created by managed ingestion pipelines? | L95-124 | prose, callout, code:sql | Yes, you can modify streaming tables and materialized views created by managed ingestion pipelines using the following ALTER SQL statements: For complete syntax and examples, see ALTER STREAMING TABLE and ALTER… Contains code sql. | [[dbx-managed-connector-faqs#Can I use ALTER to modify streaming tables or materialized views created by managed ingestion pipelines?]] |
| s15 | How are managed connectors priced? | L125-134 | prose | Managed connectors have a compute-based pricing model. | [[dbx-managed-connector-faqs#How are managed connectors priced?]] |
| s16 | Can an ingestion gateway run in a serverless-only workspace? | L135-138 | prose | No. Gateways require classic compute and can't be deployed in a workspace that doesn't support classic compute. | [[dbx-managed-connector-faqs#Can an ingestion gateway run in a serverless-only workspace?]] |
| s17 | Can I enable the Delta Lake change data feed on a target table? | L139-142 | prose | This is enabled for all target tables. | [[dbx-managed-connector-faqs#Can I enable the Delta Lake change data feed on a target table?]] |
| s18 | How do I read a destination table incrementally in a downstream pipeline? | L143-151 | prose, list | Destination tables that use SCD type 1 or SCD type 2 receive updates and deletes as MERGE commits during normal pipeline updates, even when you don't modify the tables yourself. | [[dbx-managed-connector-faqs#How do I read a destination table incrementally in a downstream pipeline?]] |
| s19 | How does row filtering handle rows or queries that change after the initial load? | L152-155 | prose | Row filtering behavior varies depending on whether a row or the filter query is updated after the initial load. | [[dbx-managed-connector-faqs#How does row filtering handle rows or queries that change after the initial load?]] |
| s20 | Connector-specific FAQs | L156-224 | prose, list | For connector-specific FAQs, see the documentation for your connector: 1Password Event Logs connector FAQ; Adobe Commerce connector FAQ; Aha! | [[dbx-managed-connector-faqs#Connector-specific FAQs]] |
