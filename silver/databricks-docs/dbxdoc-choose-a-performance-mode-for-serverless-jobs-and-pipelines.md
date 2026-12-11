---
doc_id: dbxdoc-choose-a-performance-mode-for-serverless-jobs-and-pipelines
title: "Choose a performance mode for serverless jobs and pipelines"
bronze: "bronze/databricks-docs-de-associate/Choose a performance mode for serverless jobs and pipelines.md"
bronze_sha1: aa60ca24a3d4
source_url: https://docs.databricks.com/aws/en/compute/serverless/performance-modes
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Choose a performance mode for serverless jobs and pipelines

Trang tài liệu chính thức Databricks (AWS). Choose a performance mode for serverless jobs and pipelines, compare startup time and cost, and set the mode for each workload. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-24 | prose, list, callout | Serverless jobs and pipelines run in one of the following performance modes: Performance-optimized mode (default): Databricks keeps a pool of warm compute ready, so workloads typically start in less than a minute and… | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Giới thiệu]] |
| s1 | Compare the performance modes | L25-39 | prose, table | The following table compares the two performance modes: Performance-optimized mode is the default for serverless jobs and pipelines, whether you create them in the UI, with the API, with Declarative Automation… Contains table columns Performance-optimized mode (default), Standard mode. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Compare the performance modes]] |
| s2 | Choose a mode for your workload | L40-64 | prose, list | Performance-optimized mode is the default. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Choose a mode for your workload]] |
| s3 | › Try standard mode on an existing job | L65-75 | prose, list | To measure the effect of standard mode on a job before you commit to it, do the following: Switch the job to standard mode. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Try standard mode on an existing job]] |
| s4 | Support for performance mode by workload type | L76-95 | prose, list | You can directly configure performance mode for the following types of serverless compute workloads: Serverless notebook, Python script, Python wheel, JAR, and dbt tasks, including notebooks that a task runs with… | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Support for performance mode by workload type]] |
| s5 | Switch a job to standard mode | L96-224 | prose, list, callout, code:yaml, code:bash×3, code:python, code:hcl | To change the performance mode of a job, you need the CAN MANAGE permission on the job. Contains code yaml, bash×3, python, hcl. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Switch a job to standard mode]] |
| s6 | Switch a pipeline to standard mode | L225-247 | prose, list | A serverless pipeline uses the performance mode of the job that runs it. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Switch a pipeline to standard mode]] |
| s7 | Check which mode a run used | L248-255 | prose, list | The mode that a run uses can differ from the job's setting. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Check which mode a run used]] |
| s8 | Measure the cost of each mode | L256-259 | prose | Use the billable usage system table to find workloads to switch and to measure what standard mode saves. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Measure the cost of each mode]] |
| s9 | › Find jobs and pipelines to switch to standard mode | L260-296 | prose, code:sql | The following query lists the serverless jobs and pipelines that used performance-optimized mode in the last 30 days, sorted by list cost. Contains code sql. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Find jobs and pipelines to switch to standard mode]] |
| s10 | › Compare a job's usage before and after you switch | L297-322 | prose, code:sql | After a job has run in both modes, the following query compares the DBUs that its tasks consume per run in each mode. Contains code sql. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Compare a job's usage before and after you switch]] |
| s11 | Frequently asked questions (FAQ) about serverless performance modes | L323-324 | — | Heading only; sub-sections: Does standard mode have a different price?, Can I set a default mode for all jobs in a workspace?, Can tasks in the same job use different modes?, When does a mode change take effect?, Why did a run use a different mode than its job?, Why does a job use standard mode when I didn't choose it?, …. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Frequently asked questions (FAQ) about serverless performance modes]] |
| s12 | › Does standard mode have a different price? | L325-328 | prose | No. Both modes bill under the same SKU at the same price per DBU. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Does standard mode have a different price?]] |
| s13 | › Can I set a default mode for all jobs in a workspace? | L329-332 | prose | No. You set the mode for each job and each pipeline schedule. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Can I set a default mode for all jobs in a workspace?]] |
| s14 | › Can tasks in the same job use different modes? | L333-336 | prose | No. The mode applies to the whole job. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Can tasks in the same job use different modes?]] |
| s15 | › When does a mode change take effect? | L337-340 | prose | A change applies to runs that start after you save it. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#When does a mode change take effect?]] |
| s16 | › Why did a run use a different mode than its job? | L341-344 | prose | The run might have started with a mode for that run only, for example from Run now with different settings, from a repair, or with performance_target in a run now request. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Why did a run use a different mode than its job?]] |
| s17 | › Why does a job use standard mode when I didn't choose it? | L345-348 | prose | Until September 2025, standard mode was the default for new serverless jobs and pipeline schedules that you created in the UI. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Why does a job use standard mode when I didn't choose it?]] |
| s18 | › Why does my job take longer than 6 minutes to start in standard mode? | L349-352 | prose | Startup time in standard mode depends on compute availability and varies from run to run. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Why does my job take longer than 6 minutes to start in standard mode?]] |
| s19 | › Can I use standard mode for jobs that an external tool triggers? | L353-356 | prose | Yes. Set the mode on the job, and have the tool trigger the job with run now. | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Can I use standard mode for jobs that an external tool triggers?]] |
| s20 | Additional resources | L357-364 | list | Run your Lakeflow Jobs with serverless compute for workflows; Configure a serverless pipeline; Best practices for serverless compute; Monitor the cost of serverless compute; Lakeflow Jobs pricing | [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Additional resources]] |
