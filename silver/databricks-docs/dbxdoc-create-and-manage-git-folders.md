---
doc_id: dbxdoc-create-and-manage-git-folders
title: "Create and manage Git folders"
bronze: "bronze/databricks-docs-de-associate/Create and manage Git folders.md"
bronze_sha1: 4a8fde33919c
source_url: https://docs.databricks.com/aws/en/repos/git-operations-with-repos
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Create and manage Git folders

Trang tài liệu chính thức Databricks (AWS). Learn how to create and manage Databricks Git folders, including cloning repositories, branching, committing, pushing, and more. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Git folders: branch, commit, push, pull request trong workspace UI" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose, table | This page describes how to create Databricks Git folders and perform common Git operations, including cloning, branching, committing, and pushing. Contains table columns Setup and configuration, Daily workflow, Advanced operations. | [[dbx-create-and-manage-git-folders#Giới thiệu]] |
| s1 | Clone a repo | L21-28 | prose, callout | When you clone a remote repository, Databricks creates a Git folder in your workspace that contains the repo contents and tracks changes. | [[dbx-create-and-manage-git-folders#Clone a repo]] |
| s2 | › Clone from the UI | L29-41 | list, table | In the sidebar, select Workspace and browse to the folder where you want to create the Git repo clone. Contains table columns Field, Description. | [[dbx-create-and-manage-git-folders#Clone from the UI]] |
| s3 | › Clone from the web terminal | L42-57 | prose, list, code:bash×2 | You can also create Git folders with CLI access directly from the web terminal: Access the web terminal. Contains code bash×2. | [[dbx-create-and-manage-git-folders#Clone from the web terminal]] |
| s4 | Use Git CLI commands | L58-70 | prose, list, callout | This feature is in Public Preview. | [[dbx-create-and-manage-git-folders#Use Git CLI commands]] |
| s5 | › Git CLI compute requirements | L71-87 | prose, table, callout | The required compute depends on how you use a CLI-enabled Git folder: To enable serverless compute, see Connect to serverless compute. Contains table columns Operation, Compute requirement. | [[dbx-create-and-manage-git-folders#Git CLI compute requirements]] |
| s6 | › When does a Git folder get Git CLI access? | L88-100 | prose, list | When you create a Git folder from the UI, Databricks enables Git CLI access automatically if your workspace is eligible. | [[dbx-create-and-manage-git-folders#When does a Git folder get Git CLI access?]] |
| s7 | › Create a Git folder with Git CLI access | L101-122 | prose, list, code:bash | To create a Git folder with CLI access: If you use the UI, Databricks creates the Git folder with Git CLI access automatically when your workspace is eligible. Contains code bash. | [[dbx-create-and-manage-git-folders#Create a Git folder with Git CLI access]] |
| s8 | › Git CLI limitations | L123-129 | prose, list | Git folders with CLI access have the following limitations: Git URL allowlists apply to Git operations that you run from the Databricks UI, but aren't enforced for Git commands that you run directly with the Git CLI. | [[dbx-create-and-manage-git-folders#Git CLI limitations]] |
| s9 | › Troubleshoot Git CLI operations | L130-135 | list | Git operations are disabled in the workspace UI: Serverless compute isn't enabled in your workspace. | [[dbx-create-and-manage-git-folders#Troubleshoot Git CLI operations]] |
| s10 | Access the Git dialog | L136-162 | prose, list, image | Access the Git dialog from a notebook or from the Databricks Git folders browser. | [[dbx-create-and-manage-git-folders#Access the Git dialog]] |
| s11 | Create a new branch | L163-174 | prose, list, image | To create a new branch: Open the Git dialog. | [[dbx-create-and-manage-git-folders#Create a new branch]] |
| s12 | Switch to a different branch | L175-190 | prose, callout, image | To check out a different branch, use the branch dropdown in the Git dialog: Uncommitted changes on the current branch carry over and show as uncommitted changes on the new branch, if the uncommitted changes don't… | [[dbx-create-and-manage-git-folders#Switch to a different branch]] |
| s13 | Commit and push changes | L191-204 | prose, callout, image | When you add new notebooks or files, or make changes to existing notebooks or files, the Git folder UI highlights the changes. | [[dbx-create-and-manage-git-folders#Commit and push changes]] |
| s14 | Author in a Git folder while acting as a role | L205-213 | prose, table | With RBAC, you assume a role to access data scoped to that role. Contains table columns Approach, Commits attributed to, Trade-off. | [[dbx-create-and-manage-git-folders#Author in a Git folder while acting as a role]] |
| s15 | › Commit with your user identity | L214-235 | prose, list | In this approach you commit with your personal Git credential, so your Git provider attributes commits to you. | [[dbx-create-and-manage-git-folders#Commit with your user identity]] |
| s16 | › Commit as the role | L236-248 | prose, list | In this approach you clone, author, and commit all while acting as the role. | [[dbx-create-and-manage-git-folders#Commit as the role]] |
| s17 | Pull changes | L249-255 | prose, callout | To pull changes from the remote Git repository, click Pull in the Git operations dialog. | [[dbx-create-and-manage-git-folders#Pull changes]] |
| s18 | Collaborate in Git folders | L256-270 | prose, list | Databricks Git folders behave as embedded Git clients in your workspace, letting you collaborate through Git-based source control and versioning. | [[dbx-create-and-manage-git-folders#Collaborate in Git folders]] |
| s19 | Merge branches | L271-279 | prose, list | The merge function in Databricks Git folders uses git merge to combine the commit history from one branch into another. | [[dbx-create-and-manage-git-folders#Merge branches]] |
| s20 | Resolve merge conflicts | L280-292 | prose, list, image | Merge conflicts occur when Git can't automatically reconcile changes to the same lines of a file from different sources, such as during a pull, rebase, or merge operation. | [[dbx-create-and-manage-git-folders#Resolve merge conflicts]] |
| s21 | › Manually resolve conflicts | L293-303 | prose, image | Manual conflict resolution lets you determine which conflicting lines to accept. | [[dbx-create-and-manage-git-folders#Manually resolve conflicts]] |
| s22 | Rebase a branch | L304-312 | prose, list | The rebase function in Databricks Git folders uses git rebase to integrate changes from one branch into another by reapplying your commits on top of the target branch, creating a linear history. | [[dbx-create-and-manage-git-folders#Rebase a branch]] |
| s23 | Reset a branch | L313-318 | prose | Perform a Git reset from the Git folders UI. | [[dbx-create-and-manage-git-folders#Reset a branch]] |
| s24 | › Reset to a remote branch | L319-336 | prose, list, callout, image | With git reset in this scenario: You reset your selected branch (for example, feature_a) to a different branch (for example, main). | [[dbx-create-and-manage-git-folders#Reset to a remote branch]] |
| s25 | Configure sparse checkout mode | L337-347 | prose, list, image | Sparse checkout is a client-side setting that allows you to clone and work with only a subset of the remote repository's directories in Databricks. | [[dbx-create-and-manage-git-folders#Configure sparse checkout mode]] |
| s26 | › How cone patterns work | L348-367 | prose, callout, image | To understand how cone patterns work in sparse checkout mode, see the following diagram representing the remote repository structure. | [[dbx-create-and-manage-git-folders#How cone patterns work]] |
| s27 | › Modify sparse checkout settings | L368-378 | prose, list | After you create a repo, edit the sparse checkout cone pattern from Settings > Advanced > Cone patterns. | [[dbx-create-and-manage-git-folders#Modify sparse checkout settings]] |
| s28 | › Make changes with sparse checkout | L379-384 | prose | Edit existing files and commit and push them from the Git folder. | [[dbx-create-and-manage-git-folders#Make changes with sparse checkout]] |
| s29 | › Sparse checkout limitations | L385-389 | list | Sparse checkout doesn't work for Azure DevOps repositories larger than 4 GB. | [[dbx-create-and-manage-git-folders#Sparse checkout limitations]] |
| s30 | Manage Git folders programmatically | L390-393 | prose | To manage Git folders using the API, see the Repos API reference. | [[dbx-create-and-manage-git-folders#Manage Git folders programmatically]] |
| s31 | Delete a Git folder | L394-400 | prose, list | To remove a Git folder from your workspace: Right-click the Git folder and select Move to Trash. | [[dbx-create-and-manage-git-folders#Delete a Git folder]] |
| s32 | Next steps | L401-406 | list | Set up authentication to connect Databricks to your Git provider. | [[dbx-create-and-manage-git-folders#Next steps]] |
