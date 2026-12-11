---
doc_id: dbxdoc-develop-pipelines-with-declarative-automation-bundles
title: "Develop pipelines with Declarative Automation Bundles"
bronze: "bronze/databricks-docs-de-associate/Develop pipelines with Declarative Automation Bundles.md"
bronze_sha1: 687831f976a0
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/pipelines-tutorial
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Develop pipelines with Declarative Automation Bundles

Trang tài liệu chính thức Databricks (AWS). Complete a hands-on tutorial that demonstrates how to use Declarative Automation Bundles to work with Lakeflow pipelines. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Deploy bundle: jobs, pipelines, asset qua các môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | Declarative Automation Bundles (formerly known as Databricks Asset Bundles) enable you to programmatically validate, deploy, and run Databricks resources such as Lakeflow pipelines. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Giới thiệu]] |
| s1 | Requirements | L20-26 | list | Databricks CLI version 0.283.0 or above. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Requirements]] |
| s2 | › (Optional) Install a Python module to support local pipeline development | L27-32 | prose | Databricks provides a Python module to assist your local development of Lakeflow pipelines code by providing syntax checking, autocomplete, and data type checking as you write code in your IDE. | [[dbx-develop-pipelines-with-declarative-automation-bundles#(Optional) Install a Python module to support local pipeline development]] |
| s3 | Step 1: Set up authentication | L33-53 | prose, list, callout, code:bash | First, set up authentication between the Databricks CLI on your development machine and your Databricks workspace. Contains code bash. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 1: Set up authentication]] |
| s4 | Step 2: Create the bundle | L54-67 | prose, list, code:bash | Initialize a bundle with a pipeline: Use your terminal or command prompt to switch to a directory on your local development machine that will contain the template's generated bundle. Contains code bash. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 2: Create the bundle]] |
| s5 | Step 3: Explore the bundle | L68-102 | prose, list, callout, code:text, code:bash | To view the files that the template generated, switch to the root directory of your newly created bundle. Contains code text, bash. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 3: Explore the bundle]] |
| s6 | Step 4: Validate the bundle configuration | L103-112 | prose, list, code:bash | Now check whether the bundle configuration is valid. Contains code bash. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 4: Validate the bundle configuration]] |
| s7 | Step 5: Deploy the pipeline to the remote workspace | L113-136 | prose, list, callout, code:bash×2 | Next, deploy the bundle to your remote Databricks workspace and verify the pipeline in your workspace. Contains code bash×2. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 5: Deploy the pipeline to the remote workspace]] |
| s8 | Step 6: Run the deployed pipeline | L137-149 | prose, list, code:bash | Now trigger a run of the pipeline in your workspace from the command line. Contains code bash. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 6: Run the deployed pipeline]] |
| s9 | Step 7: Output history and event logs | L150-176 | prose, code:bash×2, code:output | The information provided by the pipelines history and pipelines logs commands can help diagnose failures. Contains code bash×2, output. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 7: Output history and event logs]] |
| s10 | Step 8: Clean up | L177-187 | prose, list, code:bash | In this step, you delete the deployed bundle and the pipeline from your workspace. Contains code bash. | [[dbx-develop-pipelines-with-declarative-automation-bundles#Step 8: Clean up]] |
