---
topic: databricks-docs
sources: [dbxdoc-sql-task-for-jobs#s0-s10]
updated: 2026-11-30
---

# SQL task for jobs

Trang tài liệu chính thức Databricks (AWS): Configure a SQL task in a Lakeflow Job to run a Databricks SQL query, alert, or SQL file on a serverless or pro SQL warehouse. Bài giữ nguyên nội dung gốc (tiếng Anh) của 11 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-sql-task-for-jobs#s0]

Use the SQL task type to configure a SQL query, alert, or SQL file.

The **SQL** task requires Databricks SQL and a [serverless or pro SQL warehouse](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types).

## Requirements   ^[dbxdoc-sql-task-for-jobs#s1]

- You must have your SQL asset in a location accessible by the user configuring the job.

## Configure a SQL task   ^[dbxdoc-sql-task-for-jobs#s2]

> [!note]
> The jobs UI displays options dynamically based on other configured settings.

To begin the flow to configure a `SQL` task:

1. Navigate to the **Tasks** tab in the Jobs UI.
2. In the **Type** drop-down menu, select `SQL`.

## Configure the SQL task type   ^[dbxdoc-sql-task-for-jobs#s3]

In the **SQL task** drop-down menu, select a SQL task type using one of the following options.

### Query   ^[dbxdoc-sql-task-for-jobs#s4]

Select a **SQL query** to run against the specified **SQL warehouse**.

### Alert   ^[dbxdoc-sql-task-for-jobs#s5]

Select a **SQL alert** to evaluate using the specified **SQL warehouse**.

(Optional) Add **Subscribers** to notify with the results of the alert.

### File   ^[dbxdoc-sql-task-for-jobs#s6]

Use **File** to run a `.sql` file using the specified **SQL warehouse**.

The file can contain multiple SQL statements separated by semicolons (`;`).

You must configure a **Source** for the SQL file using one of the following options.

#### Workspace   ^[dbxdoc-sql-task-for-jobs#s7]

Use **Workspace** to configure a SQL file stored as a workspace file.

1. Click the **Path** field. The **Select SQL file** dialog appears.
2. Browse to the SQL file, click to highlight the file, and click **Confirm**.

> [!note]
> You can use this option to configure a task for a SQL file stored in a Databricks Git folder. Databricks recommends using the **Git provider** option with a remote Git repository to version assets scheduled with jobs.

#### Git provider   ^[dbxdoc-sql-task-for-jobs#s8]

Use **Git provider** to configure a SQL file stored in a remote Git repository.

The options displayed by the UI depend on whether or not you have already configured a Git provider elsewhere. Only one remote Git repository can be used for all tasks in a job. See [Use Git with Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/git).

The **Path** field appears after you have configured a git reference.

Enter the relative path for your SQL file, such as `etl/bronze/ingest.sql`.

> [!important]
> When you enter the relative path, don't begin with `/` or `./`. For example, if the absolute path for the SQL file you want to access is `/etl/bronze/ingest.sql`, enter `etl/bronze/ingest.sql` in the **Path** field.

## Finalize job configuration   ^[dbxdoc-sql-task-for-jobs#s9]

1. (Optional) Configure **Parameters** as key-value pairs referenced in the configured SQL asset. To pass parameters to an alert, use the [SQL alert task](https://docs.databricks.com/aws/en/jobs/tasks/alert#parameters) instead. See [Configure task parameters](https://docs.databricks.com/aws/en/jobs/task-parameters).
2. (Optional) To configure retries, run-duration or streaming-backlog thresholds, or notifications, see [Advanced task settings](https://docs.databricks.com/aws/en/jobs/configure-task#advanced).
3. Click **Save task**.

To edit, clone, disable, or delete this task, see [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task).

## Additional resources   ^[dbxdoc-sql-task-for-jobs#s10]

- [SQL task](https://docs.databricks.com/aws/en/dev-tools/bundles/job-task-types#sql-task): Define a SQL task as code with Declarative Automation Bundles.
- [Configure task parameters](https://docs.databricks.com/aws/en/jobs/task-parameters): Pass parameters to the SQL asset.
- [SQL warehouse types](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types): Choose a SQL warehouse type.

## Liên kết
- [[#Configure the SQL task type]] **DETAILS** → [[#Query]] — mục con *Query*
- [[#Configure the SQL task type]] **DETAILS** → [[#Alert]] — mục con *Alert*
- [[#Configure the SQL task type]] **DETAILS** → [[#File]] — mục con *File*
- [[#File]] **DETAILS** → [[#Workspace]] — mục con *Workspace*
- [[#File]] **DETAILS** → [[#Git provider]] — mục con *Git provider*

## Liên quan
- [[dbx-sql-warehouse-types]] — trang gốc có link tới trang *SQL warehouse types*
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit tasks in Lakeflow Jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-sql-task-for-jobs]] (silver) — https://docs.databricks.com/aws/en/jobs/tasks/sql
