---
topic: databricks-docs
sources: [dbxdoc-configure-compute-for-jobs#s0-s6]
updated: 2026-11-30
---

# Configure compute for jobs

Trang tài liệu chính thức Databricks (AWS): Configure compute for Lakeflow Jobs: choose serverless or classic compute per task, share compute across tasks, and review or swap job compute. Bài giữ nguyên nội dung gốc (tiếng Anh) của 7 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-configure-compute-for-jobs#s0]

Configure serverless or classic compute for the tasks in a Lakeflow Job, and choose the right type for each task.

> [!important]
> Limitations for serverless compute for jobs include the following:
> 
> - **Continuous** scheduling is supported only with bounded Structured Streaming triggers such as `Trigger.AvailableNow`. See [Run jobs continuously](https://docs.databricks.com/aws/en/jobs/continuous).
> - No support for default or time-based interval triggers in Structured Streaming.
> 
> For more limitations, see [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations).

Each job can have one or more tasks. You define compute resources for each task. Multiple tasks defined for the same job can use the same compute resource.

![[bronze/attachments/9839a05ba3f46527798adeb7f87f13fa_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-compute1-e5c4665d4e68725202a89ff00429ebb2.png)

## Recommended compute for each task   ^[dbxdoc-configure-compute-for-jobs#s1]

The following table indicates the recommended and supported compute types for each task type.

> [!note]
> Serverless compute for jobs has limitations and does not support all workloads. See [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations).

| Task | Recommended compute | Supported compute |
| --- | --- | --- |
| Notebooks | Serverless jobs | Serverless jobs, classic jobs, classic all-purpose |
| Python script | Serverless jobs | Serverless jobs, classic jobs, classic all-purpose |
| Python wheel | Serverless jobs | Serverless jobs, classic jobs, classic all-purpose |
| SQL | Serverless SQL warehouse | Serverless SQL warehouse, pro SQL warehouse |
| Lakeflow pipelines | Serverless pipeline | Serverless pipeline, classic pipeline |
| dbt | Serverless SQL warehouse | Serverless SQL warehouse, pro SQL warehouse |
| dbt CLI commands | Serverless jobs | Serverless jobs, classic jobs, classic all-purpose |
| JAR | Serverless jobs | Serverless jobs, classic jobs, classic all-purpose |
| Spark Submit | Classic jobs | Classic jobs |

Pricing for Lakeflow Jobs is tied to the compute used to run tasks. For more details, see [Databricks pricing](https://www.databricks.com/product/pricing).

## Configure compute for jobs   ^[dbxdoc-configure-compute-for-jobs#s2]

Classic jobs compute is configured directly from the Lakeflow Jobs UI, and these configurations are part of the job definition. All other available compute types store their configurations with other workspace assets. The following table has more details:

| Compute type | Details |
| --- | --- |
| Classic jobs compute | You configure compute for classic jobs using the same UI and settings available for all-purpose compute. See [Compute configuration reference](https://docs.databricks.com/aws/en/compute/configure). |
| Serverless compute for jobs | If your workspace is enabled for Unity Catalog and serverless compute for jobs, serverless compute is the default for all tasks that support it. Databricks manages compute settings for serverless compute. See [Run your Lakeflow Jobs with serverless compute for workflows](https://docs.databricks.com/aws/en/jobs/run-serverless-jobs). |
| SQL warehouses | Serverless and pro SQL warehouses are configured by workspace admins or users with unrestricted cluster creation privileges. You configure tasks to run against existing SQL warehouses. See [Connect to a SQL warehouse](https://docs.databricks.com/aws/en/compute/sql-warehouse/). |
| Lakeflow pipelines compute | You configure compute settings for Lakeflow pipelines during pipeline configuration. See [Configure classic compute for pipelines](https://docs.databricks.com/aws/en/ldp/configure-compute). Databricks manages compute resources for serverless Lakeflow pipelines. See [Configure a serverless pipeline](https://docs.databricks.com/aws/en/ldp/serverless). |
| All-purpose compute | You can optionally configure tasks using classic all-purpose compute. Databricks does not recommend this configuration for production jobs. See [Compute configuration reference](https://docs.databricks.com/aws/en/compute/configure) and [Limited exceptions](https://docs.databricks.com/aws/en/jobs/run-classic-jobs#all-purpose). |

For scheduled batch jobs with supported serverless tasks, evaluate standard mode for lower cost when representative runs meet your completion and data freshness requirements. Use performance-optimized mode for fast feedback or when standard mode cannot meet your timing requirements. See [Choose a mode for your workload](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#choose).

For supported tasks that run on a classic compute resource that uses the **Environments** dependency mode, manage dependencies with job environment specifications instead of the **Dependent libraries** task setting. See [Use environments in a job](https://docs.databricks.com/aws/en/compute/environments-mode#use-in-job).

## Share compute across tasks   ^[dbxdoc-configure-compute-for-jobs#s3]

Configure tasks to use the same jobs compute resources to optimize resource usage with jobs that orchestrate multiple tasks. Sharing compute across tasks can reduce latency associated with start-up times.

You can use a single job compute resource to run all tasks that are part of the job or multiple job resources optimized for specific workloads. Any job compute configured as part of a job is available for all other tasks in the job.

The following table highlights differences between job compute configured for a single task and job compute shared between tasks:

|  | Single task | Shared across tasks |
| --- | --- | --- |
| **Start** | When the task run begins. | When the first task run configured to use the compute resource begins. |
| **Terminate** | After the task runs. | After the final task configured to use the compute resource runs. |
| **Idle compute** | Not applicable. | Compute remains on and idle while tasks not using the compute resource run. |

A shared job cluster is scoped to a single job run and cannot be used by other jobs or runs of the same job.

Libraries cannot be declared in a shared job cluster configuration. Add dependencies to the **Dependent libraries** task setting for compute that uses **Cluster libraries** mode, or to a job environment specification for a classic compute resource that uses the **Environments** dependency mode.

### Shared driver state across tasks   ^[dbxdoc-configure-compute-for-jobs#s4]

When multiple tasks share a jobs compute resource, the tasks run on the same driver JVM. Class state and singletons persist across tasks for the duration of the job run. For most workloads this is transparent, but be aware of the following implications:

- **Scala singletons and companion objects are shared across tasks.** Mutable state in a Scala companion object persists between tasks that run on the same shared cluster. If parallel tasks read from or write to the same companion-object variable, one task's value can overwrite another's. For a working example, see the Knowledge Base article [Multi-task workflows using incorrect parameter values](https://kb.databricks.com/en_US/jobs/multi-task-workflows-using-incorrect-parameter-values).
- **Libraries loaded by one task remain available to subsequent tasks** for the duration of the job run.

If your code requires task-level isolation, use one of the following approaches:

- Configure each task to use a separate jobs compute resource.
- Add explicit task dependencies so the tasks run sequentially rather than in parallel.
- Refactor the code to avoid relying on singleton or shared mutable state. For example, pass parameters explicitly to each function instead of reading them from a companion object.

## Review, configure, and swap jobs compute   ^[dbxdoc-configure-compute-for-jobs#s5]

The **Compute** section in the **Job details** pane lists all compute configured for tasks in the current job.

Tasks configured to use a compute resource are highlighted in the task graph when you hover over the compute specification.

Use the **Swap** button to change the compute for all tasks associated with a compute resource.

When you switch supported tasks to serverless compute, also choose the job's [performance mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#job). New serverless jobs default to performance-optimized mode. To use standard mode, turn off **Performance optimized** in the **Job details** pane.

Classic jobs compute resources have a **Configure** option. Other compute resources give you options to view and modify compute configuration details.

## Additional resources   ^[dbxdoc-configure-compute-for-jobs#s6]

For additional details on configuring Databricks classic jobs, see [Configure classic compute for Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/run-classic-jobs).

## Liên kết
- [[#Share compute across tasks]] **DETAILS** → [[#Shared driver state across tasks]] — mục con *Shared driver state across tasks*

## Liên quan
- [[dbx-run-jobs-continuously]] — trang gốc có link tới trang *Run jobs continuously*
- [[dbx-serverless-compute-limitations]] — trang gốc có link tới trang *Serverless compute limitations*
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines]] — trang gốc có link tới trang *Choose a performance mode for serverless jobs and pipelines*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-configure-compute-for-jobs]] (silver) — https://docs.databricks.com/aws/en/jobs/compute
