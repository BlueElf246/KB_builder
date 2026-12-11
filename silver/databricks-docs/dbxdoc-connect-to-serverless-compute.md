---
doc_id: dbxdoc-connect-to-serverless-compute
title: "Connect to serverless compute"
bronze: "bronze/databricks-docs-de-associate/Connect to serverless compute.md"
bronze_sha1: ce68471ca582
source_url: https://docs.databricks.com/aws/en/compute/serverless
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Connect to serverless compute

Trang tài liệu chính thức Databricks (AWS). Run notebooks, jobs, and Lakeflow pipelines on Databricks-managed serverless compute. Check requirements and choose a performance mode for scheduled workloads. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Connect notebooks, jobs, and Lakeflow pipelines to serverless compute in Databricks. | [[dbx-connect-to-serverless-compute#Giới thiệu]] |
| s1 | What is serverless compute? | L15-27 | prose, callout | Serverless compute is a Databricks-managed service that allows users to quickly connect to on-demand computing resources for notebooks, workflows, and Lakeflow pipelines. | [[dbx-connect-to-serverless-compute#What is serverless compute?]] |
| s2 | Use serverless compute for your workloads | L28-40 | prose, list | Use the following pages to learn how to configure workloads to use serverless compute: Serverless notebooks; Shared Serverless for Git folders and bundles (Beta); Serverless jobs; Serverless Lakeflow pipelines;… | [[dbx-connect-to-serverless-compute#Use serverless compute for your workloads]] |
| s3 | Other features that use serverless infrastructure | L41-49 | prose, list | Many Databricks features run on serverless infrastructure but are configured and managed separately from serverless compute for notebooks, jobs, and Lakeflow pipelines. | [[dbx-connect-to-serverless-compute#Other features that use serverless infrastructure]] |
| s4 | Serverless compute requirements | L50-55 | prose | Serverless compute is available by default in most workspaces. | [[dbx-connect-to-serverless-compute#Serverless compute requirements]] |
| s5 | Serverless compute limitations | L56-59 | prose | For a list of limitations, see Serverless compute limitations. | [[dbx-connect-to-serverless-compute#Serverless compute limitations]] |
| s6 | Frequently asked questions (FAQ) | L60-74 | list | How are releases rolled out? | [[dbx-connect-to-serverless-compute#Frequently asked questions (FAQ)]] |
| s7 | › How are releases rolled out? | L75-78 | prose | Serverless compute is a *versionless* product, which means that Databricks automatically upgrades the serverless compute runtime to support enhancements and upgrades to the platform. | [[dbx-connect-to-serverless-compute#How are releases rolled out?]] |
| s8 | › How do I determine which serverless version I am running? | L79-82 | prose | Serverless workloads always run on the latest runtime version. | [[dbx-connect-to-serverless-compute#How do I determine which serverless version I am running?]] |
| s9 | › How do I estimate costs for serverless? | L83-88 | prose | Databricks recommends running and benchmarking a representative or specific workload and then analyzing the billing system table. | [[dbx-connect-to-serverless-compute#How do I estimate costs for serverless?]] |
| s10 | › How do I analyze DBU usage for a specific workload? | L89-92 | prose | To see the cost for a specific workload, query the system.billing.usage system table. | [[dbx-connect-to-serverless-compute#How do I analyze DBU usage for a specific workload?]] |
| s11 | › Is there a delay between when you run a job or query and the appearance of charges on the billable usage system table? | L93-96 | prose | Yes, there could be up to a 24-hour delay between when you run a workload and its usage being reflected in the billable usage system table. | [[dbx-connect-to-serverless-compute#Is there a delay between when you run a job or query and the appearance of charges on the billable usage system table?]] |
| s12 | › Why do I see billing records for serverless jobs even though I haven't run serverless workloads? | L97-100 | prose | Data quality monitoring and predictive optimization run on serverless infrastructure and are billed under the serverless jobs SKU. | [[dbx-connect-to-serverless-compute#Why do I see billing records for serverless jobs even though I haven't run serverless workloads?]] |
| s13 | › Does serverless compute support private repos? | L101-104 | prose | Repositories can be private or require authentication. | [[dbx-connect-to-serverless-compute#Does serverless compute support private repos?]] |
| s14 | › How do I install libraries for my job tasks? | L105-108 | prose | Databricks recommends using environments to install and manage libraries for your jobs. | [[dbx-connect-to-serverless-compute#How do I install libraries for my job tasks?]] |
| s15 | › Can I connect to custom data sources? | L109-112 | prose | No, only sources that use Lakehouse Federation are supported. | [[dbx-connect-to-serverless-compute#Can I connect to custom data sources?]] |
| s16 | › How does the serverless compute plane networking work? | L113-116 | prose | Serverless compute resources run in the serverless compute plane, which is managed by Databricks. | [[dbx-connect-to-serverless-compute#How does the serverless compute plane networking work?]] |
| s17 | › Can I configure serverless compute for jobs with Declarative Automation Bundles? | L117-120 | prose | Yes, Declarative Automation Bundles can be used to configure jobs that use serverless compute. | [[dbx-connect-to-serverless-compute#Can I configure serverless compute for jobs with Declarative Automation Bundles?]] |
| s18 | › How do I run my serverless workload from my local development machine or from my data application? | L121-124 | prose | Databricks Connect allows you to connect to Databricks from your local machine and run workloads on serverless. | [[dbx-connect-to-serverless-compute#How do I run my serverless workload from my local development machine or from my data application?]] |
