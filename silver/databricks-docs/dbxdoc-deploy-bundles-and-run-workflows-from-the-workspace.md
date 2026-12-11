---
doc_id: dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace
title: "Deploy bundles and run workflows from the workspace"
bronze: "bronze/databricks-docs-de-associate/Deploy bundles and run workflows from the workspace.md"
bronze_sha1: a02501d411b7
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/workspace-deploy
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Deploy bundles and run workflows from the workspace

Trang tài liệu chính thức Databricks (AWS). Learn how to deploy and run Declarative Automation Bundles from the workspace. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Deploy bundle: jobs, pipelines, asset qua các môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | Assets that are part of your Declarative Automation Bundles can be created and modified from a local development environment or the workspace, but in order for the changes to be synchronized with the corresponding… | [[dbx-deploy-bundles-and-run-workflows-from-the-workspace#Giới thiệu]] |
| s1 | Deploy a bundle | L19-36 | prose, list, callout, image | To deploy a bundle from the workspace: Navigate to the bundle in the workspace and click a bundle configuration YAML file, such as databricks.yml. | [[dbx-deploy-bundles-and-run-workflows-from-the-workspace#Deploy a bundle]] |
| s2 | › Edit and deploy dashboards | L37-57 | prose, list, callout, image | Dashboards in a bundle can be edited, but to publish changes you must re-deploy the bundle. | [[dbx-deploy-bundles-and-run-workflows-from-the-workspace#Edit and deploy dashboards]] |
| s3 | › Source-linked deployments | L58-77 | prose, callout, code:yaml | By default, when you deploy a bundle to a development target through the workspace, resources created during deployment reference source files in the workspace instead of their workspace copies. Contains code yaml. | [[dbx-deploy-bundles-and-run-workflows-from-the-workspace#Source-linked deployments]] |
| s4 | Run a workflow in a bundle | L78-90 | prose, list, image | You can trigger a run of a resource defined in a bundle after the bundle has been successfully deployed: Navigate to the bundle in the workspace and click a bundle configuration YAML file, such as databricks.yml. | [[dbx-deploy-bundles-and-run-workflows-from-the-workspace#Run a workflow in a bundle]] |
| s5 | Collaborate, review, and deploy to production | L91-101 | prose, callout | Declarative Automation Bundles in the workspace allows you to customize permissions to modify, deploy, and run the bundle for easy collaboration and troubleshooting. | [[dbx-deploy-bundles-and-run-workflows-from-the-workspace#Collaborate, review, and deploy to production]] |
