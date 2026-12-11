---
topic: databricks-docs
sources: [dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s0-s5]
updated: 2026-11-30
---

# Deploy bundles and run workflows from the workspace

Trang tài liệu chính thức Databricks (AWS): Learn how to deploy and run Declarative Automation Bundles from the workspace. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 1 khối code. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Deploy bundle: jobs, pipelines, asset qua các môi trường" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s0]

Assets that are part of your Declarative Automation Bundles can be created and modified from a local development environment or the workspace, but in order for the changes to be synchronized with the corresponding Databricks resources, bundles must be deployed. Bundles have unique identities in a workspace, so regardless of whether a bundle is deployed from a local machine or the workspace, bundle assets are not duplicated.

For requirements for using bundles in the workspace, see [Declarative Automation Bundles in the workspace requirements](https://docs.databricks.com/aws/en/dev-tools/bundles/workspace#requirements).

For more information about bundles, see [What are Declarative Automation Bundles?](https://docs.databricks.com/aws/en/dev-tools/bundles/).

## Deploy a bundle   ^[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s1]

To deploy a bundle from the workspace:

1. Navigate to the bundle in the workspace and click a bundle configuration YAML file, such as `databricks.yml`.
2. Click the deployments icon.
3. In the **Deployments** pane, choose a target. Targets are defined in the `targets` mapping of the bundle’s `databricks.yml`. See [Declarative Automation Bundles deployment modes](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes).
	![[bronze/attachments/718c5773d8991692cda899519d6d696e_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/target-deployment-85cac4f69c49a055c564290aa0c11975.png)
4. Click **Deploy**. The bundle is validated and details of the validation appear in a dialog.
5. Review the deployment details in this **Deploy to dev** confirmation dialog, then click **Deploy**.
	![[bronze/attachments/af65cb11da2233c96f10140d54489b8a_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/dev-deploy-4a3965ab996ce468675f0b26b6574d6f.png)
	> [!important]
	> Deploying bundles and running bundle resources executes code as the current user. Make sure that you trust the code in the bundle, including YAML, which can contain configuration settings that run commands.

The status of the deployment is output to the **Project output** window. When the deployment completes, the deployed bundle resources are listed in the **Bundle resources** pane.

### Edit and deploy dashboards   ^[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s2]

Dashboards in a bundle can be edited, but to publish changes you must re-deploy the bundle. To update a dashboard in a bundle:

1. From the **Deployments** pane of the bundle editor, click a dashboard in **Bundle resources** to open the dashboard.
	![[bronze/attachments/bac7a8506e9a170b2634239be0056404_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/dashboard-resource-6aa6bc9c166d78cf3a16876f013ef9d3.png)
2. Click **Edit draft** to open the dashboard editor.
	![[bronze/attachments/69829ea3cc0ea8a2fd80cf193aa654bd_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/dashboard-edit-ba55368f796b9db9b4c50e823c63008b.png)
3. Make changes to the dashboard.
4. Click **Deploy** to publish the dashboard changes to the bundle. All resources in the bundle are redeployed, including the dashboard.
	![[bronze/attachments/7fa55f7624e2cd80c6018ac6f5e4cef5_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/dashboard-deploy-83d680addadd96d7e5f5836f8778bdcb.png)
5. Click **View deployed** to verify your changes in the deployed version.

To schedule dashboard updates in production, use a scheduled job with a dashboard task. See [Run jobs on a schedule](https://docs.databricks.com/aws/en/jobs/scheduled) and [Dashboard task for jobs](https://docs.databricks.com/aws/en/jobs/tasks/dashboard).

> [!note]
> Editing resources is always disabled in production mode.

### Source-linked deployments   ^[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s3]

By default, when you deploy a bundle to a development target through the workspace, resources created during deployment reference source files in the workspace instead of their workspace copies. File synchronization to `${workspace.file_path}` is skipped. If you delete a bundle, only the resources defined in the bundle are deleted; the files remain.

To disable this behavior, in your bundle `databricks.yml` configuration file, set [workspace.sync\_mode](https://docs.databricks.com/aws/en/dev-tools/bundles/reference#workspace-sync_mode) to `overwrite`. For Databricks CLI versions earlier than 1.23.0, set the deprecated `source_linked_deployment` deployment mode preset to `false` instead.

> [!important]
> Source-linked deployments and the `in-place` sync mode are only applicable for Declarative Automation Bundles deployed from the workspace.

```yaml
targets:
  # Disable source-linked deployment in dev
  dev:
    mode: development
    workspace:
      sync_mode: overwrite
```

For more information about deployment modes, see [Declarative Automation Bundles deployment modes](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes).

## Run a workflow in a bundle   ^[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s4]

You can trigger a run of a resource defined in a bundle after the bundle has been successfully deployed:

1. Navigate to the bundle in the workspace and click a bundle configuration YAML file, such as `databricks.yml`.
2. Click the deployments icon.
	![[bronze/attachments/c5e98b3048d535e458cae44e5f7a6570_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/deployment-icon-a9f55bfb63f57d868af830f24cf45499.png)
3. In the **Bundle resources** pane, click the run (play) icon associated with any resource to run it.
	![[bronze/attachments/93fb2076a5652530984342dfe5500132_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/deployed-resources-453b2dc7cb1985ee93a548b32c646aba.png)
	If a resource is disabled and does not have a run icon, it has not yet been deployed. Deploy the bundle before attempting to run the resource. See [Deploy a bundle](#deploy).

## Collaborate, review, and deploy to production   ^[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace#s5]

Declarative Automation Bundles in the workspace allows you to customize permissions to modify, deploy, and run the bundle for easy collaboration and troubleshooting. Databricks recommends collaborating on your bundle through Git, but for simple troubleshooting, you can share a bundle with your collaborators in the Databricks workspace. Navigate to the bundle project view and click **Share**. Bundles inherit the permissions of their parent Git folder, so sharing a bundle applies the changes to the parent Git folder.

When you have finished collaboration and testing of your bundle in **dev**, change the target deployment to **prod** to deploy to the current workspace.

> [!note]
> If a user does not have access to a production workspace they cannot deploy to that workspace. In addition, deploying bundles across different workspaces is not supported when you use the UI to deploy bundles.

Define a different production workspace for your automated deployments in the `databricks.yml` configuration file. See [workspace](https://docs.databricks.com/aws/en/dev-tools/bundles/reference#workspace).

## Liên kết
- [[#Deploy a bundle]] **DETAILS** → [[#Edit and deploy dashboards]] — mục con *Edit and deploy dashboards*
- [[#Deploy a bundle]] **DETAILS** → [[#Source-linked deployments]] — mục con *Source-linked deployments*

## Liên quan
- [[dbx-what-are-declarative-automation-bundles]] — trang gốc có link tới trang *What are Declarative Automation Bundles?*
- [[dbx-declarative-automation-bundles-deployment-modes]] — trang gốc có link tới trang *Declarative Automation Bundles deployment modes*
- [[dbx-run-jobs-on-a-schedule]] — trang gốc có link tới trang *Run jobs on a schedule*
- [[dbx-dashboard-task-for-jobs]] — trang gốc có link tới trang *Dashboard task for jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-deploy-bundles-and-run-workflows-from-the-workspace]] (silver) — https://docs.databricks.com/aws/en/dev-tools/bundles/workspace-deploy
