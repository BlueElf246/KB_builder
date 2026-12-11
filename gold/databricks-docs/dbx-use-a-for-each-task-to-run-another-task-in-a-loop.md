---
topic: databricks-docs
sources: [dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s0-s10]
updated: 2026-11-30
---

# Use a For each task to run another task in a loop

Trang tài liệu chính thức Databricks (AWS): Run a Lakeflow Job task in a loop with the For each task, passing different parameters to each iteration and running iterations concurrently. Bài giữ nguyên nội dung gốc (tiếng Anh) của 11 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s0]

Use the `For each` task to run a nested task in a loop, passing a different set of [parameters](#parameter-passing) to each iteration of the task.

Adding the `For each` task to a job requires defining two tasks: The `For each` task and a *nested task*. The nested task is the task to run for each iteration of the `For each` task and is one of the standard Lakeflow Jobs task types. You cannot add another `For each` task as the nested task.

For example, you could use the `For each` task to perform a common set of transformations on multiple tables, passing a table name from a list of table names to each iteration of the task.

Iterations of the nested task can run concurrently.

## Add the For each task to a job   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s1]

You can add a `For each` task when you create a job or edit a task in an existing job. To configure a `For each` task:

1. Click **Plus icon.** **Add task**.
2. In the **Type** drop-down menu, select **For each**.
3. Enter a name for the task in the **Task name** field.
4. In the **Inputs** text box, define the values for the `For each` task to iterate on as a JSON formatted array of values. To learn more about passing parameters to the nested task, see [Parameter types for the `For each` task](#parameter-passing).
5. To optionally set the number of iterations that can run in parallel, enter a **Concurrency** value for the task. The default value is 1.
6. To optionally receive notifications for task start, success, or failure, click **Plus icon.** **Add**. See [Add notifications on a job](https://docs.databricks.com/aws/en/jobs/notifications).
7. To complete the configuration of the `For each` task and add a nested task to run for each iteration, click **Add a task to loop over**.
8. Select a task type and configuration options for the nested task. Nested tasks are standard task types and have the same configuration options. See [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task).
9. To reference parameters passed from the `For each` task, click **Parameters**. Use the `{{input}}` reference to set the value to the array value of each iteration or `{{input.<key>}}` to reference individual object fields when you iterate over a list of objects.
	![[bronze/attachments/814217a11fd870133f7d212ed67111d9_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/for-each-add-nested-task-b391980bf2e51681135bf8d832c1c712.png)
10. (Optional) To configure retries, run-duration or streaming-backlog thresholds, or notifications, see [Advanced task settings](https://docs.databricks.com/aws/en/jobs/configure-task#advanced).
11. Click **Save task**.

To edit, clone, disable, or delete this task, see [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task).

## Switch between the For each task and the nested task   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s2]

The `For each` task appears in the Jobs UI as a node with the nested task node inside the `For each` node. To switch between the `For each` task and the nested task, click the respective nodes.

![[bronze/attachments/9fe9613b20daaf61f093f06f484fef72_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/for-each-dag-view-foreach-task-f1c9765d7d4306e01762661531f8c870.png)

![[bronze/attachments/0aabab3a2eb57fa4844da41029a85085_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/for-each-dag-view-nested-task-75102ab7df36c29054fd0de3d4cf8943.png)

## Parameter types for the For each task   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s3]

The `For each` task passes parameters to each iteration of the nested task. The input is an array of objects, and each object is passed to an iteration of the nested task. There are multiple ways to create the inputs that the task uses: JSON formatted arrays, task values, or job parameters.

> [!note]
> Parameters are limited to 5,000 characters in the UI directly, or 48 KB if you use task value references (where the value can be much larger than the size of the string that describes it), or 10,000 characters for the value of job parameters. If your parameters require more than 48 KB, you can pass a lookup to a larger config file. See [Use a lookup table for large parameter arrays](https://docs.databricks.com/aws/en/jobs/tasks/for-each-lookup-example).

### A JSON formatted array of values   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s4]

When you create or edit a task, you can directly define an array of values for the nested task, using the **Inputs** text box. This can be an array of the following data types:

- Key-value pairs
- Strings, numbers, or Boolean types
- Arbitrarily complex JSON objects

For example, if you pass `[{"table": "sales"}, {"table": "orders"}]`, reference the field in the nested task with `{{input.table}}`.

The **Inputs** text box, and therefore JSON passed directly in this box, is limited to 5,000 characters.

### Task value references   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s5]

You can pass task values from a preceding task. To reference passed task values, use the `{{tasks.<task_name>.values.<task_value_name>}}` syntax to set the value in the **Inputs** text box. For example, if a task named `generate_countries_list` that precedes the `For each` task sets the following task value:

`dbutils.jobs.taskValues.set(key = "countries", value = countries_array)`

Then the `For each` task references the task value in the **Inputs** text box using the following syntax:

`{{tasks.generate_countries_list.values.countries}}`.

You can put up to 5,000 characters in the **Inputs** text box, but the values that the references represent are able to be up to 48 KB. To learn more about task values, see [Use task values to pass information between tasks](https://docs.databricks.com/aws/en/jobs/task-values).

### Job parameters   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s6]

You can also use job parameters as input. To reference a job parameter, use the following syntax in the **Inputs** text box: `{{job.parameters.<name>}}`. For example, `{{job.parameters.countries}}`.

You can put up to 5,000 characters in the **Inputs** text box to reference job parameters. The job parameter values are limited to 10,000 characters. To learn more about job parameters, see [Configure job parameters](https://docs.databricks.com/aws/en/jobs/job-parameters).

## Reference a For each task in downstream tasks   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s7]

The `For each` task is the top-level task, and downstream tasks can specify it as a dependency. A downstream task cannot set the nested task as a dependency directly, but it can reference the task values that the nested task set on each iteration, read as a single list ordered by iteration index. See [Read values from a `For each` task's iterations](https://docs.databricks.com/aws/en/jobs/task-values#for-each-outputs).

> [!note]
> A `For each` task fails if the upstream task that provides its input values is disabled. See [Limitations](https://docs.databricks.com/aws/en/jobs/disabled-tasks#limitations).

## Run and monitor a job with a For each task   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s8]

Running a job with a `For each` task is identical to running any other job.

Viewing and managing job runs is also identical to any other job, except the task run history for a `For each` task, which is presented as a table of task iterations. See [View task run history for a `For each` task](https://docs.databricks.com/aws/en/jobs/monitor#view-foreach-task-runs).

## Tutorial   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s9]

To build a metadata-driven job using a SQL task and a `For each` task, see [Use a control table to drive a `For each` job](https://docs.databricks.com/aws/en/jobs/how-to/foreach-sql-lookup-tutorial).

## Additional resources   ^[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop#s10]

- [For each task](https://docs.databricks.com/aws/en/dev-tools/bundles/job-task-types#for-each): Define a `For each` task as code with Declarative Automation Bundles.
- [Use a lookup table for large parameter arrays in a `For each` task](https://docs.databricks.com/aws/en/jobs/tasks/for-each-lookup-example): See a `For each` task example.
- [Use a control table to drive a `For each` job](https://docs.databricks.com/aws/en/jobs/how-to/foreach-sql-lookup-tutorial): Follow the metadata-driven job tutorial.

## Liên kết
- [[#Parameter types for the For each task]] **DETAILS** → [[#A JSON formatted array of values]] — mục con *A JSON formatted array of values*
- [[#Parameter types for the For each task]] **DETAILS** → [[#Task value references]] — mục con *Task value references*
- [[#Parameter types for the For each task]] **DETAILS** → [[#Job parameters]] — mục con *Job parameters*

## Liên quan
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit tasks in Lakeflow Jobs*
- [[dbx-use-task-values-to-pass-information-between-tasks]] — trang gốc có link tới trang *Use task values to pass information between tasks*
- [[dbx-monitor-lakeflow-jobs]] — trang gốc có link tới trang *Monitor Lakeflow Jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop]] (silver) — https://docs.databricks.com/aws/en/jobs/tasks/for-each
