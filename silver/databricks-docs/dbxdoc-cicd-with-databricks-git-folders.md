---
doc_id: dbxdoc-cicd-with-databricks-git-folders
title: "CI/CD with Databricks Git folders"
bronze: "bronze/databricks-docs-de-associate/CICD with Databricks Git folders.md"
bronze_sha1: 81269e3a7aa8
source_url: https://docs.databricks.com/aws/en/repos/ci-cd
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# CI/CD with Databricks Git folders

Trang tài liệu chính thức Databricks (AWS). Learn how to use Databricks Git folders in CI/CD workflows. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Git folders: branch, commit, push, pull request trong workspace UI" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Use Databricks Git folders in your CI/CD flows to keep work in source control and integrate it with your data engineering workflows. | [[dbx-cicd-with-databricks-git-folders#Giới thiệu]] |
| s1 | Usage flows | L15-27 | prose, list | Automation for Git folders centers on initial folder configuration and on the Databricks Repos REST API for automating Git operations from Databricks jobs. | [[dbx-cicd-with-databricks-git-folders#Usage flows]] |
| s2 | Collaborate using Git folders | L28-43 | prose, list, callout | Collaborate with others by pulling and pushing changes from the Databricks UI. | [[dbx-cicd-with-databricks-git-folders#Collaborate using Git folders]] |
| s3 | Choose a CI/CD approach | L44-50 | prose, callout | Databricks recommends Declarative Automation Bundles to package and deploy CI/CD workflows. | [[dbx-cicd-with-databricks-git-folders#Choose a CI/CD approach]] |
| s4 | Create a production Git folder | L51-81 | prose, list, image, code:python | Production Git folders are different from user-level Git folders under /Workspace/Users/. Contains code python. | [[dbx-cicd-with-databricks-git-folders#Create a production Git folder]] |
