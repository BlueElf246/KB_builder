---
topic: databricks-docs
sources: [dbxdoc-add-branching-logic-to-a-job-with-the-ifelse-task#s0-s3]
updated: 2026-11-30
---

# Add branching logic to a job with the If/else task

Trang tài liệu chính thức Databricks (AWS): Add branching logic to a Lakeflow Job with the If/else task, using boolean conditions on job or task state, parameters, and task values. Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-add-branching-logic-to-a-job-with-the-ifelse-task#s0]

Use the `If/else condition` task to add boolean conditional logic to task graphs. These tasks consist of a boolean operator and a pair of operands, where the operands might reference the job or task state using configured or dynamic parameters or task values. See [Parameterize jobs](https://docs.databricks.com/aws/en/jobs/parameters).

For example, suppose you have a task named `process_records` that maintains a count of records that are not valid in a value named `bad_records`, and you want to branch processing when you encounter bad records. To add this logic to your workflow, you can create an `If/else condition` task with an expression like `{{tasks.process_records.values.bad_records}} > 0`. You can then add dependent tasks based on the results of the condition.

After a job run containing an `If/else condition` task, you can view the result and the expression evaluation details when you view the job run details in the UI. See [View job run details](https://docs.databricks.com/aws/en/jobs/monitor#job-run-details).

> [!note]
> - Numeric and non-numeric values are handled differently depending on the boolean operator:
> 	- The `==` and `!=` operators perform string comparison of their operands. For example, `12.0 == 12` evaluates to false.
> 	- The `>`, `>=`, `<`, and `<=` operators perform numeric comparisons of their operands. For example, `12.0 >= 12` evaluates to true, and `10.0 >= 12` evaluates to false.
> 	- Only numeric, string, and boolean values are allowed when referencing [task values](https://docs.databricks.com/aws/en/jobs/task-values) in an operand. Any other types cause the condition expression to fail. Non-numeric value types are serialized to strings and are treated as strings in `If/else condition` expressions. For example, if a task value is set to a boolean value, it is serialized to `"true"` or `"false"`.

## Configure an If/else task   ^[dbxdoc-add-branching-logic-to-a-job-with-the-ifelse-task#s1]

Add an `If/else condition` task from the **Tasks** tab in the Jobs UI by doing the following:

1. Click **Plus icon.** **Add task**.
2. Enter a name into the **Task name** field.
3. In the **Type** drop-down menu, select `If/else condition`.
4. Enter the operand to be evaluated in the first **Condition** text box. The operand can reference any of the following:
	- A job parameter variable, for example `{{job.parameters.<name>}}`.
	- A task parameter variable.
	- A task value, for example `{{tasks.<task_name>.values.<value_name>}}`.
5. Select a boolean operator from the drop-down menu.
6. In the second **Condition** text box, enter the value for evaluating the condition.
7. (Optional) To configure retries, run-duration or streaming-backlog thresholds, or notifications, see [Advanced task settings](https://docs.databricks.com/aws/en/jobs/configure-task#advanced).
8. Click **Save task**.

To edit, clone, disable, or delete this task, see [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task).

## Configure dependencies on an If/else condition   ^[dbxdoc-add-branching-logic-to-a-job-with-the-ifelse-task#s2]

Configure dependencies on the `If/else condition` task from the tasks graph in the **Tasks** tab by doing the following:

1. Select the `If/else condition` task in the tasks graph and click **Plus icon.** **Add task**.
2. Enter details for the task. The **Depends on** field defaults to `<task-name> (true)` where `<task-name>` is the name of the `If/else condition` task.
	- Select `<task-name> (false)` to configure a task that runs on a false condition evaluation.

You can configure multiple tasks to run in serial or parallel based on the outcome of an `If/else condition`. Consider configuring `Run if dependencies` if you need conditionalized runs based on upstream task failures. See [Configure task dependencies](https://docs.databricks.com/aws/en/jobs/run-if).

> [!note]
> An `If/else condition` task fails if the upstream task that provides its condition value is disabled. See [Limitations](https://docs.databricks.com/aws/en/jobs/disabled-tasks#limitations).

## Additional resources   ^[dbxdoc-add-branching-logic-to-a-job-with-the-ifelse-task#s3]

- [Condition task](https://docs.databricks.com/aws/en/dev-tools/bundles/job-task-types#condition): Define a condition task as code with Declarative Automation Bundles.
- [Configure task dependencies](https://docs.databricks.com/aws/en/jobs/run-if): Set run-if dependencies for conditional runs.
- [Use task values to pass information between tasks](https://docs.databricks.com/aws/en/jobs/task-values): Use task values to pass data between tasks.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-parameterize-jobs]] — trang gốc có link tới trang *Parameterize jobs*
- [[dbx-monitor-lakeflow-jobs]] — trang gốc có link tới trang *Monitor Lakeflow Jobs*
- [[dbx-use-task-values-to-pass-information-between-tasks]] — trang gốc có link tới trang *Use task values to pass information between tasks*
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit tasks in Lakeflow Jobs*
- [[dbx-configure-task-dependencies]] — trang gốc có link tới trang *Configure task dependencies*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-add-branching-logic-to-a-job-with-the-ifelse-task]] (silver) — https://docs.databricks.com/aws/en/jobs/tasks/if-else
