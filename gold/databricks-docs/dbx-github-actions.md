---
topic: databricks-docs
sources: [dbxdoc-github-actions#s0-s11]
updated: 2026-11-30
---

# GitHub Actions

Trang tài liệu chính thức Databricks (AWS): Learn how to use GitHub Actions developed for Databricks in your CI/CD workflows. Bài giữ nguyên nội dung gốc (tiếng Anh) của 12 mục, gồm 5 khối code. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Databricks CLI: validate, deploy, quản lý bundle trong CI/CD" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-github-actions#s0]

> [!preview]
> This feature is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types).

[GitHub Actions](https://docs.github.com/actions) trigger runs of your CI/CD flows from your GitHub repositories and allow you to automate your build, test, and deployment CI/CD pipeline.

This page provides information about the GitHub Actions developed by Databricks and examples for common use cases. For information about other CI/CD features and best practices on Databricks, see the following:

- [CI/CD on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/)
- [CI/CD workflows on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/flows)
- [Developer best practices on Databricks](https://docs.databricks.com/aws/en/developers/best-practices)

## Databricks GitHub Actions   ^[dbxdoc-github-actions#s1]

Databricks has developed the following [GitHub Actions](https://github.com/features/actions) for your CI/CD workflows on GitHub. Add GitHub Actions YAML files to your repo's `.github/workflows` directory.

> [!note]
> This article covers GitHub Actions, which is developed by a third party. To contact the provider, see [GitHub Actions Support](https://support.github.com/features/actions).

| GitHub Action | Description |
| --- | --- |
| [databricks/setup-cli](https://github.com/databricks/setup-cli) | A composite action that sets up the Databricks CLI in a GitHub Actions workflow. |

> [!note]
> To deploy a Databricks app through CI/CD, see [CI/CD for Databricks Apps with GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/cicd-github-actions). App workflows deploy from the app's Git repository (`git_source`) rather than uploading files. To automatically redeploy the app on every push without maintaining a workflow, use [automatic Git deployments](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/deploy#automatic-deployments).

## Run a CI/CD workflow that updates a Git folder   ^[dbxdoc-github-actions#s2]

The following example GitHub Actions YAML file updates a workspace Git folder when a remote branch updates. For information about the Git folder approach for CI/CD, see [Other tools for source control](https://docs.databricks.com/aws/en/dev-tools/ci-cd/#git-folder).

### Requirements   ^[dbxdoc-github-actions#s3]

This example uses workload identity federation for GitHub Actions for enhanced security, and requires that you have added a [service principal](https://docs.databricks.com/aws/en/admin/users-groups/manage-service-principals) in your account with a GitHub Actions federation policy. See [Enable workload identity federation for GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/auth/provider-github).

> [!important]
> The federation policy subject (the identity of the federated token) must exactly match the expected token subject. For this example, the entity type and name is **Environment** and `prod`. For a repository created, renamed, or transferred before July 15, 2026, the constructed subject should be in the form `repo:my-github-org-or-user/my-repo:environment:prod`. Repositories created, renamed, or transferred on or after July 15, 2026 use a subject that includes numeric organization and repository IDs. See [Create a federation policy](https://docs.databricks.com/aws/en/dev-tools/auth/provider-github#policy).

After you create a service principal with a federation policy, set the `DATABRICKS_HOST` environment variable to your Databricks host workspace and the `DATABRICKS_CLIENT_ID` environment variable to the service principal UUID. The `DATABRICKS_AUTH_TYPE` environment variable is set in the action. For information about Databricks environment variables, see [Environment variables and fields for unified authentication](https://docs.databricks.com/aws/en/dev-tools/auth/env-vars).

### Create the Action   ^[dbxdoc-github-actions#s4]

Now add a file `.github/workflows/sync_git_folder.yml` to your repository with the following YAML:

```yaml
name: Sync Git Folder

concurrency: prod_environment

on:
  push:
    branches:
      # Set your base branch name here
      - git-folder-cicd-example

permissions:
  # These permissions are required for workload identity federation.
  id-token: write
  contents: read

jobs:
  deploy:
    runs-on: ubuntu-latest
    name: 'Update git folder'
    environment: prod
    env:
      DATABRICKS_AUTH_TYPE: github-oidc
      DATABRICKS_HOST: ${{ vars.DATABRICKS_HOST }}
      DATABRICKS_CLIENT_ID: ${{ secrets.DATABRICKS_CLIENT_ID }} # This is the service principal UUID.

    steps:
      - uses: actions/checkout@v3
      - uses: databricks/setup-cli@main
      - name: Update git folder
        # Set your workspace path and branch name here
        run: databricks repos update /Workspace/<git-folder-path> --branch git-folder-cicd-example
```

## Run a CI/CD workflow with a bundle that runs a pipeline update   ^[dbxdoc-github-actions#s5]

The following example GitHub Actions YAML file triggers a test deployment that validates, deploys, and runs the specified job in the bundle within a pre-production target named `dev` as defined within a bundle configuration file.

### Requirements (2)   ^[dbxdoc-github-actions#s6]

This example requires that there is:

- The `DATABRICKS_BUNDLE_TARGET` environment variable, which the Databricks CLI uses as the bundle target when you don't pass `-t`.
- A bundle configuration file at the root of the repository, which is explicitly declared through the GitHub Actions YAML file's setting `working-directory: .` This bundle configuration file should define a Databricks workflow named `sample_job` and a target named `dev`. For example:
	```yaml
	# This is a bundle definition for pipeline_update.
	bundle:
	  name: pipeline_update
	include:
	  - resources/*.yml
	variables:
	  catalog:
	    description: The catalog to use
	  schema:
	    description: The schema to use
	resources:
	  jobs:
	    sample_job:
	      name: sample_job
	      parameters:
	        - name: catalog
	          default: ${var.catalog}
	        - name: schema
	          default: ${var.schema}
	      tasks:
	        - task_key: refresh_pipeline
	          pipeline_task:
	            pipeline_id: ${resources.pipelines.sample_pipeline.id}
	      environments:
	        - environment_key: default
	          spec:
	            environment_version: '4'
	  pipelines:
	    sample_pipeline:
	      name: sample_pipeline
	      catalog: ${var.catalog}
	      schema: ${var.schema}
	      serverless: true
	      root_path: '../src/sample_pipeline'
	      libraries:
	        - glob:
	            include: ../src/sample_pipeline/transformations/**
	      environment:
	        dependencies:
	          - --editable ${workspace.file_path}
	targets:
	  dev:
	    mode: development
	    default: true
	    workspace:
	      host: <dev-workspace-url>
	    variables:
	      catalog: my_catalog
	      schema: ${workspace.current_user.short_name}
	  prod:
	    mode: production
	    workspace:
	      host: <production-workspace-url>
	      root_path: /Workspace/Users/someone@example.com/.bundle/${bundle.name}/${bundle.target}
	    variables:
	      catalog: my_catalog
	      schema: prod
	    permissions:
	      - user_name: someone@example.com
	        level: CAN_MANAGE
	```
	For more information about bundle configuration, see [Declarative Automation Bundles configuration](https://docs.databricks.com/aws/en/dev-tools/bundles/settings).
- A GitHub secret named `SP_TOKEN`, representing the Databricks access token for a Databricks [service principal](https://docs.databricks.com/aws/en/admin/users-groups/service-principals) that is associated with the Databricks workspace to which this bundle is being deployed and run. To create a token:
	1. Create a Databricks service principal. See [Add service principals to your account](https://docs.databricks.com/aws/en/admin/users-groups/manage-service-principals#add-sp).
	2. Generate a secret for the service principal. See [Step 1: Create an OAuth secret](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m#create-secret). Copy the secret and client ID values.
	3. Manually generate a Databricks access token (account or workspace) using the copied secret and client ID values. See [Generate an account-level access token](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m#create-token-in-account).
	4. Copy the `access_token` value from the JSON response. Add a GitHub secret named `SP_TOKEN` to Actions in your repository and use the Databricks access token as the secret value. See [Encrypted secrets](https://docs.github.com/en/actions/security-guides/encrypted-secrets).
	The `DATABRICKS_TOKEN` [unified authentication environment variable](https://docs.databricks.com/aws/en/dev-tools/auth/env-vars) is set in the action to the `SP_TOKEN` you configured.

> [!tip]
> To avoid storing `SP_TOKEN`, use workload identity federation instead. In each job, add `id-token: write` under `permissions`, replace `DATABRICKS_TOKEN` with `DATABRICKS_AUTH_TYPE: github-oidc`, `DATABRICKS_HOST`, and `DATABRICKS_CLIENT_ID` (the service principal application ID), and remove the `DATABRICKS_TOKEN` setting. See [Enable workload identity federation for GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/auth/provider-github). For a complete federated bundle workflow, see [CI/CD for Databricks Apps with GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/cicd-github-actions).

### Create the Action (2)   ^[dbxdoc-github-actions#s7]

Now add a file `.github/workflows/pipeline_update.yml` to your repository with the following YAML:

```yaml
# This workflow validates, deploys, and runs the specified bundle
# within a pre-production target named "dev".
name: 'Dev deployment'

# Ensure that only a single job or workflow using the same concurrency group
# runs at a time.
concurrency: 1

# Trigger this workflow whenever a pull request is opened against the repo's
# main branch or an existing pull request's head branch is updated.
on:
  pull_request:
    types:
      - opened
      - synchronize
    branches:
      - main

jobs:
  # Used by the "pipeline_update" job to deploy the bundle.
  # Bundle validation is automatically performed as part of this deployment.
  # If validation fails, this workflow fails.
  deploy:
    name: 'Deploy bundle'
    runs-on: ubuntu-latest

    steps:
      # Check out this repo, so that this workflow can access it.
      - uses: actions/checkout@v3

      # Download the Databricks CLI.
      # See https://github.com/databricks/setup-cli
      - uses: databricks/setup-cli@main

      # Deploy the bundle to the "dev" target as defined
      # in the bundle's settings file.
      - run: databricks bundle deploy
        working-directory: .
        env:
          DATABRICKS_TOKEN: ${{ secrets.SP_TOKEN }}
          DATABRICKS_BUNDLE_TARGET: dev

  # Validate, deploy, and then run the bundle.
  pipeline_update:
    name: 'Run pipeline update'
    runs-on: ubuntu-latest

    # Run the "deploy" job first.
    needs:
      - deploy

    steps:
      # Check out this repo, so that this workflow can access it.
      - uses: actions/checkout@v3

      # Use the downloaded Databricks CLI.
      - uses: databricks/setup-cli@main

      # Run the Databricks workflow named "sample_job" as defined in the
      # bundle that was just deployed.
      - run: databricks bundle run sample_job --refresh-all
        working-directory: .
        env:
          DATABRICKS_TOKEN: ${{ secrets.SP_TOKEN }}
          DATABRICKS_BUNDLE_TARGET: dev
```

You may also want to trigger production deployments. The following GitHub Actions YAML file can exist in the same repo as the preceding file. This file validates, deploys, and runs the specified bundle within a production target named “prod” as defined within a bundle configuration file.

```yaml
# This workflow validates, deploys, and runs the specified bundle
# within a production target named "prod".
name: 'Production deployment'

# Ensure that only a single job or workflow using the same concurrency group
# runs at a time.
concurrency: 1

# Trigger this workflow whenever a pull request is pushed to the repo's
# main branch.
on:
  push:
    branches:
      - main

jobs:
  deploy:
    name: 'Deploy bundle'
    runs-on: ubuntu-latest

    steps:
      # Check out this repo, so that this workflow can access it.
      - uses: actions/checkout@v3

      # Download the Databricks CLI.
      # See https://github.com/databricks/setup-cli
      - uses: databricks/setup-cli@main

      # Deploy the bundle to the "prod" target as defined
      # in the bundle's settings file.
      - run: databricks bundle deploy
        working-directory: .
        env:
          DATABRICKS_TOKEN: ${{ secrets.SP_TOKEN }}
          DATABRICKS_BUNDLE_TARGET: prod

  # Validate, deploy, and then run the bundle.
  pipeline_update:
    name: 'Run pipeline update'
    runs-on: ubuntu-latest

    # Run the "deploy" job first.
    needs:
      - deploy

    steps:
      # Check out this repo, so that this workflow can access it.
      - uses: actions/checkout@v3

      # Use the downloaded Databricks CLI.
      - uses: databricks/setup-cli@main

      # Run the Databricks workflow named "sample_job" as defined in the
      # bundle that was just deployed.
      - run: databricks bundle run sample_job --refresh-all
        working-directory: .
        env:
          DATABRICKS_TOKEN: ${{ secrets.SP_TOKEN }}
          DATABRICKS_BUNDLE_TARGET: prod
```

## Run a CI/CD workflow that builds a JAR and deploys a bundle   ^[dbxdoc-github-actions#s8]

If you have a Java-based ecosystem, your GitHub Action needs to build and upload a JAR before deploying the bundle. The following example GitHub Actions YAML file triggers a deployment that builds and uploads a JAR to a volume, then validates and deploys the bundle to a production target named "prod" as defined within the bundle configuration file. It compiles a Java-based JAR, but the compilation steps for a Scala-based project are similar.

### Requirements (3)   ^[dbxdoc-github-actions#s9]

This example requires that there is:

- A bundle configuration file at the root of the repository, which is explicitly declared through the GitHub Actions YAML file's setting `working-directory: .`
- A `DATABRICKS_TOKEN` environment variable that represents the Databricks access token that is associated with the Databricks workspace to which this bundle is being deployed and run.
- A `DATABRICKS_HOST` environment variable that represents the Databricks host workspace.

### Create the Action (3)   ^[dbxdoc-github-actions#s10]

Now add a file `.github/workflows/build_jar.yml` to your repository with the following YAML:

```yaml
name: Build JAR and deploy with bundles

on:
  pull_request:
    branches:
      - main
  push:
    branches:
      - main

jobs:
  build-test-upload:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Java
        uses: actions/setup-java@v4
        with:
          java-version: '17' # Specify the Java version used by your project
          distribution: 'temurin' # Use a reliable JDK distribution

      - name: Cache Maven dependencies
        uses: actions/cache@v4
        with:
          path: ~/.m2/repository
          key: ${{ runner.os }}-maven-${{ hashFiles('**/pom.xml') }}
          restore-keys: |
            ${{ runner.os }}-maven-

      - name: Build and test JAR with Maven
        run: mvn clean verify # Use verify to ensure tests are run

      - name: Databricks CLI Setup
        uses: databricks/setup-cli@v1.23.0 # Pin to a specific version

      - name: Upload JAR to a volume
        env:
          DATABRICKS_TOKEN: ${{ secrets.DATABRICKS_TOKEN }}
          DATABRICKS_HOST: ${{ secrets.DATABRICKS_HOST }} # Add host for clarity
        run: |
          databricks fs cp target/my-app-1.0.jar dbfs:/Volumes/main/default/artifacts/my-app-${{ github.sha }}.jar --overwrite

  validate:
    needs: build-test-upload
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Databricks CLI Setup
        uses: databricks/setup-cli@v1.23.0

      - name: Validate bundle
        env:
          DATABRICKS_TOKEN: ${{ secrets.DATABRICKS_TOKEN }}
          DATABRICKS_HOST: ${{ secrets.DATABRICKS_HOST }}
        run: databricks bundle validate

  deploy:
    needs: validate
    if: github.event_name == 'push' && github.ref == 'refs/heads/main' # Only deploy on push to main
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Databricks CLI Setup
        uses: databricks/setup-cli@v1.23.0

      - name: Deploy bundle
        env:
          DATABRICKS_TOKEN: ${{ secrets.DATABRICKS_TOKEN }}
          DATABRICKS_HOST: ${{ secrets.DATABRICKS_HOST }}
        run: databricks bundle deploy --target prod
```

## Additional resources   ^[dbxdoc-github-actions#s11]

- [QuickStart for GitHub Actions](https://docs.github.com/en/actions/quickstart)
- [Understanding GitHub Actions](https://docs.github.com/en/actions/learn-github-actions/understanding-github-actions)
- [Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions)

## Liên kết
- [[#Run a CI/CD workflow that updates a Git folder]] **DETAILS** → [[#Requirements]] — mục con *Requirements*
- [[#Run a CI/CD workflow that updates a Git folder]] **DETAILS** → [[#Create the Action]] — mục con *Create the Action*
- [[#Run a CI/CD workflow with a bundle that runs a pipeline update]] **DETAILS** → [[#Requirements (2)]] — mục con *Requirements (2)*
- [[#Run a CI/CD workflow with a bundle that runs a pipeline update]] **DETAILS** → [[#Create the Action (2)]] — mục con *Create the Action (2)*
- [[#Run a CI/CD workflow that builds a JAR and deploys a bundle]] **DETAILS** → [[#Requirements (3)]] — mục con *Requirements (3)*
- [[#Run a CI/CD workflow that builds a JAR and deploys a bundle]] **DETAILS** → [[#Create the Action (3)]] — mục con *Create the Action (3)*

## Liên quan
- [[dbx-cicd-on-databricks]] — trang gốc có link tới trang *CI/CD on Databricks*
- [[dbx-declarative-automation-bundles-configuration]] — trang gốc có link tới trang *Declarative Automation Bundles configuration*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-github-actions]] (silver) — https://docs.databricks.com/aws/en/dev-tools/ci-cd/github
