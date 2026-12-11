---
topic: databricks-docs
sources: [dbxdoc-run-jobs-on-a-schedule#s0-s1]
updated: 2026-11-30
---

# Run jobs on a schedule

Trang tài liệu chính thức Databricks (AWS): Run a Lakeflow Job on a time-based schedule using the Scheduled trigger, with a simple interval or an advanced cron schedule. Bài giữ nguyên nội dung gốc (tiếng Anh) của 2 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-run-jobs-on-a-schedule#s0]

Configure your job with the **Scheduled** trigger to run it on a time-based schedule.

The scheduled trigger type has two options:

- Define a simple schedule to run a job periodically based on a specified time unit and interval. For example, schedule a job to run every twelve hours, starting when the job first runs.
- Define an advanced schedule that offers more control over the period, time, and time zone to run the job.

> [!note]
> You cannot specify the time for the first run for a simple schedule. The scheduler chooses a time when you configure the schedule.

## Add a job schedule   ^[dbxdoc-run-jobs-on-a-schedule#s1]

To define a schedule for the job:

1. In your Databricks workspace's sidebar, click **Jobs & Pipelines**.
2. Optionally, select the **Jobs** and **Owned by me** filters.
3. Click your job's **Name** link.
4. In the **Job details** pane, click **Add trigger**.
5. In **Trigger type**, select **Scheduled**.
6. In **Schedule type**, select **Simple** or **Advanced**.
	1. **Simple**: Specify an interval and unit of time to run the job.
	2. **Advanced**: Specify the period, starting time, and time zone. Optionally select the **Show Cron Syntax** checkbox to display and edit the schedule in [Quartz Cron Syntax](http://www.quartz-scheduler.org/documentation/quartz-2.3.0/tutorials/crontrigger.html).
7. Click **Save**.

You can also schedule a notebook job directly in the [notebook UI](https://docs.databricks.com/aws/en/notebooks/schedule-notebook-jobs).

To start a run only when your data is ready, you can add a SQL condition to the schedule (Beta). See [Add SQL conditions to job triggers](https://docs.databricks.com/aws/en/jobs/trigger-sql-conditions).

> [!note]
> - Databricks enforces a minimum interval of 10 seconds between subsequent runs triggered by the schedule of a job regardless of the configuration in the cron expression.
> - You can choose a time zone that observes daylight saving time or UTC. If you select a time zone that observes daylight saving time, an hourly job is skipped or might appear to be delayed by an hour or two [when daylight saving time begins or ends](https://www.quartz-scheduler.net/documentation/faq.html#daylight-saving-time-and-triggers). To run at every hour (absolute time), choose UTC.
> - The job scheduler is not intended for low-latency jobs. Due to network or cloud issues, job runs might occasionally be delayed up to several minutes. In these situations, scheduled jobs run immediately upon service availability.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-run-jobs-on-a-schedule]] (silver) — https://docs.databricks.com/aws/en/jobs/scheduled
