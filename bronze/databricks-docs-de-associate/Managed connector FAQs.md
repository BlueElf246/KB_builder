---
title: "Managed connector FAQs"
source: "https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/faq"
author:
published: 2026-11-25
created: 2026-11-30
description: "Find answers to frequently asked questions about managed connectors in Databricks Lakeflow Connect."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
Find answers to frequently asked questions about managed connectors in Databricks Lakeflow Connect. For connector-specific FAQs, see the documentation for your connector.

## Which managed connectors does Databricks support?

Lakeflow Connect offers managed connectors for Salesforce, SQL Server, ServiceNow, and Google Analytics. To inform the roadmap or gain early access to Private Preview connectors, reach out to your account team.

## Which interfaces do managed connectors support?

All managed connectors support pipeline creation using Databricks APIs and Declarative Automation Bundles. Some connectors also support pipeline creation in the UI from the following entry points:

- The **Add data** page (**Data Ingestion**)
- The **Jobs & Pipelines** page (**Create new** > **Ingestion pipeline**)
- The **Tasks** pane for a new job (**Add task** > **\+ New ingestion pipeline** or **Type** > **Pipeline**)

For supported interfaces, see the **Feature availability** section on the overview page for your connector.

## How do managed connectors handle schema evolution?

Many managed connectors automatically handle new and deleted columns unless you opt out by explicitly specifying the columns that you'd like to ingest. Some connectors use a connector-defined schema and don't support automated schema evolution. Check the **Feature availability** section on the overview page for your connector.

- For connectors that support automated schema evolution, when a new column appears in the source, Databricks automatically ingests it on the next run of your pipeline. For any row in the column that appeared prior to the schema change, Databricks leaves the value empty. However, you can opt out of automated column ingestion by listing specific columns to ingest via the API or disabling any future columns in the UI.
- When a column is deleted from the source, Databricks doesn't delete it automatically. Instead, the connector uses a table property to set the deleted column to "inactive" in the destination. If another column later appears that has the same name, then the pipeline fails. In this case, you can trigger a full refresh of the table or manually drop the inactive column.

Similarly, connectors can handle new and deleted tables. If you ingest an entire schema, Databricks automatically ingests any new tables, unless you opt out. And if a table is deleted in the source, the connector sets it to `inactive` in the destination. If you choose to ingest an entire schema, review the limitations on the number of tables per pipeline for your connector.

Additional schema changes depend on the source. For example, the Salesforce connector treats column renames as column deletions and additions and automatically makes the change, with the behavior outlined above. However, the SQL Server connector requires a full refresh of the affected tables to continue ingestion.

For more information about schema evolution behavior, see the **Feature availability** section on the overview page for your connector.

## Can I customize managed connectors?

You can choose the ingested objects, destination, schedule, permissions, notifications, and more. You can't customize the ingestion process itself because these connectors are fully managed. For further customization, you can use Lakeflow pipelines or Structured Streaming.

## What's the difference between managed connectors, Lakehouse Federation, and OpenSharing?

Lakehouse Federation allows you to query external data sources without moving your data. OpenSharing allows you to securely share live data across platforms, clouds, and regions.

When you have a choice between managed connectors, Lakehouse Federation, and OpenSharing, choose OpenSharing for the following scenarios:

- Limiting data duplication.
- Querying the freshest possible data.

Choose Lakehouse Federation for the following scenarios:

- Ad hoc reporting or proof-of-concept work on your ETL pipelines.

## What's the difference between managed connectors and Auto Loader?

Managed connectors allow you to incrementally ingest data from SaaS applications like Salesforce and databases like SQL Server. Auto Loader is a cloud object storage connector that allows you to incrementally ingest files as they arrive in S3, ADLS, and GCS. It is compatible with Structured Streaming and Lakeflow pipelines but does not offer fully-managed ingestion pipelines.

## Can managed connectors write back to the data source?

No. If you're interested in this functionality, reach out to your account team.

## Are managed connectors available in all regions?

