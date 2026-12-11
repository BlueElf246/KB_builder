---
topic: databricks-docs
sources: [dbxdoc-what-are-declarative-automation-bundles#s0-s6]
updated: 2026-11-30
---

# What are Declarative Automation Bundles?

Trang tài liệu chính thức Databricks (AWS): Learn about Declarative Automation Bundles, which enable programmatic management of resources such as Lakeflow Jobs, Lakeflow pipelines, and MLOps stacks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 7 mục, gồm 2 khối code. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Deploy bundle: jobs, pipelines, asset qua các môi trường" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-what-are-declarative-automation-bundles#s0]

Declarative Automation Bundles (formerly known as Databricks Asset Bundles) are a tool to facilitate the adoption of software engineering best practices, including source control, code review, testing, and continuous integration and delivery (CI/CD), for your data and AI projects. Bundles provide a way to include metadata alongside your project's source files and make it possible to describe Databricks resources such as jobs and pipelines as source files. Ultimately a bundle is an end-to-end definition of a project, including how the project should be structured, tested, and deployed. This makes it easier to collaborate on projects during active development.

Your bundle project's collection of source files and metadata is deployed as a single bundle to your target environment. A bundle includes the following parts:

- Required cloud infrastructure and workspace configurations
- Source files, such as notebooks and Python files, that include the business logic
- Definitions and settings for Databricks resources, such as Lakeflow Jobs, Lakeflow pipelines, Dashboards, Model Serving endpoints, MLflow Experiments, and MLflow registered models
- Unit tests and integration tests

The following diagram provides a high-level view of a development and CI/CD pipeline with bundles:

![[bronze/attachments/5312f6f3e653e4991c97dde65e19fff7_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/bundles-cicd-53be5f4860e8ebcedc2702f870290cda.png)

## Video walkthrough   ^[dbxdoc-what-are-declarative-automation-bundles#s1]

This video demonstrates how to work with Declarative Automation Bundles (5 minutes).

![](https://www.youtube.com/watch?v=kpUNTU7iy5M)

## When should I use bundles?   ^[dbxdoc-what-are-declarative-automation-bundles#s2]

Declarative Automation Bundles are an infrastructure-as-code (IaC) approach to managing your Databricks projects. Use them when you want to manage complex projects where multiple contributors and automation are essential, and continuous integration and deployment (CI/CD) are a requirement. Since bundles are defined and managed through YAML templates and files you create and maintain alongside source code, they map well to scenarios where IaC is an appropriate approach.

Some ideal scenarios for bundles include:

- Develop data, analytics, and ML projects in a team-based environment. Bundles can help you organize and manage various source files efficiently. This ensures smooth collaboration and streamlined processes.
- Iterate on ML problems faster. Manage ML pipeline resources (such as training and batch inference jobs) by using ML projects that follow production best practices from the beginning.
- Set organizational standards for new projects by authoring custom bundle templates that include default permissions, service principals, and CI/CD configurations.
- Regulatory compliance: In industries where regulatory compliance is a significant concern, bundles can help maintain a versioned history of code and infrastructure work. This assists in governance and ensures that necessary compliance standards are met.

## How do bundles work?   ^[dbxdoc-what-are-declarative-automation-bundles#s3]

Bundle metadata is defined using YAML files that specify the artifacts, resources, and configuration of a Databricks project. The Databricks CLI can then be used to validate, deploy, and run bundles using these bundle YAML files. You can run bundle projects from IDEs, terminals, or within Databricks directly.

Bundles can be created manually or based on a template. The Databricks CLI provides default templates for simple use cases, but for more specific or complex jobs, you can create custom bundle templates to implement your team's best practices and keep common configurations consistent.

For more details on the configuration YAML used to express Declarative Automation Bundles, see [Declarative Automation Bundles configuration](https://docs.databricks.com/aws/en/dev-tools/bundles/settings).

## What do I need to install to use bundles?   ^[dbxdoc-what-are-declarative-automation-bundles#s4]

Declarative Automation Bundles are a feature of the Databricks CLI. You build bundles locally, then use the Databricks CLI to deploy your bundles to target remote Databricks workspaces and run bundle workflows in those workspaces from the command line.

> [!note]
> If you just want to use bundles in the workspace, you do not need to install the Databricks CLI. See [Collaborate on bundles in the workspace](https://docs.databricks.com/aws/en/dev-tools/bundles/workspace).

To build, deploy, and run bundles in your Databricks workspaces:

- Your remote Databricks workspaces must have workspace files enabled. If you're using Databricks Runtime version 11.3 LTS or above, this feature is enabled by default.
- You must install the Databricks CLI, version v0.218.0 or above. To install or update the Databricks CLI, see [Install or update the Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/install).
	Databricks recommends that you regularly update to the latest version of the CLI to take advantage of [new bundle features](https://docs.databricks.com/aws/en/release-notes/dev-tools/bundles). To find the version of the Databricks CLI that is installed, run the following command:
	```sh
	databricks --version
	```
- You have configured the Databricks CLI to access your Databricks workspaces. Databricks recommends configuring access using OAuth user-to-machine (U2M) authentication, which is described in [Configure access to your workspace](https://docs.databricks.com/aws/en/dev-tools/cli/tutorial#auth). Other authentication methods are described in [Authentication for Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/authentication).

## How do I get started with bundles?   ^[dbxdoc-what-are-declarative-automation-bundles#s5]

The fastest way to start local bundle development is using a bundle project template. Create your first bundle project using the Databricks CLI [bundle init command](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands#init). This command presents a choice of Databricks-provided default bundle templates and asks a series of questions to initialize project variables.

```sh
databricks bundle init
```

Creating your bundle is the first step in the [lifecycle of a bundle](https://docs.databricks.com/aws/en/dev-tools/bundles/work-tasks#lifecycle). Next, develop your bundle by defining bundle settings and resources in the `databricks.yml` and resource [configuration files](https://docs.databricks.com/aws/en/dev-tools/bundles/settings). Finally, [validate](https://docs.databricks.com/aws/en/dev-tools/bundles/work-tasks#validate) and [deploy](https://docs.databricks.com/aws/en/dev-tools/bundles/work-tasks#deploy) your bundle, then [run your workflows](https://docs.databricks.com/aws/en/dev-tools/bundles/work-tasks#run).

> [!tip]
> Bundle configuration examples can be found in [Bundle configuration examples](https://docs.databricks.com/aws/en/dev-tools/bundles/examples) and the [Bundle examples repository in GitHub](https://github.com/databricks/bundle-examples).

## Next steps   ^[dbxdoc-what-are-declarative-automation-bundles#s6]

- Create a bundle that deploys a notebook to a Databricks workspace and then runs that deployed notebook in a Databricks job or pipeline. See [Develop a job with Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/jobs-tutorial) and [Develop pipelines with Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/pipelines-tutorial).
- Create a bundle that deploys and runs an MLOps Stack. See [Declarative Automation Bundles for MLOps Stacks](https://docs.databricks.com/aws/en/dev-tools/bundles/mlops-stacks).
- Kick off a bundle deployment as part of a CI/CD (continuous integration/continuous deployment) workflow in GitHub. See [Run a CI/CD workflow with a bundle that runs a pipeline update](https://docs.databricks.com/aws/en/dev-tools/ci-cd/github#bundle).
- Create a bundle that builds, deploys, and calls a Python wheel file. See [Build a Python wheel file using Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/python-wheel).
- Generate configuration in your bundle for a job or other resource in your workspace, then bind it to the resource in the workspace so that configuration stays in sync. See [databricks bundle generate](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands#generate) and [databricks bundle deployment bind](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands#bind).
- Create and deploy a bundle in the workspace. See [Collaborate on bundles in the workspace](https://docs.databricks.com/aws/en/dev-tools/bundles/workspace).
- Create a custom template that you and others can use to create a bundle. A custom template might include default permissions, service principals, and custom CI/CD configuration. See [Declarative Automation Bundles project templates](https://docs.databricks.com/aws/en/dev-tools/bundles/templates).
- Migrate from dbx to Declarative Automation Bundles. See [Migrate from dbx to bundles](https://docs.databricks.com/aws/en/archive/dev-tools/dbx/dbx-migrate).
- Discover the latest major new features released for Declarative Automation Bundles. See [Declarative Automation Bundles feature release notes](https://docs.databricks.com/aws/en/release-notes/dev-tools/bundles).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-declarative-automation-bundles-configuration]] — trang gốc có link tới trang *Declarative Automation Bundles configuration*
- [[dbx-bundle-command-group]] — trang gốc có link tới trang *bundle command group*
- [[dbx-develop-a-job-with-declarative-automation-bundles]] — trang gốc có link tới trang *Develop a job with Declarative Automation Bundles*
- [[dbx-develop-pipelines-with-declarative-automation-bundles]] — trang gốc có link tới trang *Develop pipelines with Declarative Automation Bundles*
- [[dbx-github-actions]] — trang gốc có link tới trang *GitHub Actions*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-what-are-declarative-automation-bundles]] (silver) — https://docs.databricks.com/aws/en/dev-tools/bundles
