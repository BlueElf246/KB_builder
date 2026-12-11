---
doc_id: dbxdoc-github-actions
title: "GitHub Actions"
bronze: "bronze/databricks-docs-de-associate/GitHub Actions.md"
bronze_sha1: 8309b15438cb
source_url: https://docs.databricks.com/aws/en/dev-tools/ci-cd/github
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# GitHub Actions

Trang tài liệu chính thức Databricks (AWS). Learn how to use GitHub Actions developed for Databricks in your CI/CD workflows. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Databricks CLI: validate, deploy, quản lý bundle trong CI/CD" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, list, callout | This feature is in Public Preview. | [[dbx-github-actions#Giới thiệu]] |
| s1 | Databricks GitHub Actions | L24-37 | prose, table, callout | Databricks has developed the following GitHub Actions for your CI/CD workflows on GitHub. Contains table columns GitHub Action, Description. | [[dbx-github-actions#Databricks GitHub Actions]] |
| s2 | Run a CI/CD workflow that updates a Git folder | L38-41 | prose | The following example GitHub Actions YAML file updates a workspace Git folder when a remote branch updates. | [[dbx-github-actions#Run a CI/CD workflow that updates a Git folder]] |
| s3 | › Requirements | L42-50 | prose, callout | This example uses workload identity federation for GitHub Actions for enhanced security, and requires that you have added a service principal in your account with a GitHub Actions federation policy. | [[dbx-github-actions#Requirements]] |
| s4 | › Create the Action | L51-88 | prose, code:yaml | Now add a file .github/workflows/sync_git_folder.yml to your repository with the following YAML: Contains code yaml. | [[dbx-github-actions#Create the Action]] |
| s5 | Run a CI/CD workflow with a bundle that runs a pipeline update | L89-92 | prose | The following example GitHub Actions YAML file triggers a test deployment that validates, deploys, and runs the specified job in the bundle within a pre-production target named dev as defined within a bundle… | [[dbx-github-actions#Run a CI/CD workflow with a bundle that runs a pipeline update]] |
| s6 | › Requirements | L93-171 | prose, list, callout, code:yaml | This example requires that there is: The DATABRICKS_BUNDLE_TARGET environment variable, which the Databricks CLI uses as the bundle target when you don't pass -t. Contains code yaml. | [[dbx-github-actions#Requirements (2)]] |
| s7 | › Create the Action | L172-307 | prose, code:yaml×2 | Now add a file .github/workflows/pipeline_update.yml to your repository with the following YAML: You may also want to trigger production deployments. Contains code yaml×2. | [[dbx-github-actions#Create the Action (2)]] |
| s8 | Run a CI/CD workflow that builds a JAR and deploys a bundle | L308-311 | prose | If you have a Java-based ecosystem, your GitHub Action needs to build and upload a JAR before deploying the bundle. | [[dbx-github-actions#Run a CI/CD workflow that builds a JAR and deploys a bundle]] |
| s9 | › Requirements | L312-319 | prose, list | This example requires that there is: A bundle configuration file at the root of the repository, which is explicitly declared through the GitHub Actions YAML file's setting working-directory: . | [[dbx-github-actions#Requirements (3)]] |
| s10 | › Create the Action | L320-402 | prose, code:yaml | Now add a file .github/workflows/build_jar.yml to your repository with the following YAML: Contains code yaml. | [[dbx-github-actions#Create the Action (3)]] |
| s11 | Additional resources | L403-408 | list | QuickStart for GitHub Actions; Understanding GitHub Actions; Workflow syntax for GitHub Actions | [[dbx-github-actions#Additional resources]] |