No. See [Ingestion availability](https://docs.databricks.com/aws/en/resources/feature-region-support#ingestion).

## Can a pipeline write to multiple destination schemas?

This feature is supported in the Lakeflow Connect API for all managed SaaS connectors, like Salesforce, Workday, and ServiceNow.

If you choose to use this feature, your pipeline will become API-only. You can't edit it in the UI.

## Can I edit a pipeline created using Declarative Automation Bundles or the CLI in the UI?

Yes. Use **YAML** or **JSON** mode to edit the pipeline. To switch modes, use the buttons at the top of the pipeline editor (**Wizard**, **YAML**, **JSON**).

The **Wizard** editor might be unavailable if the pipeline configuration contains fields that the wizard doesn't support. This can happen when a pipeline is created or updated using Declarative Automation Bundles or the Databricks CLI. For troubleshooting steps, see [Troubleshoot managed ingestion pipelines](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/troubleshoot).

## Can I change the name of a table that I ingest?

Yes, you can set a name for the destination table in the Databricks UI or using Databricks APIs. See [Name a destination table](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/table-rename). If you do not set a name, the source table name is used by default.

## What happens if a pipeline is still running (update N) when the next update is scheduled to run (update N+1)?

Databricks skips update N+1 and picks up on update N+2, assuming that update N has completed in time.

## What happens to the destination tables when an ingestion pipeline is deleted?

The destination tables are dropped when the ingestion pipeline is deleted.

## Can I use ALTER to modify streaming tables or materialized views created by managed ingestion pipelines?

Yes, you can modify streaming tables and materialized views created by managed ingestion pipelines using the following `ALTER` SQL statements:

```sql
ALTER MATERIALIZED VIEW view_name | ALTER STREAMING TABLE table_name
{
    ALTER COLUMN column_clause |
    SET ROW FILTER clause |
    DROP ROW FILTER |
    SET TAGS clause |
    UNSET TAGS clause
}

column_clause
{
    column_identifier
    COMMENT clause |
    SET MASK clause |
    DROP MASK |
    SET TAGS clause |
    UNSET TAGS clause
}
```

For complete syntax and examples, see [ALTER STREAMING TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-streaming-table) and [ALTER MATERIALIZED VIEW](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-materialized-view).

> [!note]
> You cannot modify the schedule or trigger of a managed ingestion pipeline using an `ALTER` statement. See [Update the pipeline schedule](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/pipeline-maintenance#schedule).

## How are managed connectors priced?

Managed connectors have a compute-based pricing model.

SaaS sources like Salesforce and Workday, which run exclusively on serverless infrastructure, incur serverless Lakeflow pipelines Databricks unit (DBU) charges.

For database sources like SQL Server, ingestion gateways run on classic compute, and ingestion pipelines run on serverless. As a result, you can receive both classic and serverless Lakeflow pipelines DBU charges.

For rate details, see the [Lakeflow pipelines pricing page](https://www.databricks.com/product/pricing/delta-live).

## Can an ingestion gateway run in a serverless-only workspace?

No. Gateways require classic compute and can't be deployed in a workspace that doesn't support classic compute. This only applies to database (CDC) connectors.

## Can I enable the Delta Lake change data feed on a target table?

This is enabled for all target tables.

## How do I read a destination table incrementally in a downstream pipeline?

Destination tables that use SCD type 1 or [SCD type 2](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/scd) receive updates and deletes as `MERGE` commits during normal pipeline updates, even when you don't modify the tables yourself. A plain streaming read of one of these tables fails when it reaches a `MERGE` commit. Databricks recommends one of the following approaches:

- Read the change data feed from the destination table and apply the changes with `AUTO CDC`. See [Read a change data feed from an AUTO CDC target table](https://docs.databricks.com/aws/en/ldp/cdc-advanced#cdf-from-applychanges-target).
- Query the destination table from a materialized view. See [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views).

If the downstream table only needs new rows, you can set `skipChangeCommits` on the streaming read instead. With this option, the stream ignores updates and deletes, so the downstream table doesn't reflect them. See [Skip upstream change commits with `skipChangeCommits`](https://docs.databricks.com/aws/en/structured-streaming/delta-lake#skipChangeCommits).

## How does row filtering handle rows or queries that change after the initial load?

Row filtering behavior varies depending on whether a row or the filter query is updated after the initial load. For a summary of edge case scenarios, see [Row filtering behavior in edge cases](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/row-filtering#row-filtering-behavior-in-edge-cases).

## Connector-specific FAQs

For connector-specific FAQs, see the documentation for your connector:

- [1Password Event Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/1password-event-logs-faq)
- [Adobe Commerce connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/adobe-commerce-faq)
- [Aha! connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/aha-faq)
- [Akamai WAF connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/akamai-waf-faq)
- [Amplitude connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/amplitude-faq)
- [Anaplan connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/anaplan-faq)
- [Anthropic connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/anthropic-faq)
- [Anysphere Audit Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/anysphere-audit-logs-faq)
- [Anysphere Organization connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/anysphere-organization-faq)
- [Asana connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/asana-faq)
- [Atlassian Audit Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/atlassian-audit-logs-faq)
- [Azure DevOps connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/azure-devops-faq)
- [Box Audit Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/box-audit-logs-faq)
- [Celigo connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/celigo-faq)
- [Confluence connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/confluence-faq)
- [Cribl connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cribl-faq)
- [CrowdStrike Falcon Event Stream connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/crowdstrike-falcon-event-stream-faq)
- [Microsoft Dynamics 365 connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/d365-faq)
- [GitLab connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/gitlab-faq)
- [Glean connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/glean-faq)
- [Google Analytics Raw Data connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/google-analytics-faq)
- [Google Analytics Aggregated connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/google-analytics-aggregated-faq)
- [Google Drive connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/google-drive-faq)
- [Google Search Console connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/google-search-console-faq)
- [Google Workspace connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/google-workspace-faq)
- [Jira connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/jira-faq)
- [Meta Ads ingestion connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/meta-ads-faq)
- [Microsoft 365 Unified Audit Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/microsoft-365-faq)
- [Microsoft Entra ID connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/microsoft-entra-id-faq)
- [Microsoft Graph Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/microsoft-graph-logs-faq)
- [Monday.com connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/monday-com-faq)
- [MySQL connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/mysql-faq)
- [Netskope Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/netskope-logs-faq)
- [Notion connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/notion-faq)
- [Okta connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/okta-faq)
- [Okta System Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/okta-system-logs-faq)
- [OpenAI connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/openai-faq)
- [Oracle Eloqua connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/oracle-eloqua-faq)
- [PagerDuty connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/pagerduty-faq)
- [PayPal connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/paypal-faq)
- [Pendo connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/pendo-faq)
- [PostgreSQL connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-faq)
- [Productboard connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/productboard-faq)
- [QuickBooks connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/quickbooks-faq)
- [RabbitMQ connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/rabbitmq-faq)
- [Salesforce ingestion connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/salesforce-faq)
- [SendGrid connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sendgrid-faq)
- [ServiceNow connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/servicenow-faq)
- [Microsoft SharePoint connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sharepoint-faq)
- [Shopify connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/shopify-faq)
- [SQL Server connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-faq)
- [Square connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/square-faq)
- [Strac connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/strac-faq)
- [SurveyMonkey connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/surveymonkey-faq)
- [Verkada connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/verkada-faq)
- [Vimeo connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/vimeo-faq)
- [Wiz Audit Logs connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/wiz-audit-logs-faq)
- [Workday Activity Logging connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/workday-activity-logging-faq)
- [Workday Reports connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/workday-reports-faq)
- [Workiva connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/workiva-faq)
- [Xero connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/xero-faq)
- [Zip connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/zip-faq)
- [Zoho Books connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/zoho-books-faq)
- [Zoho CRM connector FAQ](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/zoho-crm-faq)
