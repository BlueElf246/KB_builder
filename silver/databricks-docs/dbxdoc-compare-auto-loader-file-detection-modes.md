---
doc_id: dbxdoc-compare-auto-loader-file-detection-modes
title: "Compare Auto Loader file detection modes"
bronze: "bronze/databricks-docs-de-associate/Compare Auto Loader file detection modes.md"
bronze_sha1: b2f8e0e4f860
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-detection-modes
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Compare Auto Loader file detection modes

Trang tài liệu chính thức Databricks (AWS). Compare directory listing and file notification modes for Auto Loader. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | Auto Loader supports two modes for detecting new files: directory listing and file notification. | [[dbx-compare-auto-loader-file-detection-modes#Giới thiệu]] |
| s1 | Directory listing mode | L18-23 | prose | Auto Loader uses directory listing mode by default. | [[dbx-compare-auto-loader-file-detection-modes#Directory listing mode]] |
| s2 | File notification mode (recommended) | L24-29 | prose | File notification mode leverages file notification and queue services in your cloud infrastructure account. | [[dbx-compare-auto-loader-file-detection-modes#File notification mode (recommended)]] |
| s3 | Cloud storage supported by modes | L30-44 | prose, table | This table lists supported compute for each file detection mode, by cloud storage provider. Contains table columns Cloud storage, Directory listing, File notifications without file events, File notifications with file events. | [[dbx-compare-auto-loader-file-detection-modes#Cloud storage supported by modes]] |
