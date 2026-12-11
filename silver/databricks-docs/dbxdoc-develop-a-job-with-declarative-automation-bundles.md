---
doc_id: dbxdoc-develop-a-job-with-declarative-automation-bundles
title: "Develop a job with Declarative Automation Bundles"
bronze: "bronze/databricks-docs-de-associate/Develop a job with Declarative Automation Bundles.md"
bronze_sha1: d026304ff70b
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/jobs-tutorial
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Develop a job with Declarative Automation Bundles

Trang tài liệu chính thức Databricks (AWS). Complete a hands-on tutorial that demonstrates how to use Declarative Automation Bundles to work with jobs in Databricks. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Deploy bundle: jobs, pipelines, asset qua các môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, callout | Declarative Automation Bundles (formerly known as Databricks Asset Bundles), contain the artifacts you want to deploy and the settings for Databricks resources such as jobs that you want to run, and enable you to… | [[dbx-develop-a-job-with-declarative-automation-bundles#Giới thiệu]] |
| s1 | Requirements | L22-28 | list | Databricks CLI version 0.218.0 or above. | [[dbx-develop-a-job-with-declarative-automation-bundles#Requirements]] |
| s2 | Step 1: Set up authentication | L29-49 | prose, list, callout, code:bash | First, set up authentication between the Databricks CLI on your development machine and your Databricks workspace. Contains code bash. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 1: Set up authentication]] |
| s3 | Step 2: Initialize the bundle | L50-67 | prose, list, code:bash | Initialize a bundle using the default Python bundle project template. Contains code bash. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 2: Initialize the bundle]] |
| s4 | Step 3: Explore the bundle | L68-81 | prose, list, callout | To view the files that the template generated, switch to the root directory of your newly created bundle. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 3: Explore the bundle]] |
| s5 | Step 4: Validate the bundle configuration | L82-91 | prose, list, code:bash | Now check whether the bundle configuration is valid. Contains code bash. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 4: Validate the bundle configuration]] |
| s6 | Step 5: Deploy the bundle to the remote workspace | L92-110 | prose, list, code:bash | Next, deploy the job to your remote Databricks workspace and verify the job within your workspace. Contains code bash. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 5: Deploy the bundle to the remote workspace]] |
| s7 | Step 6: Run the deployed job | L111-123 | prose, list, code:bash | Now trigger a run of the job in your workspace from the command line. Contains code bash. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 6: Run the deployed job]] |
| s8 | Step 7: Run tests | L124-131 | prose, code:text | Finally, use pytest to run tests locally: Contains code text. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 7: Run tests]] |
| s9 | Step 8: Clean up | L132-142 | prose, list, code:bash | In this step, you delete the deployed notebook and the job from your workspace. Contains code bash. | [[dbx-develop-a-job-with-declarative-automation-bundles#Step 8: Clean up]] |
