---
doc_id: dbxdoc-substitutions-and-variables-in-declarative-automation-bundles
title: "Substitutions and variables in Declarative Automation Bundles"
bronze: "bronze/databricks-docs-de-associate/Substitutions and variables in Declarative Automation Bundles.md"
bronze_sha1: a57c83293ce5
source_url: https://docs.databricks.com/aws/en/dev-tools/bundles/variables
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Substitutions and variables in Declarative Automation Bundles

Trang tài liệu chính thức Databricks (AWS). Learn about substitutions and how to define custom variables in Declarative Automation Bundles Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Variables và overrides của Declarative Automation Bundles theo môi trường" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | Declarative Automation Bundles (formerly known as Databricks Asset Bundles) supports substitutions and custom variables, which make your bundle configuration files more modular and reusable. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Giới thiệu]] |
| s1 | Substitutions | L18-72 | prose, list, callout, code:yaml×2 | You can use substitutions to retrieve values of settings that may change based on the context of the bundle deployment and run. Contains code yaml×2. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Substitutions]] |
| s2 | Custom variables | L73-90 | prose, code:yaml | You can define both simple and complex custom variables in your bundle to enable dynamic retrieval of values needed for many scenarios. Contains code yaml. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Custom variables]] |
| s3 | › Reference a variable | L91-106 | prose, code:yaml | To reference a custom variable within your bundle configuration, use the variable substitution ${var.<variable_name>}. Contains code yaml. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Reference a variable]] |
| s4 | › Set a variable's value | L107-171 | prose, list, callout, code:bash×5, code:yaml×2, code:json×2 | If you have not set a default value for a variable, or if you want to temporarily override the default value for a variable, provide the variable's new temporary value using one of the following approaches. Contains code bash×5, yaml×2, json×2. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Set a variable's value]] |
| s5 | › › Precedence order | L172-181 | prose, list | The Databricks CLI looks for values for variables in the following order, stopping when it finds a value for a variable: Within any --var options specified as part of the bundle command. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Precedence order]] |
| s6 | › Define a complex variable | L182-226 | prose, callout, code:yaml, code:json | A custom variable is assumed to be of type string unless you define it as a complex variable. Contains code yaml, json. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Define a complex variable]] |
| s7 | › Retrieve an object's ID value | L227-260 | prose, callout, code:yaml×2 | For the alert, cluster_policy, cluster, dashboard, instance_pool, job, metastore, notification_destination, pipeline, query, service_principal, and warehouse object types, you can define a lookup for your custom… Contains code yaml×2. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Retrieve an object's ID value]] |
| s8 | Output substitution and variable values | L261-332 | prose, code:bash, code:yaml, code:json | To ensure your substitutions and variables are correctly specified and parsed by Declarative Automation Bundles, run databricks bundle validate. Contains code bash, yaml, json. | [[dbx-substitutions-and-variables-in-declarative-automation-bundles#Output substitution and variable values]] |
