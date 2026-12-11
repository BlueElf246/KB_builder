---
doc_id: dbxdoc-configure-auto-loader-streams-in-directory-listing-mode
title: "Configure Auto Loader streams in directory listing mode"
bronze: "bronze/databricks-docs-de-associate/Configure Auto Loader streams in directory listing mode.md"
bronze_sha1: db161ed4b5a8
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/directory-listing-mode
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure Auto Loader streams in directory listing mode

Trang tài liệu chính thức Databricks (AWS). Learn about features and optimizations when using Auto Loader in directory listing mode. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, callout | This page describes how to configure Auto Loader streams to use directory listing mode to incrementally discover and ingest cloud data. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Giới thiệu]] |
| s1 | How does directory listing mode work? | L22-37 | prose, table | Databricks has optimized directory listing mode for Auto Loader to discover files in cloud storage more efficiently than other Apache Spark options. Contains table columns Results returned per call, Object storage. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#How does directory listing mode work?]] |
| s2 | Incremental Listing (deprecated) | L38-51 | prose, callout | Incremental listing is deprecated. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Incremental Listing (deprecated)]] |
| s3 | Lexical ordering of files | L52-57 | prose | For files to be lexically ordered, new files that are uploaded need to have a prefix that is lexicographically greater than existing files. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Lexical ordering of files]] |
| s4 | › Versioned files | L58-76 | prose, code:text×2 | Delta Lake makes commits to table transaction logs in a lexical order. Contains code text×2. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Versioned files]] |
| s5 | › Date partitioned files | L77-101 | prose, list, code:text | Files can be uploaded in a date partitioned format. Contains code text. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Date partitioned files]] |
| s6 | Change source path for Auto Loader | L102-110 | prose, callout | In Databricks Runtime 11.3 LTS and above, you can change the directory input path for Auto Loader configured with directory listing mode without having to choose a new checkpoint directory. | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Change source path for Auto Loader]] |
| s7 | Additional resources | L111-115 | list | What is Auto Loader? Configure Auto Loader streams in file notification mode | [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Additional resources]] |
