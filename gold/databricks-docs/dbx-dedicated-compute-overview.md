---
topic: databricks-docs
sources: [dbxdoc-dedicated-compute-overview#s0-s5]
updated: 2026-11-30
---

# Dedicated compute overview

Trang tài liệu chính thức Databricks (AWS): Learn about dedicated compute access mode for enhanced security and fine-grained access control. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-dedicated-compute-overview#s0]

This page provides an overview of dedicated compute access mode.

## What is dedicated compute?   ^[dbxdoc-dedicated-compute-overview#s1]

Dedicated compute is compute configured with dedicated access mode. This means the compute resource can only be used by the single user or group assigned to it. For information on configuring access modes, see [Access modes](https://docs.databricks.com/aws/en/compute/configure#access-mode).

### Access mode selection   ^[dbxdoc-dedicated-compute-overview#s2]

Access mode is configured when creating an all-purpose or job compute resource. The access mode setting is under the **Advanced** section in the compute UI and represented by `data_security_mode` in the API.

By default in the UI, access mode is set to **Auto**, which means the access mode is automatically chosen for you based on your selected Databricks Runtime. Auto defaults to **Standard** unless a machine learning runtime, a GPU instance type, or a Databricks Runtime lower than 14.3 is selected, in which case **Dedicated** is used.

## When to use dedicated compute   ^[dbxdoc-dedicated-compute-overview#s3]

Choose dedicated compute for workloads that require:

- **RDD APIs**: Workloads that need direct access to Spark's RDD (Resilient Distributed Dataset) APIs
- **GPU instances**: Workloads that require access to GPU resources
- **R language support**: Data science workloads that require R programming capabilities
- **Privileged machine access**: Applications requiring access to lower-level system resources

For most other workloads, including general data engineering, SQL analytics, and collaborative data science, use standard compute for better cost efficiency and simplified management. See [Standard compute overview](https://docs.databricks.com/aws/en/compute/standard-overview).

### User and group assignment   ^[dbxdoc-dedicated-compute-overview#s4]

- Single user: Assign compute to one specific user for exclusive access.
- Group access: Assign compute to a *single* group for shared access within the group (Public Preview). See [Dedicated compute group access](https://docs.databricks.com/aws/en/compute/group-access).

Only workspace admins can assign dedicated compute to another user. Non-admin users can assign dedicated compute only to themselves or to a group. This rule applies whenever you create or edit compute. For example, you can't edit dedicated compute that is assigned to another user, even if you have CAN MANAGE permission on it. A request that violates this rule returns a `PERMISSION_DENIED` error.

For job compute, Databricks checks the rule when you create or edit the job, not when the job runs. Existing jobs that assign compute to another user continue to run until someone edits them.

## Limitations and considerations   ^[dbxdoc-dedicated-compute-overview#s5]

- Fine-grain access control functionality requires Databricks Runtime 15.4 LTS or above and serverless compute enablement. See [Dedicated compute requirements and limitations](https://docs.databricks.com/aws/en/compute/dedicated-limitations).

## Liên kết
- [[#What is dedicated compute?]] **DETAILS** → [[#Access mode selection]] — mục con *Access mode selection*
- [[#When to use dedicated compute]] **DETAILS** → [[#User and group assignment]] — mục con *User and group assignment*

## Liên quan
- [[dbx-standard-compute-overview]] — trang gốc có link tới trang *Standard compute overview*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-dedicated-compute-overview]] (silver) — https://docs.databricks.com/aws/en/compute/dedicated-overview
