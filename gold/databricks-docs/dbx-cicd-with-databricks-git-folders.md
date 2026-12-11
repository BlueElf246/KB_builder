---
topic: databricks-docs
sources: [dbxdoc-cicd-with-databricks-git-folders#s0-s4]
updated: 2026-11-30
---

# CI/CD with Databricks Git folders

Trang tài liệu chính thức Databricks (AWS): Learn how to use Databricks Git folders in CI/CD workflows. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 1 khối code. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Git folders: branch, commit, push, pull request trong workspace UI" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-cicd-with-databricks-git-folders#s0]

Use Databricks Git folders in your CI/CD flows to keep work in source control and integrate it with your data engineering workflows. For a broader overview of CI/CD with Databricks, see [CI/CD on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/).

## Usage flows   ^[dbxdoc-cicd-with-databricks-git-folders#s1]

Automation for Git folders centers on initial folder configuration and on the Databricks [Repos REST API](https://docs.databricks.com/api/workspace/repos) for automating Git operations from Databricks jobs. Before you build automation:

- Review the remote Git repositories you will use.
- Choose the right repos and branches for each stage (development, integration, staging, production).

There are three main flows:

- **Admin flow**: A Databricks workspace admin creates top-level folders to host production Git folders. The admin clones a repository and branch when creating each folder and can name them by purpose (for example, "Production", "Test", or "Staging"). See [Create a production Git folder](#production-folder).
- **User flow**: A user creates a Git folder under `/Workspace/Users/<email>/` from a remote repository, works on a user-specific branch, and pushes commits to the remote. See [Collaborate using Git folders](#collaborate).
- **Merge flow**: After pushing from a Git folder, users open pull requests (PRs). When a PR is merged, automation can pull changes into production Git folders using the Databricks Repos API.

## Collaborate using Git folders   ^[dbxdoc-cicd-with-databricks-git-folders#s2]

Collaborate with others by pulling and pushing changes from the Databricks UI. A common pattern is to use a feature or development branch to aggregate work.

To collaborate on a feature branch:

1. [Clone your existing Git repository to your Databricks workspace](https://docs.databricks.com/aws/en/repos/git-operations-with-repos#clone-repo).
2. In the Git folders UI, [create a feature branch](https://docs.databricks.com/aws/en/repos/git-operations-with-repos#create-a-new-branch) from the main branch. You can use multiple feature branches as needed.
3. Edit Databricks notebooks and other files in the repo.
4. [Commit and push your changes](https://docs.databricks.com/aws/en/repos/git-operations-with-repos#commit-push) to the remote repository.
5. Other contributors can clone the repo into their own user folder. They work on a branch, change notebooks and files in the Git folder, then [commit and push](https://docs.databricks.com/aws/en/repos/git-operations-with-repos#commit-push) to the remote.
6. When ready, create a PR on your Git provider, review with your team, and merge into the deployment branch.

> [!note]
> Databricks recommends that each developer work on their own branch. For resolving merge conflicts, see [Resolve merge conflicts](https://docs.databricks.com/aws/en/repos/git-operations-with-repos#merge-conflicts).

## Choose a CI/CD approach   ^[dbxdoc-cicd-with-databricks-git-folders#s3]

Databricks recommends [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/) to package and deploy CI/CD workflows. If you prefer to deploy only code into the workspace, you can use a production Git folder instead. For a broader CI/CD overview, see [CI/CD on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/).

> [!tip]
> Define resources such as jobs and pipelines in source using bundles, then create, deploy, and manage them in workspace Git folders. See [Collaborate on bundles in the workspace](https://docs.databricks.com/aws/en/dev-tools/bundles/workspace).

## Create a production Git folder   ^[dbxdoc-cicd-with-databricks-git-folders#s4]

Production Git folders are different from user-level Git folders under `/Workspace/Users/`. User-level folders are local checkouts where users develop and push changes. Production Git folders are created by admins outside user folders, hold deployment branches, and are the source for automated workflows. They should be updated only by automation when PRs are merged into deployment branches. Restrict production Git folders to run-only access for most users. Allow only admins and Databricks service principals to edit them.

![[bronze/attachments/2993379b5fe68d97dc674b8bc721805b_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/add-production-folder1-eb61ffa871d74cda40cf554beb9ab522.png)

To create a production Git folder:

1. Choose the Git repository and branch for deployment.
2. Create or use a service principal and configure a Git credential so it can access that repository.
3. Create a Databricks Git folder for the repo and branch in a subfolder under **Workspace** (for example, per project, team, or stage).
4. Select the folder, then **Share** (or right-click **Share (Permissions)** in the Workspace tree).
5. Assign permissions levels:
	- **Can Run** for project users who need to run workflows.
	- **Can Run** for any Databricks service principal that runs automation against this folder.
	- Optionally **Can View** for all workspace users to support discovery and sharing.
	![[bronze/attachments/9cf28b25f5121d27ebbcd64420c2170b_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/add-production-folder2-a9b7cca8b543671ccec1cacaa4387585.png)
6. Click **Add**.
7. Keep the production Git folder in sync with the remote branch using one of these options:
	- **External CI/CD**: Use tools such as GitHub Actions to pull the latest commits when a PR is merged into the deployment branch. For an example, see [Run a CI/CD workflow that updates a Git folder](https://docs.databricks.com/aws/en/dev-tools/ci-cd/github#git-folder).
	- **Scheduled job**: If external CI/CD isn't available, run a scheduled job that updates the Git folder. Use a simple notebook that runs on a schedule:
	```python
	from databricks.sdk import WorkspaceClient
	w = WorkspaceClient()
	w.repos.update(w.workspace.get_status(path="<git-folder-workspace-full-path>").object_id, branch="<branch-name>")
	```

For more information about automating with the Repos API, see the [Databricks REST API documentation for Repos](https://docs.databricks.com/api/workspace/repos).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-cicd-on-databricks]] — trang gốc có link tới trang *CI/CD on Databricks*
- [[dbx-create-and-manage-git-folders]] — trang gốc có link tới trang *Create and manage Git folders*
- [[dbx-what-are-declarative-automation-bundles]] — trang gốc có link tới trang *What are Declarative Automation Bundles?*
- [[dbx-github-actions]] — trang gốc có link tới trang *GitHub Actions*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-cicd-with-databricks-git-folders]] (silver) — https://docs.databricks.com/aws/en/repos/ci-cd
