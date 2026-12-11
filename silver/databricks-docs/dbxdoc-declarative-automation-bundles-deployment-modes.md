---
doc_id: dbxdoc-declarative-automation-bundles-deployment-modes
title: "Declarative Automation Bundles deployment modes"
bronze: "bronze/databricks-docs-de-associate/Declarative Automation Bundles deployment modes.md"
bronze_sha1: b2de89bab7bc
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Declarative Automation Bundles deployment modes

Trang tài liệu chính thức Databricks (AWS). Learn about the syntax and behaviors for declaring and using deployment modes for Declarative Automation Bundles. Bundles enable programmatic management of Databricks workflows. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Variables và overrides của Declarative Automation Bundles theo môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | This page describes the syntax for Declarative Automation Bundles deployment modes. | [[dbx-declarative-automation-bundles-deployment-modes#Giới thiệu]] |
| s1 | Development mode | L19-37 | prose, list, code:yaml | To deploy your bundle in development mode, add the mode mapping, set to development, to the intended target. Contains code yaml. | [[dbx-declarative-automation-bundles-deployment-modes#Development mode]] |
| s2 | Production mode | L38-64 | prose, list, callout, code:yaml×2 | To deploy your bundle in production mode, add the mode mapping, set to production, to the intended target. Contains code yaml×2. | [[dbx-declarative-automation-bundles-deployment-modes#Production mode]] |
| s3 | Custom presets | L65-88 | prose, callout, code:yaml | Declarative Automation Bundles supports configurable presets for targets, which allows you to customize the behaviors for targets. Contains code yaml. | [[dbx-declarative-automation-bundles-deployment-modes#Custom presets]] |
