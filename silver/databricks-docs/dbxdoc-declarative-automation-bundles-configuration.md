---
doc_id: dbxdoc-declarative-automation-bundles-configuration
title: "Declarative Automation Bundles configuration"
bronze: "bronze/databricks-docs-de-associate/Declarative Automation Bundles configuration.md"
bronze_sha1: 5fbefbb5d55a
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/settings
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Declarative Automation Bundles configuration

Trang tài liệu chính thức Databricks (AWS). Learn about Declarative Automation Bundles configuration file syntax. Bundles enable programmatic management of Databricks workflows. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Variables và overrides của Declarative Automation Bundles theo môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | This article describes the syntax for bundle configuration files, which define Declarative Automation Bundles (formerly known as Databricks Asset Bundles). | [[dbx-declarative-automation-bundles-configuration#Giới thiệu]] |
| s1 | databricks.yml | L19-38 | prose, callout, code:yaml | A bundle must contain one (and only one) configuration file named databricks.yml at the root of the bundle project folder. Contains code yaml. | [[dbx-declarative-automation-bundles-configuration#databricks.yml]] |
| s2 | › Specification | L39-214 | prose, code:yaml | The following YAML specification provides top-level configuration keys for Declarative Automation Bundles. Contains code yaml. | [[dbx-declarative-automation-bundles-configuration#Specification]] |
| s3 | Examples | L215-345 | prose, callout, code:yaml×5, code:bash×2 | This section contains some basic examples to help you understand how bundles work and how to structure the configuration. Contains code yaml×5, bash×2. | [[dbx-declarative-automation-bundles-configuration#Examples]] |
| s4 | Additional resources | L346-352 | list | Configuration reference; Declarative Automation Bundles resources; Bundle configuration examples; Develop Declarative Automation Bundles | [[dbx-declarative-automation-bundles-configuration#Additional resources]] |
