---
doc_id: dbxdoc-cicd-on-databricks
title: "CI/CD on Databricks"
bronze: "bronze/databricks-docs-de-associate/CICD on Databricks.md"
bronze_sha1: 57ab2528ec5e
source_url: https://docs.databricks.com/aws/en/dev-tools/ci-cd
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# CI/CD on Databricks

Trang tài liệu chính thức Databricks (AWS). Learn how to use continuous integration and continuous delivery (CI/CD) systems with Databricks. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Databricks CLI: validate, deploy, quản lý bundle trong CI/CD" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-22 | prose, list | Continuous integration and continuous delivery (CI/CD) refers to the process of developing and delivering software in short, frequent cycles through the use of automation pipelines. | [[dbx-cicd-on-databricks#Giới thiệu]] |
| s1 | High-level flow | L23-46 | prose, list | A common flow for a Databricks CI/CD pipeline is: Version: Store your Databricks code and notebooks in a version control system like Git. | [[dbx-cicd-on-databricks#High-level flow]] |
| s2 | Available tools | L47-62 | prose, table | The following tools support CI/CD core principles: version all files and unify asset management, define infrastructure as code, isolate environments, automate testing, and monitor and automate rollbacks. Contains table columns Area, Use these tools when you want to…. | [[dbx-cicd-on-databricks#Available tools]] |
| s3 | › Declarative Automation Bundles | L63-70 | prose | Declarative Automation Bundles are the recommended approach to CI/CD on Databricks. | [[dbx-cicd-on-databricks#Declarative Automation Bundles]] |
| s4 | Other tools for source control | L71-79 | prose, list | As an alternative to applying full CI/CD with Declarative Automation Bundles, Databricks offers options to only source-control and deploy code files and notebooks. | [[dbx-cicd-on-databricks#Other tools for source control]] |
