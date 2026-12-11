---
topic: databricks-docs
sources: [dbxdoc-cicd-on-databricks#s0-s4]
updated: 2026-11-30
---

# CI/CD on Databricks

Trang tài liệu chính thức Databricks (AWS): Learn how to use continuous integration and continuous delivery (CI/CD) systems with Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Databricks CLI: validate, deploy, quản lý bundle trong CI/CD" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-cicd-on-databricks#s0]

Continuous integration and continuous delivery (CI/CD) refers to the process of developing and delivering software in short, frequent cycles through the use of automation pipelines. CI/CD is common in software development, and is becoming increasingly necessary in data engineering and data science. By automating the building, testing, and deployment of code, development teams deliver releases more reliably than with manual processes.

Databricks provides tools for developing CI/CD pipelines that support approaches that may differ between organizations due to unique aspects of their software development lifecycles. This page provides information about available tools for CI/CD pipelines on Databricks.

For details about developer and CI/CD recommendations and best practices, see the following:

- [CI/CD workflows on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/flows)
- [Developer best practices on Databricks](https://docs.databricks.com/aws/en/developers/best-practices)
- [How does Databricks support CI/CD for machine learning?](https://docs.databricks.com/aws/en/machine-learning/mlops/ci-cd-for-ml)

## High-level flow   ^[dbxdoc-cicd-on-databricks#s1]

A common flow for a Databricks CI/CD pipeline is:

1. **Version**: Store your Databricks code and notebooks in a version control system like Git. This allows you to track changes over time and collaborate with other team members.
	- Individual users use a Git folder to author and test changes before committing them to a Git repository. See [CI/CD with Databricks Git folders](https://docs.databricks.com/aws/en/repos/ci-cd).
	- Optionally configure [bundle Git settings](https://docs.databricks.com/aws/en/dev-tools/bundles/reference#git).
2. **Code**: Develop code and unit tests in a Databricks notebook in the workspace or locally using an IDE.
	- Use the [Lakeflow Pipelines Editor](https://docs.databricks.com/aws/en/ldp/multi-file-editor) to develop pipelines in the workspace.
	- Use the [Databricks Visual Studio Code extension](https://docs.databricks.com/aws/en/dev-tools/vscode-ext/) to develop and deploy local changes to Databricks workspaces.
3. **Build**: Use Declarative Automation Bundles settings to automatically build certain artifacts during deployments.
	- Configure the bundle configuration [artifacts](https://docs.databricks.com/aws/en/dev-tools/bundles/reference#artifacts) mapping.
	- [Pylint](https://www.pylint.org/) extended with the [Databricks Labs pylint plugin](https://github.com/databrickslabs/pylint-plugin) helps enforce coding standards and detect bugs in your Databricks notebooks and application code.
4. **Deploy**: Deploy changes to the Databricks workspace using Declarative Automation Bundles with tools like [Azure DevOps](https://learn.microsoft.com/en-us/azure/devops/user-guide/what-is-azure-devops), [GitHub Actions](https://docs.github.com/en/actions), or [Jenkins](https://www.jenkins.io/doc/book/getting-started/).
	- Configure deployments using bundle [deployment modes](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes).
	- For details about using Azure DevOps and Databricks, see [Continuous integration and delivery on Databricks using Azure DevOps](https://docs.databricks.com/aws/en/dev-tools/ci-cd/azure-devops).
	- For Databricks GitHub Actions examples, see [GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/ci-cd/github).
	- To use Jenkins Pipeline with Databricks, see [CI/CD with Jenkins on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/jenkins).
5. **Test**: Develop and run automated tests to validate your code changes.
	- Use tools like [pytest](https://docs.pytest.org/) to test your integrations.
6. **Run**: Use the Databricks CLI with Declarative Automation Bundles to automate runs in your Databricks workspaces.
	- Run bundle resources using [databricks bundle run](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands#run).
7. **Monitor**: Monitor the performance of your code and production workloads in Databricks using tools such as [jobs monitoring](https://docs.databricks.com/aws/en/jobs/monitor). This helps you identify and resolve any issues that arise in your production environment.

## Available tools   ^[dbxdoc-cicd-on-databricks#s2]

The following tools support CI/CD core principles: version all files and unify asset management, define infrastructure as code, isolate environments, automate testing, and monitor and automate rollbacks.

| Area | Use these tools when you want to… |
| --- | --- |
| [Declarative Automation Bundles](#bundles) | Programmatically define, deploy, and run Databricks resources, including Lakeflow Jobs, Lakeflow pipelines, and MLOps Stacks using CI/CD best practices and flows. |
| [Databricks Terraform provider](https://docs.databricks.com/aws/en/dev-tools/terraform/) | Provision and manage Databricks workspaces and infrastructure using [Terraform](https://www.terraform.io/). For details on when to use the Databricks Terraform provider instead of Declarative Automation Bundles, see [Developer tools use cases](https://docs.databricks.com/aws/en/dev-tools/). |
| [Continuous integration and delivery on Databricks using Azure DevOps](https://docs.databricks.com/aws/en/dev-tools/ci-cd/azure-devops) | Develop a CI/CD pipeline for Databricks that uses Azure DevOps. |
| [GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/ci-cd/github) | Include a GitHub Action developed for Databricks in your CI/CD flow. |
| [Git webhooks for app auto-deploy](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/deploy#automatic-deployments) | Automatically redeploy a Databricks app when you push to its configured Git branch. Databricks registers a webhook (a service hook on Azure DevOps) on the repository, so pushes deploy without a CI/CD workflow. |
| [CI/CD with Jenkins on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/jenkins) | Develop a CI/CD pipeline for Databricks that uses Jenkins. |
| [Orchestrate Lakeflow Jobs with Apache Airflow](https://docs.databricks.com/aws/en/jobs/how-to/use-airflow-with-jobs) | Manage and schedule a data pipeline that uses Apache Airflow. |
| [Service principals for CI/CD](https://docs.databricks.com/aws/en/dev-tools/auth/service-principals) | Use service principals, instead of users, with CI/CD. |
| [Authenticate access to Databricks using OAuth token federation](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-federation) | Use workload identity federation for CI/CD authentication, which eliminates the need for Databricks secrets, making it the most secure way to authenticate to Databricks. |

### Declarative Automation Bundles   ^[dbxdoc-cicd-on-databricks#s3]

[Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/) are the recommended approach to CI/CD on Databricks. Use Declarative Automation Bundles to describe Databricks resources such as jobs and pipelines as source files, and bundle them together with other assets to provide an end-to-end definition of a deployable project. These bundles of files can be source controlled, and you can use external CI/CD automation such as Github Actions to trigger deployments.

Bundles includes many features such as custom templates for enforcing consistency and best practices across your organization, and comprehensive support for deploying the code files and configuration for many Databricks resources. Authoring a bundle requires some knowledge of [bundle configuration syntax](https://docs.databricks.com/aws/en/dev-tools/bundles/settings).

For recommendations on how to use bundles in CI/CD, see [CI/CD workflows on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/flows) and [Developer best practices on Databricks](https://docs.databricks.com/aws/en/developers/best-practices).

## Other tools for source control   ^[dbxdoc-cicd-on-databricks#s4]

As an alternative to applying full CI/CD with Declarative Automation Bundles, Databricks offers options to only source-control and deploy code files and notebooks.

- [Git folder](https://docs.databricks.com/aws/en/repos/ci-cd): Git folders can be used to reflect the state of a remote Git repository. You can create a git folder for production to manage source-controlled source files and notebooks. Then manually pull the Git folder to the latest state, or use external CI/CD tools such as GitHub Actions to pull the Git folder on merge. Use this approach when you don't have access to external CI/CD pipelines.
	This approach works for external orchestrators such as Airflow, but note that only the code files, such as notebooks and dashboard drafts, are in source control. Configurations for jobs or pipelines that run assets in the Git folder and configurations for publishing dashboards are not in source control.
- [Git with jobs](https://docs.databricks.com/aws/en/jobs/git): Git with jobs enables you to configure some job types to use a remote Git repository as the source for code files. When a job run begins, Databricks takes a snapshot of the repository and runs all tasks against that version. This approach only supports limited job tasks, and only code files (notebooks and other files) are source-controlled. Job configurations such as task sequences, compute settings, and schedules are not source controlled, making this approach less suitable for multi-environment, cross-workspace deployments.
- [Git with apps](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/deploy#deploy-git): Databricks Apps can deploy directly from a remote Git repository instead of uploading files to the workspace. You configure the repository on the app and deploy a branch, tag, or commit, so the running app is pinned to a specific commit. Pushes to the configured branch can [automatically redeploy](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/deploy#automatic-deployments) the app. This works with the `databricks apps` CLI or with Declarative Automation Bundles (`git_repository` and `git_source`). For a GitHub Actions example, see [CI/CD for Databricks Apps with GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/cicd-github-actions).

## Liên kết
- [[#Available tools]] **DETAILS** → [[#Declarative Automation Bundles]] — mục con *Declarative Automation Bundles*

## Liên quan
- [[dbx-cicd-with-databricks-git-folders]] — trang gốc có link tới trang *CI/CD with Databricks Git folders*
- [[dbx-declarative-automation-bundles-deployment-modes]] — trang gốc có link tới trang *Declarative Automation Bundles deployment modes*
- [[dbx-github-actions]] — trang gốc có link tới trang *GitHub Actions*
- [[dbx-bundle-command-group]] — trang gốc có link tới trang *bundle command group*
- [[dbx-monitor-lakeflow-jobs]] — trang gốc có link tới trang *Monitor Lakeflow Jobs*
- [[dbx-what-are-declarative-automation-bundles]] — trang gốc có link tới trang *What are Declarative Automation Bundles?*
- [[dbx-declarative-automation-bundles-configuration]] — trang gốc có link tới trang *Declarative Automation Bundles configuration*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-cicd-on-databricks]] (silver) — https://docs.databricks.com/aws/en/dev-tools/ci-cd
