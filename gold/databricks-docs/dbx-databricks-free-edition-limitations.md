---
topic: databricks-docs
sources: [dbxdoc-databricks-free-edition-limitations#s0-s5]
updated: 2026-12-03
---

# Databricks Free Edition limitations

Trang tài liệu chính thức Databricks (AWS): Databricks Free Edition is serverless-only with per-account quotas on compute, jobs, pipelines, model serving, Lakebase projects, and apps. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code.

## Giới thiệu   ^[dbxdoc-databricks-free-edition-limitations#s0]

> [!note]
> Databricks Free Edition is a no-cost offering and does not include guaranteed reliability, support, or service-level agreements. Free Edition accounts include many of the latest Databricks releases, but some features may be limited or unavailable. If you would like access to the full Databricks platform, you must create a new Databricks account by starting a [free trial](https://docs.databricks.com/aws/en/getting-started/free-trial).

Databricks Free Edition is available at no cost to all qualified users. To keep it accessible to all, each account is subject to the Databricks fair usage policy.

If you exceed your quota, your workspace's compute resources will be shut down and unavailable for the rest of the day (and in extreme cases, the rest of the month). While your compute will be unavailable, your data and settings will not be deleted. You’ll be able to resume your work when the limit resets.

## Compute limitations   ^[dbxdoc-databricks-free-edition-limitations#s1]

Free Edition users only have access to [serverless compute resources](https://docs.databricks.com/aws/en/compute/serverless/). Custom compute configurations are not supported. Additionally, outbound internet access is restricted to a limited set of trusted domains.

| Resource | Limits |
| --- | --- |
| [Serverless compute for notebooks](https://docs.databricks.com/aws/en/compute/serverless/notebooks) | Limited compute size and usage. |
| [SQL warehouses](https://docs.databricks.com/aws/en/compute/sql-warehouse/) | One SQL warehouse, limited to a `2X-Small` cluster size. |
| [Jobs](https://docs.databricks.com/aws/en/jobs/) | Max of 5 concurrent job tasks per account. |
| [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/configure-pipeline) | One active pipeline per pipeline type. |
| [Model serving endpoints](https://docs.databricks.com/aws/en/machine-learning/model-serving/) | - Limits on the number of active endpoints - No GPU serving endpoints - No [provisioned throughput](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/deploy-prov-throughput-foundation-model-apis) - No custom models on GPU or batch inference - Certain models not available |
| [AI Search endpoints](https://docs.databricks.com/aws/en/ai-search/ai-search) | One AI Search endpoint, limited to one search unit. Additionally, Direct Vector Access in AI Search is not supported. |
| [Apps](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/) | Up to 3 Databricks Apps per account. Apps run for up to 24 hours after being started, updated, or redeployed. After that, the app is automatically stopped to help manage resource usage. You can restart the app at any time. |
| [Lakebase](https://docs.databricks.com/aws/en/oltp/projects/) | One Lakebase project per account, with scale-to-zero compute. |

For a full list of serverless compute limitations, see [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations).

## Unlock more with LinkedIn verification   ^[dbxdoc-databricks-free-edition-limitations#s2]

Some Free Edition feature limits can be increased after you verify your identity using [LinkedIn](https://www.linkedin.com/). LinkedIn verification helps Databricks confirm that your account belongs to a real individual, so that Databricks can safely provide higher usage limits while continuing to protect the platform from abuse.

If your account is eligible, a **Verify identity** button appears in the top bar of your workspace, and remains there until your account is verified.

To verify your identity:

1. In the top bar of your workspace, click **Verify identity**.
2. In the **Verify you're a real person** dialog, click **Verify on LinkedIn**. A new window opens for LinkedIn. If your browser blocks it, allow pop-up windows for the site, then try again.
3. In the LinkedIn window, sign in and approve sharing your name, email, and verification status with Databricks. Databricks does not post on your behalf or access your connections.
4. When verification succeeds, a notification confirms that you're verified and the **Verify identity** button no longer appears.

If LinkedIn needs more information, it prompts you to finish verifying. Complete the steps on LinkedIn, then return to your workspace and try again. If LinkedIn verification isn't offered in your region or for your account type, you can continue to use Free Edition. For more information, see [LinkedIn's verification help](https://www.linkedin.com/help/linkedin/answer/a1359065).

After you verify, you get limited access to [AI Runtime](https://docs.databricks.com/aws/en/machine-learning/ai-runtime/).

> [!note]
> LinkedIn verification does not remove all Free Edition limitations. Enterprise-only features and administrative restrictions continue to apply.

## Unsupported features   ^[dbxdoc-databricks-free-edition-limitations#s3]

The following features are not supported in Databricks Free Edition:

- R and Scala
- Custom workspace storage locations
- Online tables
- [Lakeflow Connect database connectors that use change data capture (CDC)](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview), because their ingestion gateway runs on classic compute
- Clean rooms
- All legacy Databricks features
- [Knowledge Assistant](https://docs.databricks.com/aws/en/agents/agent-bricks/knowledge-assistant)

## Administrative limitations   ^[dbxdoc-databricks-free-edition-limitations#s4]

Free Edition accounts are meant for non-commercial use. Because of this, they have the following enterprise admin-related limits:

- One workspace and one metastore per account.
- No access to the account console or account-level APIs.
- No compliance enforcement, security customization, or private networking configurations.
- Authentication is limited to email OTP, Sign in with Google, and Sign in with Microsoft. No SSO or SCIM support.

## Additional limitations   ^[dbxdoc-databricks-free-edition-limitations#s5]

- Databricks may delete Free Edition accounts that are inactive for a prolonged period.
- Free Edition accounts are not covered by the Databricks support policy or Service Level Agreement (SLA).
- Free Edition accounts may not be used for commercial purposes.
- Free Edition accounts cannot become Databricks Marketplace providers.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-connect-to-serverless-compute]] — trang gốc có link tới trang *Connect to serverless compute*
- [[dbx-lakeflow-jobs]] — trang gốc có link tới trang *Lakeflow Jobs*
- [[dbx-serverless-compute-limitations]] — trang gốc có link tới trang *Serverless compute limitations*
- [[dbx-managed-database-connectors]] — trang gốc có link tới trang *Managed database connectors*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-databricks-free-edition-limitations]] (silver) — https://docs.databricks.com/aws/en/getting-started/free-edition-limitations
