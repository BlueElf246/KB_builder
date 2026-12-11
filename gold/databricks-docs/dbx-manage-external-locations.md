---
topic: databricks-docs
sources: [dbxdoc-manage-external-locations#s0-s18]
updated: 2026-11-30
---

# Manage external locations

Trang tài liệu chính thức Databricks (AWS): This article describes administration tasks for Unity Catalog external locations on Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 19 mục, gồm 14 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-manage-external-locations#s0]

This page describes how to list, view, update, grant permissions on, manage file events for, and delete [external locations](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/#external-locations).

> [!note]
> Databricks recommends governing file access using volumes. See [What are Unity Catalog volumes?](https://docs.databricks.com/aws/en/volumes/).

## Describe an external location   ^[dbxdoc-manage-external-locations#s1]

To see the properties of an external location, including permissions and workspace access, you can use Catalog Explorer or a SQL command.

**Permissions required**: Metastore admin, external location owner, `MANAGE` on the external location, or `READ METADATA` on the external location.

**Catalog Explorer**

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Click the name of an external location to view its properties.

**SQL**

Run the following command in a notebook or the Databricks SQL editor. Replace `<location-name>` with the name of the external location.

```sql
DESCRIBE EXTERNAL LOCATION <location-name>;
```

## Show grants on an external location   ^[dbxdoc-manage-external-locations#s2]

To view the grants on an external location, you can use Catalog Explorer or a SQL command.

**Permissions required**: Metastore admin, external location owner, `MANAGE` on the external location, or `READ METADATA` on the external location.

**Catalog Explorer**

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Click the name of an external location.
4. Click **Permissions**.

**SQL**

To show grants on an external location, use a command like the following. You can optionally filter the results to show only the grants for the specified principal.

```sql
SHOW GRANTS [<principal>] ON EXTERNAL LOCATION <location-name>;
```

Replace the placeholder values:

- `<location-name>`: The name of the external location that authorizes reading from and writing to the bucket in your cloud tenant.
- `<principal>`: The email address of an account-level user or the name of an account-level group. If a group or username contains a space or `@` symbol, use back-ticks (`` ` ` ``) around it, not apostrophes.

## Grant permissions on an external location   ^[dbxdoc-manage-external-locations#s3]

This section describes how to grant and revoke permissions on an external location using Catalog Explorer and SQL commands in a notebook or SQL query. For information about using the Databricks CLI or Terraform instead, see the [Databricks Terraform documentation](https://registry.terraform.io/providers/databricks/databricks/latest/docs/resources/external_location) and [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/).

**Permissions required**: The `CREATE EXTERNAL LOCATION` privilege on both the metastore and the storage credential referenced in the external location or the `MANAGE` privilege on the external location. Metastore admins have `CREATE EXTERNAL LOCATION` on the metastore by default.

> [!note]
> `WRITE FILES` requires `READ FILES` to also be granted on the same external location. Write operations involve metadata checks and path validation that require read access. A user with only `WRITE FILES` receives a `PERMISSION_DENIED` error when attempting to write files. To grant both privileges together, use the following:
> 
> ```sql
> GRANT READ FILES, WRITE FILES ON EXTERNAL LOCATION <location-name> TO <principal>;
> ```

To grant permission to use an external location:

**Catalog Explorer**

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Click the name of an external location to open its properties.
4. Click **Permissions**.
5. To grant permission to users or groups, select each identity, then click **Grant**.
6. To revoke permissions from users or groups, select each identity, then click **Revoke**.

**SQL**

Run the following SQL command in a notebook or SQL query editor. This example grants the ability to create an external table that references the external location:

```sql
GRANT CREATE EXTERNAL TABLE ON EXTERNAL LOCATION <location-name> TO <principal>;
```

Replace the placeholder values:

- `<location-name>`: The name of the external location that authorizes reading from and writing to the bucket in your cloud tenant.
- `<principal>`: The email address of an account-level user or the name of an account-level group.

## Assign an external location to specific workspaces   ^[dbxdoc-manage-external-locations#s4]

By default, an external location is accessible from all of the workspaces in the metastore. This means that if a user has been granted a privilege (such as `READ FILES`) on that external location, they can exercise that privilege from any workspace attached to the metastore. If you use workspaces to isolate user data access, you might want to allow access to an external location only from specific workspaces. This feature is known as workspace binding or external location isolation.

Typical use cases for binding an external location to specific workspaces include:

- Ensuring that data engineers who have the `CREATE EXTERNAL TABLE` privilege on an external location that contains production data can create external tables on that location only in a production workspace.
- Ensuring that data engineers who have the `READ FILES` privilege on an external location that contains sensitive data can only use specific workspaces to access that data.

For more information about how to restrict other types of data access by workspace, see [Workspace-catalog binding](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/workspace-catalog-binding).

> [!important]
> Workspace bindings are referenced at the point when privileges against the external location are exercised. For example, if a user creates an external table by issuing the statement `CREATE TABLE myCat.mySch.myTable LOCATION 's3://bucket/path/to/table'` from the `myWorkspace` workspace, the following workspace binding checks are performed in addition to regular user privilege checks:
> 
> - Is the external location covering `'s3://bucket/path/to/table'` bound to `myWorkspace`?
> - Is the catalog `myCat` bound to `myWorkspace` with access level `Read & Write`?
> 
> If the external location is subsequently unbound from `myWorkspace`, then the external table continues to function.
> 
> This feature also allows you to populate a catalog from a central workspace and make it available to other workspaces using catalog bindings, without also having to make the external location available in those other workspaces.

### Bind an external location to one or more workspaces   ^[dbxdoc-manage-external-locations#s5]

To assign an external location to specific workspaces, you can use Catalog Explorer or the Databricks CLI.

**Permissions required**: Metastore admin, external location owner, or `MANAGE` on the external location. To *view* an external location's workspace bindings without defining or editing them, you can instead have `READ METADATA` on the external location. Defining or editing bindings requires `MANAGE` or ownership.

> [!note]
> Metastore admins can see all external locations in a metastore using Catalog Explorer—and external location owners can see all external locations that they own in a metastore—regardless of whether the external location is assigned to the current workspace. External locations that are not assigned to the workspace appear grayed out.

**Catalog Explorer**

1. Log in to a workspace that is linked to the metastore.
2. In the sidebar, click **Data icon.** **Catalog**.
3. Click **Connect** > **External Locations**.
4. Select the external location and go to the **Workspaces** tab.
5. On the **Workspaces** tab, clear the **All workspaces have access** checkbox.
	If your external location is already bound to one or more workspaces, this checkbox is already cleared.
6. Click **Assign to workspaces** and enter or find the workspaces you want to assign.

To revoke access, go to the **Workspaces** tab, select the workspace, and click **Revoke**. To allow access from all workspaces, select the **All workspaces have access** checkbox.

**CLI**

There are two [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/) command groups and two steps required to assign an external location to a workspace.

In the following examples, replace `<profile-name>` with the name of your Databricks authentication configuration profile. It should include the value of a personal access token, in addition to the workspace instance name and workspace ID of the workspace where you generated the personal access token. See [Personal access token authentication (legacy)](https://docs.databricks.com/aws/en/dev-tools/cli/authentication#token-auth).

1. Use the `external-locations` command group's `update` command to set the external location's `isolation mode` to `ISOLATED`:
	```bash
	databricks external-locations update <my-location> \
	--isolation-mode ISOLATED \
	--profile <profile-name>
	```
	The default `isolation-mode` is `OPEN` to all workspaces attached to the metastore.
2. Use the `workspace-bindings` command group's `update-bindings` command to assign the workspaces to the external location:
	```bash
	databricks workspace-bindings update-bindings external-location <my-location> \
	--json '{
	  "add": [{"workspace_id": <workspace-id>}...],
	  "remove": [{"workspace_id": <workspace-id>}...]
	}' --profile <profile-name>
	```
	Use the `"add"` and `"remove"` properties to add or remove workspace bindings.
	> [!note]
	> Read-only binding (`BINDING_TYPE_READ_ONLY`) is not available for external locations. Therefore there is no reason to set `binding_type` for the external locations binding.

To list all workspace assignments for an external location, use the `workspace-bindings` command group's `get-bindings` command:

```bash
databricks workspace-bindings get-bindings external-location <my-location> \
--profile <profile-name>
```

See also [Workspace Bindings](https://docs.databricks.com/api/workspace/workspacebindings) in the REST API reference.

### Unbind an external location from a workspace   ^[dbxdoc-manage-external-locations#s6]

Instructions for revoking workspace access to an external location using Catalog Explorer or the `workspace-bindings` CLI command group are included in [Bind an external location to one or more workspaces](#bind).

### Change the owner of an external location   ^[dbxdoc-manage-external-locations#s7]

An external location's creator is its initial owner. To change the owner to a different account-level user or group, you can use Catalog Explorer or a SQL command.

**Permissions required**: External location owner or a user with the `MANAGE` privilege.

**Catalog Explorer**

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Click the name of an external location.
4. Click **Edit icon** next to **Owner**.
5. Type to search for a principal and select it.
6. Click **Save**.

**SQL**

Run the following command in a notebook or the Databricks SQL editor. Replace the placeholder values:

- `<location-name>`: The name of the credential.
- `<principal>`: The email address of an account-level user or the name of an account-level group. If a group or username contains a space or `@` symbol, use back-ticks around it (not apostrophes). For example finance team.
```sql
ALTER EXTERNAL LOCATION <location-name> OWNER TO <principal>
```

## Mark an external location as read-only   ^[dbxdoc-manage-external-locations#s8]

If you want users to have read-only access to an external location, you can use Catalog Explorer to mark the external location as read-only. It can take up to 60 minutes for this change to take effect across all compute resources.

Making external locations read-only:

- Prevents users from writing to files in those external locations, regardless of any write permissions granted by the IAM role that underlies the storage credential, and regardless of the Unity Catalog permissions granted on that external location.
- Prevents users from inserting data into tables in those external locations.
- Prevents users from creating managed tables or volumes in those external locations.
- Blocks catalog creation using read-only external locations.
- Enables the system to validate the external location properly at creation time.

You can mark external locations as read-only when you create them.

You can also use Catalog Explorer to change read-only status after creating an external location:

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Select the external location, click the **Kebab menu icon.** menu next to the **Test connection** button, and select **Edit**.
4. On the edit dialog, click **Advanced Options** and select the **Limit to read-only use** option.
5. Click **Update**.

## Configure an encryption algorithm on an external location (AWS S3 only)   ^[dbxdoc-manage-external-locations#s9]

AWS supports S3 bucket policies that require encryption headers to be set by the client. See [Requiring encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html#example-bucket-policies-encryption) in the AWS documentation. If your S3 bucket requires encryption headers on requests, you must configure an encryption algorithm on the external location in Unity Catalog. This setting is used to configure the correct header when accessing data in your S3 bucket. This feature is not supported for accessing external tables shared using OpenSharing.

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Select the external location. The external location must use an IAM role for a storage credential.
4. Click the **Kebab menu icon.** kebab menu next to the **Test connection** button, and select **Edit**.
5. On the edit dialog, click **Advanced Options**.
6. Under **Encryption Algorithm** select **SSE-SE** or **SSE-KMS** depending on your encryption key.
	For **SSE-KMS**, under **Encryption KMS key arn** paste the ARN of the KMS key referenced by clients when accessing the S3 location.
7. Click **Update**.

## Set up file events for an external location   ^[dbxdoc-manage-external-locations#s10]

> [!note]
> External locations with file events do not give Databricks more access to your data than external locations without file events. For more information, see [File events FAQ](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/file-events-faq).

If you want to ingest change notifications that are pushed by the cloud provider, enabling file events for the external location has the following advantages:

- Makes it easier to set up file notifications for Auto Loader. Specifically, it enables incremental file discovery with notification-like performance in Auto Loader by setting `cloudFiles.useManagedFileEvents` to `true`. See [Configure Auto Loader streams in file notification mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-notification-mode).
- Improves the efficiency and capacity of file arrival triggers for jobs. See [Trigger jobs when new files arrive](https://docs.databricks.com/aws/en/jobs/file-arrival-triggers).

For a detailed overview of how file events interact with ingestion, see [Auto Loader with file events overview](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-events-explained). For common questions about file events, including cost, security, and setup, see [File events FAQ](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/file-events-faq).

### Prerequisites   ^[dbxdoc-manage-external-locations#s11]

If you want Databricks to configure SQS queues on your behalf, your external location must reference a storage credential that gives adequate permissions to do so. See the next step for instructions.

For SQS queues, the identity represented by the storage credential must have the following permissions:

- `sqs:ReceiveMessage`
- `sqs:DeleteMessage`
- `sqs:PurgeQueue`

### Step 1: Confirm that Databricks has access to file events in S3   ^[dbxdoc-manage-external-locations#s12]

Before you can enable file events for the external location securable object, you must ensure that your S3 account is configured to give Databricks access to the file events that it emits. If you want Databricks to configure file events in S3 for you, you must also ensure that Databricks has the proper access.

Assigning this access is a recommended step when you configure storage credentials.

To verify that Databricks can configure and subscribe to your bucket's event notifications:

1. Get the IAM role.
	1. In the sidebar, click **Data icon.** **Catalog**.
	2. Click **Connect** > **External Locations**.
	3. Select the external location.
	4. On the **Overview** tab, click the **Credential** name.
	5. On the storage credential **Overview** tab, copy the **IAM role (ARN)**.
		You will use this in the next step.
2. Log into your AWS account.
3. Go to **IAM** and search for the role that you copied in step 1.
4. Under **Permissions policies**, find the IAM policy or policies associated with the IAM role and open it.
5. Open the policy or policies and confirm that there is one that includes the following properties.
	To have Databricks automatically create notification resources (`File event type` set to `Automatic`), use the following policy. It allows your Databricks account to update your bucket's event notification configuration, create an SNS topic, create an SQS queue, and subscribe the SQS queue to the SNS topic.
	Replace `<BUCKET>` with the name of your S3 bucket.
	```json
	{
	  "Version": "2012-10-17",
	  "Statement": [
	    {
	      "Sid": "ManagedFileEventsSetupStatement",
	      "Effect": "Allow",
	      "Action": [
	        "s3:GetBucketNotification",
	        "s3:PutBucketNotification",
	        "sns:ListSubscriptionsByTopic",
	        "sns:GetTopicAttributes",
	        "sns:SetTopicAttributes",
	        "sns:CreateTopic",
	        "sns:TagResource",
	        "sns:Publish",
	        "sns:Subscribe",
	        "sqs:CreateQueue",
	        "sqs:DeleteMessage",
	        "sqs:ReceiveMessage",
	        "sqs:SendMessage",
	        "sqs:GetQueueUrl",
	        "sqs:GetQueueAttributes",
	        "sqs:SetQueueAttributes",
	        "sqs:TagQueue",
	        "sqs:ChangeMessageVisibility",
	        "sqs:PurgeQueue"
	      ],
	      "Resource": ["arn:aws:s3:::<BUCKET>", "arn:aws:sqs:*:*:csms-*", "arn:aws:sns:*:*:csms-*"]
	    },
	    {
	      "Sid": "ManagedFileEventsListStatement",
	      "Effect": "Allow",
	      "Action": ["sqs:ListQueues", "sqs:ListQueueTags", "sns:ListTopics"],
	      "Resource": ["arn:aws:sqs:*:*:csms-*", "arn:aws:sns:*:*:csms-*"]
	    },
	    {
	      "Sid": "ManagedFileEventsTeardownStatement",
	      "Effect": "Allow",
	      "Action": ["sns:Unsubscribe", "sns:DeleteTopic", "sqs:DeleteQueue"],
	      "Resource": ["arn:aws:sqs:*:*:csms-*", "arn:aws:sns:*:*:csms-*"]
	    }
	  ]
	}
	```
	#### Using a provided queue for S3
	Alternatively, to set up notification resources yourself and provide Databricks with a queue endpoint (`File event type` set to `Provided`), use the following policy. This is a self-service operation and Databricks will not be able to provide support to set up the resources.
	Replace `<QUEUE_NAME>` with the name of your SQS queue.
	```json
	{
	  "Version": "2012-10-17",
	  "Statement": [
	    {
	      "Sid": "ManagedFileEventsReadStatement",
	      "Effect": "Allow",
	      "Action": ["sqs:DeleteMessage", "sqs:ReceiveMessage", "sqs:SendMessage", "sqs:PurgeQueue"],
	      "Resource": ["arn:aws:sqs:*:*:<QUEUE_NAME>"]
	    }
	  ]
	}
	```
	When using a provided queue, the queue must be subscribed to [S3 Event notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) for the prefix on the bucket that matches the external location. Events can be routed directly to the queue, or routed through SNS or EventBridge. When routing directly to SQS or through SNS, make sure the queue is subscribed to the following notifications:
	- `s3:ObjectCreated:*`
	- `s3:ObjectRemoved:*`
	- `s3:LifecycleExpiration:*`
	When routing through EventBridge, make sure the queue is subscribed to the following notifications:
	- `Object Created`
	- `Object Deleted`
	See also [Create a storage credential that accesses an AWS S3 bucket](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/s3/s3-external-location-manual#create-storage-credential).
6. If this policy is missing, add it to the IAM role.

### Step 2: Choose a file event type   ^[dbxdoc-manage-external-locations#s13]

When you enable file events, you must select a file event type. The type determines whether Databricks or your organization manages the notification infrastructure.

- **Automatic (recommended):** Databricks creates and manages the notification infrastructure in your cloud account and validates that it is set up correctly. This is the simplest setup and requires no additional cloud configuration beyond the file events permissions.
	When you enable file events in **Automatic** mode, Databricks configures your S3 bucket to publish file change notifications to a managed SNS topic (with the `csms-*` prefix) and provisions an SQS queue subscribed to that topic. The Databricks file events service reads file-path metadata from the queue to discover new and changed files. File contents never pass through SNS or SQS.
- **Provided:** You create, manage, and validate the notification queue yourself, and provide the queue details to Databricks. Use this mode only if your organization's security policies prohibit third-party services from creating cloud resources. Databricks cannot validate or provide support for Provided configurations; setup and troubleshooting are self-service. Each external location must use its own queue.

### Step 3: Enable file events for the external location using Catalog Explorer   ^[dbxdoc-manage-external-locations#s14]

File events are enabled by default for all new external locations. If your external location already has file events enabled, you can skip this step.

To enable file events for an existing location:

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Select the external location.
4. Click the **Kebab menu icon.** kebab menu next to the **Test connection** button, and select **Edit**.
5. On the edit dialog, click **Advanced Options**.
6. Select **Enable file events**.
7. Select the **File event type**:
	**Automatic**: (Recommended) select this if you want Databricks to set up subscriptions and events for you.
	**Provided**: Select this if you have already configured an SQS queue yourself.
8. If you selected the **Provided** file event type, enter the **Queue URL** of the existing SQS queue: `https://sqs.<region>.amazonaws.com/<account-ID>/<queue-name>`.
9. Click **Update**.
10. Wait a few seconds and click **Test connection** on the main external location edit page to confirm that file events have been enabled successfully.

### File events limitations   ^[dbxdoc-manage-external-locations#s15]

File events on external locations have the following limitations:

- The file events cache only holds metadata for files modified in the last 7 days. Therefore, it can only support incremental reads if you run Auto Loader at least once every 7 days. If you don’t run Auto Loader at least this often, it performs a full directory listing to refresh the cache and checkpoint.
- Event throughput is limited to 2000 files ingested per second.
- You cannot tag cloud resources using the `resourceTags` option. Instead, tag resources using the cloud console after the Auto Loader service creates your queue and subscription resources.
- You can't set up file events for the Unity Catalog metastore root storage location if no external location is defined for that storage location.
	You can't set up file events on storage locations that have no external location object defined in Unity Catalog. Some implementations of Unity Catalog include a metastore root storage location that is not associated with an external location. To determine if this is the case for your metastore root storage location:
	1. As an account admin, log in to the [account console](https://accounts.cloud.databricks.com/).
	2. Click **Data icon.** **Catalog**.
	3. Click the metastore name.
	4. Go to the **Configuration** tab.
	5. If there is a **S3 bucket path** value, then your metastore root has no external location object defined for it.
		To update the metastore root storage to use an external location, click the **Remove** button. An external location will be created for you. For details, see [Remove metastore-level storage](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-metastore#remove-storage).

## Create an external location without file events   ^[dbxdoc-manage-external-locations#s16]

File events are enabled by default for new external locations because they reduce costs and improve performance for ingestion workloads. If you need to create a location without file events (for example, while IAM changes are going through your approval process), you can opt out during creation.

**Catalog Explorer**

1. In the sidebar, click **Data icon.** **Catalog**.
2. Click **Connect** > **External Locations**.
3. Begin creating a new external location.
4. If the storage credential does not have file events permissions, a validation warning appears. Click **Force create** to proceed.
5. After creation, verify that file events are disabled by selecting the location and checking the file events setting.

**API**

Set `enable_file_events` to `false` in the create external location request.

You can enable file events at any time by editing the external location.

## Modify an external location   ^[dbxdoc-manage-external-locations#s17]

An external location's owner or a user with the `MANAGE` privilege can rename, change the URI, and change the storage credential of the external location.

To rename an external location, do the following:

Run the following command in a notebook or the Databricks SQL editor. Replace the placeholder values:

- `<location-name>`: The name of the location.
- `<new-location-name>`: A new name for the location.
```sql
ALTER EXTERNAL LOCATION <location-name> RENAME TO <new-location-name>;
```

To change the URI that an external location points to in your cloud tenant, do the following:

Run the following command in a notebook or the Databricks SQL editor. Replace the placeholder values:

- `<location-name>`: The name of the external location.
- `<url>`: The new storage URL the location should authorize access to in your cloud tenant.
```sql
ALTER EXTERNAL LOCATION location_name SET URL '<url>' [FORCE];
```

The `FORCE` option changes the URL even if external tables depend upon the external location.

To change the storage credential that an external location uses, do the following:

Run the following command in a notebook or the Databricks SQL editor. Replace the placeholder values:

- `<location-name>`: The name of the external location.
- `<credential-name>`: The name of the storage credential that grants access to the location's URL in your cloud tenant.
```sql
ALTER EXTERNAL LOCATION <location-name> SET STORAGE CREDENTIAL <credential-name>;
```

## Delete an external location   ^[dbxdoc-manage-external-locations#s18]

To delete (drop) an external location you must be its owner or have the `MANAGE` privilege on the external location. To delete an external location, do the following:

Run the following command in a notebook or the Databricks SQL editor. Items in square brackets are optional. Replace `<location-name>` with the name of the external location.

```sql
DROP EXTERNAL LOCATION [IF EXISTS] <location-name>;
```

## Liên kết
- [[#Assign an external location to specific workspaces]] **DETAILS** → [[#Bind an external location to one or more workspaces]] — mục con *Bind an external location to one or more workspaces*
- [[#Assign an external location to specific workspaces]] **DETAILS** → [[#Unbind an external location from a workspace]] — mục con *Unbind an external location from a workspace*
- [[#Assign an external location to specific workspaces]] **DETAILS** → [[#Change the owner of an external location]] — mục con *Change the owner of an external location*
- [[#Set up file events for an external location]] **DETAILS** → [[#Prerequisites]] — mục con *Prerequisites*
- [[#Set up file events for an external location]] **DETAILS** → [[#Step 1: Confirm that Databricks has access to file events in S3]] — mục con *Step 1: Confirm that Databricks has access to file events in S3*
- [[#Set up file events for an external location]] **DETAILS** → [[#Step 2: Choose a file event type]] — mục con *Step 2: Choose a file event type*
- [[#Set up file events for an external location]] **DETAILS** → [[#Step 3: Enable file events for the external location using Catalog Explorer]] — mục con *Step 3: Enable file events for the external location using Catalog Explorer*
- [[#Set up file events for an external location]] **DETAILS** → [[#File events limitations]] — mục con *File events limitations*

## Liên quan
- [[dbx-databricks-cli]] — trang gốc có link tới trang *Databricks CLI*
- [[dbx-configure-auto-loader-streams-in-file-notification-mode]] — trang gốc có link tới trang *Configure Auto Loader streams in file notification mode*
- [[dbx-trigger-jobs-when-new-files-arrive]] — trang gốc có link tới trang *Trigger jobs when new files arrive*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-manage-external-locations]] (silver) — https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/manage-external-locations
