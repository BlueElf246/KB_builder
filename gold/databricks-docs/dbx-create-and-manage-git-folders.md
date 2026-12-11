---
topic: databricks-docs
sources: [dbxdoc-create-and-manage-git-folders#s0-s32]
updated: 2026-11-30
---

# Create and manage Git folders

Trang tài liệu chính thức Databricks (AWS): Learn how to create and manage Databricks Git folders, including cloning repositories, branching, committing, pushing, and more. Bài giữ nguyên nội dung gốc (tiếng Anh) của 33 mục, gồm 3 khối code. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Git folders: branch, commit, push, pull request trong workspace UI" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-create-and-manage-git-folders#s0]

This page describes how to create Databricks Git folders and perform common Git operations, including cloning, branching, committing, and pushing.

This guide covers the following Git operations:

| **Setup and configuration** | **Daily workflow** | **Advanced operations** |
| --- | --- | --- |
| - [Clone a repo](#clone-repo) - [Use the Git CLI](#use-git-cli) - [Access the Git dialog](#open-the-git-dialog) | - [Create a new branch](#create-a-new-branch) - [Switch to a different branch](#switch-branch) - [Commit and push changes](#commit-push) - [Pull changes](#pull-changes) - [Collaborate in Git folders](#best-practices) | - [Merge branches](#merge-branches) - [Resolve merge conflicts](#merge-conflicts) - [Rebase a branch](#rebase) - [Reset a branch](#reset) - [Configure sparse checkout](#sparse) - [Delete a Git folder](#trash-repo) |

## Clone a repo   ^[dbxdoc-create-and-manage-git-folders#s1]

When you clone a remote repository, Databricks creates a Git folder in your workspace that contains the repo contents and tracks changes. You can create Git folders using the Databricks UI or the web terminal.

> [!note]
> - You must have `CAN MANAGE` permission on the parent folder where you want to create the Git folder.
> - Your workspace must have Git credentials configured. See [Connect your Git provider to Databricks](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider).

### Clone from the UI   ^[dbxdoc-create-and-manage-git-folders#s2]

1. In the sidebar, select **Workspace** and browse to the folder where you want to create the Git repo clone.
2. Click **Create** > **Git folder**.
3. In the **Create Git folder** dialog, provide the following information:
	| Field | Description |
	| --- | --- |
	| Git repository URL | The URL of the Git repository you want to clone, in the format `https://example.com/organization/project.git`. |
	| Git provider | The Git provider for the repository you want to clone. |
	| Git folder name | The name of the folder in your workspace that contains the contents of the cloned repo. |
	| Sparse checkout mode | Whether to use [sparse checkout](#sparse), which clones only a subset of your repository's directories using a cone pattern. This is useful if your repository exceeds the [size limits](https://docs.databricks.com/aws/en/repos/limits). |
4. Click **Create Git folder**. The remote repository contents are cloned to your workspace, and you can start working with supported Git operations. When your workspace is eligible, the Git folder is created with [Git CLI access](#use-git-cli) automatically. See [When does a Git folder get Git CLI access?](#cli-eligibility).

### Clone from the web terminal   ^[dbxdoc-create-and-manage-git-folders#s3]

You can also create Git folders with CLI access directly from the web terminal:

1. Access the web terminal. See [Run shell commands in Databricks web terminal](https://docs.databricks.com/aws/en/compute/web-terminal).
2. Navigate to the parent directory in `/Workspace`:
	```bash
	cd /Workspace/Users/<your-email>/<project>
	```
3. Clone your repository:
	```bash
	git clone <remote-url>
	```
	The `git clone` command uses the Git credentials configured in your workspace. See [Connect your Git provider to Databricks](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider).
4. Refresh your browser to see the new folder in the workspace file browser.

## Use Git CLI commands   ^[dbxdoc-create-and-manage-git-folders#s4]

> [!preview]
> This feature is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types). Workspace admins can control access to **Git CLI support for Git folders** from the **Previews** page. See [Manage Databricks previews](https://docs.databricks.com/aws/en/admin/workspace-settings/manage-previews).

Git folders with Git CLI access let you run standard Git commands on serverless compute, from a notebook, the web terminal, or Genie Code. You can:

- Run any Git command including `git stash`, `git push --force`, and `git rebase -i`.
- Integrate linting and code scanning with pre-commit hooks.
- Work with repositories that exceed the 2 GB memory and 4 GB disk limits of standard Git folders.
- Use Git submodules and Large File Storage (LFS).
- Stage multiple commits locally before pushing to the remote repository.

### Git CLI compute requirements   ^[dbxdoc-create-and-manage-git-folders#s5]

The required compute depends on how you use a CLI-enabled Git folder:

| Operation | Compute requirement |
| --- | --- |
| Create a Git folder with CLI access from the UI | [serverless compute](https://docs.databricks.com/aws/en/compute/serverless/) |
| Run Git operations from the Git folders UI (pull, push, commit) | [serverless compute](https://docs.databricks.com/aws/en/compute/serverless/) |
| Run Git CLI commands from a notebook, the web terminal, or Genie Code | [serverless compute](https://docs.databricks.com/aws/en/compute/serverless/) (environment version 5 or above) or classic compute (Databricks Runtime 17.0 or above) |

To enable serverless compute, see [Connect to serverless compute](https://docs.databricks.com/aws/en/compute/serverless/).

If your Git provider requires private network connectivity, see [Configure network connectivity](https://docs.databricks.com/aws/en/repos/repos-setup#network-connectivity).

> [!note]
> You can also run Git CLI commands from an IDE or terminal connected to Databricks compute over an [SSH tunnel](https://docs.databricks.com/aws/en/dev-tools/ssh-tunnel). This meets the compute requirement for Git CLI commands in the terminal.

### When does a Git folder get Git CLI access?   ^[dbxdoc-create-and-manage-git-folders#s6]

When you create a Git folder from the [UI](#clone-ui), Databricks enables Git CLI access automatically if your workspace is eligible. If your workspace isn't eligible, Databricks creates a standard Git folder instead, and you can still perform Git operations from the Git folders UI.

A Git folder that you create from the UI gets Git CLI access when all of the following are true:

- The Git CLI preview is enabled for your workspace. Workspace admins control this from the **Previews** page. See [Manage Databricks previews](https://docs.databricks.com/aws/en/admin/workspace-settings/manage-previews).
- Serverless compute is available in your workspace. See [Connect to serverless compute](https://docs.databricks.com/aws/en/compute/serverless/).
- Databricks can reach your Git provider from serverless compute. Databricks verifies connectivity before it clones the repository. If your Git provider requires private network connectivity, see [Configure network connectivity](https://docs.databricks.com/aws/en/repos/repos-setup#network-connectivity).
- During Public Preview, repositories are limited to 10,000 files. Repositories that exceed this limit clone as standard Git folders instead.

Git folders that you clone from the [web terminal](#clone-terminal) always have Git CLI access.

### Create a Git folder with Git CLI access   ^[dbxdoc-create-and-manage-git-folders#s7]

To create a Git folder with CLI access:

- If you use the [UI](#clone-ui), Databricks creates the Git folder with Git CLI access automatically when your workspace is eligible. See [When does a Git folder get Git CLI access?](#cli-eligibility). If your workspace isn't eligible, Databricks creates a standard Git folder instead.
- If you use the [web terminal](#clone-terminal), any repository that you clone has Git CLI access automatically.

After you create a Git folder with CLI access, run any standard Git command from the web terminal. To open a web terminal, see [Launch the web terminal](https://docs.databricks.com/aws/en/compute/web-terminal#launch).

```bash
cd /Workspace/Users/<your-email>/<project>/my-repo

# Interactive rebase
git rebase -i main

# Stash uncommitted changes
git stash

# Work with submodules
git submodule update --init --recursive
```

### Git CLI limitations   ^[dbxdoc-create-and-manage-git-folders#s8]

Git folders with CLI access have the following limitations:

- [Git URL allowlists](https://docs.databricks.com/aws/en/repos/repos-setup#allow-lists) apply to Git operations that you run from the Databricks UI, but aren't enforced for Git commands that you run directly with the Git CLI.
- Git folders with Git CLI access aren't returned by the [List Repos API](https://docs.databricks.com/api/workspace/repos/list).

### Troubleshoot Git CLI operations   ^[dbxdoc-create-and-manage-git-folders#s9]

- **Git operations are disabled in the workspace UI**: Serverless compute isn't enabled in your workspace. You can still run Git commands from the web terminal. To enable serverless compute, see [Connect to serverless compute](https://docs.databricks.com/aws/en/compute/serverless/).
- **Terminal prompts you to select a credential**: Git CLI operations use your stored workspace [Git credentials](https://docs.databricks.com/aws/en/repos/repos-setup#multiple-gits) automatically. Databricks infers the Git provider from the remote URL and uses the [default credential](https://docs.databricks.com/aws/en/repos/repos-setup#default-credentials) for that provider. If Databricks can't identify a single credential to use, you're prompted to select one. To avoid the prompt, set the `DB_GIT_CREDENTIAL_NAME` environment variable to the name of the credential you want to use. Databricks remembers the credential you use for a repository and reuses it.
- **Git operations fail with permission errors**: Verify that you have `CAN MANAGE` permission on the parent folder and that your workspace Git credentials are valid. See [Connect your Git provider to Databricks](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider).

## Access the Git dialog   ^[dbxdoc-create-and-manage-git-folders#s10]

Access the Git dialog from a notebook or from the Databricks Git folders browser.

- From a notebook, click the button next to the notebook name that identifies the current Git branch.
	![[bronze/attachments/428731d30dfa7eedd14c64b8271e1602_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/toolbar-007849e85d424ddf62a22e451d112c68.png)
- From the Databricks Git folders browser, click **Git** beside the repo name.

A full-screen dialog appears where you can perform Git operations.

![[bronze/attachments/2aa6c7bf74947baaaca56dd9a32ae4e7_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-folder-ui1-1314c0b409b264609ca019dc28e81d54.png)

1. Your current working branch. You can select other branches here. If other users have access to this Git folder, changing the branch also changes the branch for them if they share the same workspace. See a recommended [best practice](#best-practices) to avoid this problem.
2. Create a new branch.
3. File assets and subfolders checked into your current branch.
4. Show the current branch history.
5. Pull content from the remote Git repository.
6. Add a commit message and optional expanded description for your changes.
7. Commit your work to the working branch and push the updated branch to the remote Git repository.

Click the **Kebab menu icon.** kebab menu to choose from additional Git branch operations, such as a hard reset, merge, or rebase.

![[bronze/attachments/6d822ba26eaa0f544fd297f50b291fdc_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-folder-ui2-97077b7dda58cbd3cfc8990a8818f0ce.png)

## Create a new branch   ^[dbxdoc-create-and-manage-git-folders#s11]

To create a new branch:

1. Open the [Git dialog](#open-the-git-dialog).
2. Click **Create Branch**.
3. Enter a name for the new branch and select the base branch.
4. Click **Create**.

![[bronze/attachments/b57a7fbbfa57f379b18bd6baa53bb3c1_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-dialog-new-branch-bdeefe3585ef2e47f9f12a235ea6bea4.png)

## Switch to a different branch   ^[dbxdoc-create-and-manage-git-folders#s12]

To check out a different branch, use the branch dropdown in the Git dialog:

![[bronze/attachments/38c5987fedb99afb52093d6152833e87_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-repos-switch-branch-dialog-460305cff76bbe733ca156d5a1169297.png)

Uncommitted changes on the current branch carry over and show as uncommitted changes on the new branch, if the uncommitted changes don't conflict with code on the new branch. Discard the changes before or after branch switches if you don't intend to carry over the uncommitted changes.

The local version of a branch can remain present in the associated Git folder for up to 30 days after you delete the remote branch. To completely remove a local branch in a Git folder, delete the repository.

> [!important]
> Switching branches might delete workspace assets when the new branch doesn't contain these assets. Switching back to the current branch recreates the deleted assets with new IDs and URLs. This change can't be reversed.
> 
> If you shared or bookmarked assets from a Git folder, verify the asset exists on the new branch before switching.

## Commit and push changes   ^[dbxdoc-create-and-manage-git-folders#s13]

When you add new notebooks or files, or make changes to existing notebooks or files, the Git folder UI highlights the changes.

![[bronze/attachments/4575205958df30289afc95fc9b2dbc24_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-commit-push-3e3acc438be0b1b47c7a4540f5cca854.png)

Add a required commit message for the changes, and click **Commit & Push** to push the changes to the remote Git repository.

If you don't have permission to commit to the default branch, create a new branch and use your Git provider's interface to create a pull request and merge it into the default branch.

> [!note]
> Notebook outputs aren't included in commits by default when notebooks are saved in source file formats (`.py`, `.scala`, `.sql`, `.r`). For information on committing notebook outputs using the IPYNB format, see [Control IPYNB notebook output artifact commits](https://docs.databricks.com/aws/en/notebooks/notebook-format#notebook-outputs-commit).

## Author in a Git folder while acting as a role   ^[dbxdoc-create-and-manage-git-folders#s14]

With [RBAC](https://docs.databricks.com/aws/en/security/auth/rbac/), you [assume a role](https://docs.databricks.com/aws/en/security/auth/rbac/switch-roles) to access data scoped to that role. To author code that reads that data, you assume the role so its data access is in effect, then commit your changes. You can commit either as your own user identity or as the role. The choice determines how your Git provider attributes commits, traded off against how much setup the workflow requires. Both depend on the [role's Git credential](https://docs.databricks.com/aws/en/repos/repos-setup#group-credential).

| Approach | Commits attributed to | Trade-off |
| --- | --- | --- |
| [Commit with your user identity](#author-role-user) | You, individually. | More setup: you share the Git folder so it is reachable under both identities, and switch back to your user identity to commit. Works with a read-only role credential. |
| [Commit as the role](#author-role-group) | The role. | Simpler: you stay acting as the role and don't share a folder. Commits carry the role's Git identity, and the role's Git credential must have write access and is shared by everyone who assumes the role. |

### Commit with your user identity   ^[dbxdoc-create-and-manage-git-folders#s15]

In this approach you commit with your personal Git credential, so your Git provider attributes commits to you. You assume the role only to author against the data the role can access, then switch back to your user identity to commit. Because you author while acting as the role but commit as your user identity, the Git folder must be reachable under both identities. Set this up in one of two ways, which differ in who owns the folder and which direction you share it.

**Option 1: Clone in your home folder and share it with the role**

1. As your user identity (do not assume the role), clone the repository into a Git folder in your home folder (`/Workspace/Users/<your-username>/...`). See [Clone a repo](#clone-repo). The clone uses your personal Git credential, and you own the folder. The role does not need its own Git credential for this option.
2. Grant the role access to the folder (**Can Run**, or **Can Edit** if the role needs to modify files) so you can work in it while acting as the role.
3. [Assume the role](https://docs.databricks.com/aws/en/security/auth/rbac/switch-roles), then make your changes in the folder. The role's data access is in effect.
4. Switch back to your user identity, then [commit and push](#commit-push). The commit uses your personal `git_username` and `git_email`.

Because you share the folder from your user identity to the role, [workspace asset sharing controls](https://docs.databricks.com/aws/en/security/auth/rbac/sharing-controls) do not affect this option. Those controls restrict only a role from sharing assets outward.

**Option 2: Clone in the role's home folder and share it with your user identity**

1. [Assume the role](https://docs.databricks.com/aws/en/security/auth/rbac/switch-roles) and clone the repository into a Git folder in the role's home folder. The clone uses the role's Git credential, which must have at least read access.
2. While acting as the role, grant your user identity access to the folder (**Can Edit**).
3. Make your changes while acting as the role. The role's data access is in effect.
4. Switch back to your user identity. Because you granted your user access, you can reach the folder, so [commit and push](#commit-push) with your personal credential. The commit uses your personal `git_username` and `git_email`.

Because the role shares the folder outward to your user identity, this option does not work if the role is on the [workspace asset sharing controls](https://docs.databricks.com/aws/en/security/auth/rbac/sharing-controls) deny list. Use option 1 for those roles.

### Commit as the role   ^[dbxdoc-create-and-manage-git-folders#s16]

In this approach you clone, author, and commit all while acting as the role. This is the simplest workflow: you don't share a folder or switch identities to commit. It requires the [role's Git credential](https://docs.databricks.com/aws/en/repos/repos-setup#group-credential) to have write access, because the workspace UI commits and pushes in a single action.

1. [Assume the role](https://docs.databricks.com/aws/en/security/auth/rbac/switch-roles).
2. Clone the repository into a Git folder. Because you are acting as the role, the clone uses the role's Git credential.
3. Make your changes, then [commit and push](#commit-push). The commit uses the role's `git_username` and `git_email`.

Weigh these implications before choosing this approach:

- **Attribution is at the role level.** Commits in your Git provider show the role's Git identity, not the individual author. Databricks audit logs record both `identity_metadata.run_as` (the role) and `identity_metadata.run_by` (you) for commits made through the workspace UI. This does not apply to raw Git commits run from the [Git CLI in a web terminal](#use-git-cli), which Databricks does not attribute to an individual user.
- **The role's Git credential is shared and write-enabled.** Everyone who assumes the role uses the same credential to push, so a leaked or misused token can push, delete branches, or author commits under the role's identity. Because of this, Databricks recommends a read-only group Git credential and the [commit with your user identity](#author-role-user) approach. Use write-enabled credentials only when you accept these trade-offs. See [Token permissions](https://docs.databricks.com/aws/en/repos/repos-setup#group-credential-permissions). Scope the credential to only the repositories the role needs.

## Pull changes   ^[dbxdoc-create-and-manage-git-folders#s17]

To pull changes from the remote Git repository, click **Pull** in the Git operations dialog. Notebooks and other files update automatically to the latest version in your remote Git repository. If the changes pulled from the remote repo conflict with your local changes in Databricks, resolve the [merge conflicts](#merge-conflicts).

> [!important]
> Git operations that pull upstream changes clear the notebook state. See [Incoming changes clear the notebook state](https://docs.databricks.com/aws/en/repos/limits#incoming-changes-clear-notebook-state).

## Collaborate in Git folders   ^[dbxdoc-create-and-manage-git-folders#s18]

Databricks Git folders behave as embedded Git clients in your workspace, letting you collaborate through Git-based source control and versioning. For effective team collaboration:

- Each team member has their own Git folder mapped to the remote Git repository, where they work in their own development branch.
- Only one user performs Git operations on each Git folder. Multiple users performing Git operations on the same folder can cause branch management issues, such as one user unintentionally switching branches for everyone.

To share your Git folder configuration with a collaborator:

1. Click **Share**.
2. Click **Copy link to create Git folder**.
3. Send the URL to your collaborator.
4. When your collaborator opens the URL, they see a dialog pre-populated with your Git folder configuration.
5. They click **Create Git folder** to clone the repository into their own workspace under their current working folder.

## Merge branches   ^[dbxdoc-create-and-manage-git-folders#s19]

The merge function in Databricks Git folders uses `git merge` to combine the commit history from one branch into another. For Git beginners, Databricks recommends using merge instead of rebase because it doesn't require force pushing and doesn't rewrite commit history.

To merge one branch into another, click the **Kebab menu icon.** kebab menu and select **Merge**.

- If there's a merge conflict, resolve it in the Git folders UI.
- If there's no conflict, the merge pushes to the remote Git repo using `git push`.

## Resolve merge conflicts   ^[dbxdoc-create-and-manage-git-folders#s20]

Merge conflicts occur when Git can't automatically reconcile changes to the same lines of a file from different sources, such as during a pull, rebase, or merge operation.

To resolve a merge conflict, use the Git folders UI which displays conflicting files and resolution options.

- Manually edit the file to choose which changes to keep.
- Select **Keep all current changes** or **Take all incoming changes** to accept one version entirely.
- Abort the operation and discard conflicting changes to try again.

![[bronze/attachments/fbd5db011bcfde5203b9e05230cdfbfb_MD5.gif]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-ops-1-ef8bc9431aabf1ff1982b5d620fc4010.gif)

### Manually resolve conflicts   ^[dbxdoc-create-and-manage-git-folders#s21]

Manual conflict resolution lets you determine which conflicting lines to accept. Edit the file contents directly to resolve the conflicts.

![[bronze/attachments/477083e60bc598705d60f5a233d07e58_MD5.gif]]
[Source](https://docs.databricks.com/aws/en/assets/images/git-ops-3-a8eb75bfd112e06ca239db4651cf34ac.gif)

To resolve the conflict, select the code lines you want to preserve and delete everything else, including the Git merge conflict markers. When you're done, select **Mark As Resolved**.

If you made the wrong choices when resolving merge conflicts, click **Abort** to abort the process and undo everything. Once all conflicts are resolved, click **Continue Merge** or **Continue Rebase** to resolve the conflict and complete the operation.

## Rebase a branch   ^[dbxdoc-create-and-manage-git-folders#s22]

The rebase function in Databricks Git folders uses `git rebase` to integrate changes from one branch into another by reapplying your commits on top of the target branch, creating a linear history.

To rebase a branch on another branch, click the **Kebab menu icon.** kebab menu and select **Rebase**, then select the target branch.

- After the rebase, Git folders run `git commit` and `git push --force` to update the remote repo.
- Rebase rewrites commit history, which can cause versioning issues for collaborators working in the same repo.

## Reset a branch   ^[dbxdoc-create-and-manage-git-folders#s23]

Perform a Git reset from the Git folders UI. This operation is equivalent to `git reset --hard` combined with `git push --force`.

Git reset replaces the branch contents and history with the most recent state of another branch. You can use this when edits conflict with the upstream branch, and you don't mind losing those edits when you reset to the upstream branch. [Read more about `git reset --hard`](https://git-scm.com/docs/git-reset#Documentation/git-reset.txt---hard).

### Reset to a remote branch   ^[dbxdoc-create-and-manage-git-folders#s24]

With `git reset` in this scenario:

- You reset your selected branch (for example, `feature_a`) to a different branch (for example, `main`).
- You also reset the upstream (remote) branch `feature_a` to main.

> [!important]
> When you reset, you lose all uncommitted and committed changes in both the local and remote version of the branch.

To reset a branch to a remote branch:

1. In the Git folders UI from the **Branch** menu, choose the branch you want to reset.
2. Select **Reset** from the **Kebab menu icon.** kebab menu.
	![[bronze/attachments/0e346c9393c2ddb7f42df12bcddf981f_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/reset-local-branch-beb6869a7aa0364a2538be7a5876dbfb.png)
3. Select the branch to reset and click **Run Git Reset**.

## Configure sparse checkout mode   ^[dbxdoc-create-and-manage-git-folders#s25]

Sparse checkout is a client-side setting that allows you to clone and work with only a subset of the remote repository's directories in Databricks. This is especially useful if your repository's size exceeds the Databricks supported [limits](https://docs.databricks.com/aws/en/repos/limits).

Enable sparse checkout mode when you clone a new repo. You can't disable sparse checkout mode after you enable it.

1. In the **Create Git folder** dialog, enable **Sparse checkout mode**.
	![[bronze/attachments/d875ff70bbc18c66ca2f1ad2c207e40c_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/sparse-checkout-option-a15124edda5dea8085f8545f304079f7.png)
2. In the **Cone patterns** box, specify the cone checkout patterns you want. Separate multiple patterns by line breaks.

### How cone patterns work   ^[dbxdoc-create-and-manage-git-folders#s26]

To understand how cone patterns work in sparse checkout mode, see the following diagram representing the remote repository structure.

![[bronze/attachments/2ee495248a32420295339dd2f93dcbd0_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/repo-structure-without-sparse-checkout-ae973bc33eb17c068f170ef984f53671.png)

If you select **Sparse checkout mode**, but don't specify a cone pattern, the default cone pattern applies. This includes only the files in root and no subdirectories, resulting in a repo structure as follows:

![[bronze/attachments/3996a22be7b396d2913babc1bb61f1ce_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/sparse-checkout-default-4281c1a8633664e4be4f79be8daea03b.png)

Setting the sparse checkout cone pattern as `parent/child/grandchild` recursively includes all contents of the `grandchild` directory. The files immediately in the `/parent`, `/parent/child` and root directory are also included. See the directory structure in the following diagram:

![[bronze/attachments/76d85c7ab395fc6375b71fc265d6ea28_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/set-sparse-parent-grand-child-013b87623fe0d39c6fbafdc7233a50ec.png)

> [!note]
> Exclusion behaviors (`!`) aren't supported in Git cone pattern syntax.

### Modify sparse checkout settings   ^[dbxdoc-create-and-manage-git-folders#s27]

After you create a repo, edit the sparse checkout cone pattern from **Settings** > **Advanced** > **Cone patterns**.

Note the following behavior:

- Removing a folder from the cone pattern removes it from Databricks if there are no uncommitted changes.
- Adding a folder by editing the sparse checkout cone pattern adds it to Databricks without requiring an additional pull.
- Sparse checkout patterns can't be changed to remove a folder when there are uncommitted changes in that folder.
	For example, if you edit a file in a folder and don't commit changes, then try to change the sparse checkout pattern to exclude that folder, the pattern is accepted but the folder isn't deleted. You need to revert the pattern to include that folder, commit your changes, and then reapply the new pattern.

### Make changes with sparse checkout   ^[dbxdoc-create-and-manage-git-folders#s28]

Edit existing files and commit and push them from the Git folder. When creating new folders of files, include them in the cone pattern you specified for that repo.

Including a new folder outside of the cone pattern results in an error during the commit and push operation. To fix it, edit the cone pattern to include the new folder you're trying to commit and push.

### Sparse checkout limitations   ^[dbxdoc-create-and-manage-git-folders#s29]

- Sparse checkout doesn't work for Azure DevOps repositories larger than 4 GB.
- You can't disable sparse checkout for a repo that was created with sparse checkout enabled.

## Manage Git folders programmatically   ^[dbxdoc-create-and-manage-git-folders#s30]

To manage Git folders using the API, see the [Repos API reference](https://docs.databricks.com/api/workspace/repos).

## Delete a Git folder   ^[dbxdoc-create-and-manage-git-folders#s31]

To remove a Git folder from your workspace:

1. Right-click the Git folder and select **Move to Trash**.
2. Click **Confirm and move to Trash**.

## Next steps   ^[dbxdoc-create-and-manage-git-folders#s32]

- Set up authentication to connect Databricks to your Git provider. See [Connect your Git provider to Databricks](https://docs.databricks.com/aws/en/repos/get-access-tokens-from-git-provider).
- Learn about size limits and other constraints for Git folders. See [Databricks Git folder limits and reference](https://docs.databricks.com/aws/en/repos/limits).
- Configure workspace-level settings for Git integration. See [Configure Git integration for Git folders](https://docs.databricks.com/aws/en/repos/repos-setup).

## Liên kết
- [[#Clone a repo]] **DETAILS** → [[#Clone from the UI]] — mục con *Clone from the UI*
- [[#Clone a repo]] **DETAILS** → [[#Clone from the web terminal]] — mục con *Clone from the web terminal*
- [[#Use Git CLI commands]] **DETAILS** → [[#Git CLI compute requirements]] — mục con *Git CLI compute requirements*
- [[#Use Git CLI commands]] **DETAILS** → [[#When does a Git folder get Git CLI access?]] — mục con *When does a Git folder get Git CLI access?*
- [[#Use Git CLI commands]] **DETAILS** → [[#Create a Git folder with Git CLI access]] — mục con *Create a Git folder with Git CLI access*
- [[#Use Git CLI commands]] **DETAILS** → [[#Git CLI limitations]] — mục con *Git CLI limitations*
- [[#Use Git CLI commands]] **DETAILS** → [[#Troubleshoot Git CLI operations]] — mục con *Troubleshoot Git CLI operations*
- [[#Author in a Git folder while acting as a role]] **DETAILS** → [[#Commit with your user identity]] — mục con *Commit with your user identity*
- [[#Author in a Git folder while acting as a role]] **DETAILS** → [[#Commit as the role]] — mục con *Commit as the role*
- [[#Resolve merge conflicts]] **DETAILS** → [[#Manually resolve conflicts]] — mục con *Manually resolve conflicts*
- [[#Reset a branch]] **DETAILS** → [[#Reset to a remote branch]] — mục con *Reset to a remote branch*
- [[#Configure sparse checkout mode]] **DETAILS** → [[#How cone patterns work]] — mục con *How cone patterns work*
- [[#Configure sparse checkout mode]] **DETAILS** → [[#Modify sparse checkout settings]] — mục con *Modify sparse checkout settings*
- [[#Configure sparse checkout mode]] **DETAILS** → [[#Make changes with sparse checkout]] — mục con *Make changes with sparse checkout*
- [[#Configure sparse checkout mode]] **DETAILS** → [[#Sparse checkout limitations]] — mục con *Sparse checkout limitations*

## Liên quan
- [[dbx-connect-to-serverless-compute]] — trang gốc có link tới trang *Connect to serverless compute*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-create-and-manage-git-folders]] (silver) — https://docs.databricks.com/aws/en/repos/git-operations-with-repos
