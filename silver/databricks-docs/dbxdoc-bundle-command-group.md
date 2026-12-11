---
doc_id: dbxdoc-bundle-command-group
title: "bundle command group"
bronze: "bronze/databricks-docs-de-associate/bundle command group.md"
bronze_sha1: d17c4d888980
source_url: https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# bundle command group

Trang tài liệu chính thức Databricks (AWS). Use the Databricks CLI bundle commands to define, configure, deploy, and run bundles. Thuộc phần *Implementing CI/CD* (10%), mục tiêu "Databricks CLI: validate, deploy, quản lý bundle trong CI/CD" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | The bundle command group within the Databricks CLI contains commands for managing Declarative Automation Bundles. | [[dbx-bundle-command-group#Giới thiệu]] |
| s1 | databricks bundle deploy | L20-27 | prose, code:text | Deploy a bundle to the remote workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle deploy]] |
| s2 | › Bundle target and identity | L28-44 | prose, list, code:bash | To deploy the bundle to a specific target, set the -t (or --target) option along with the target's name as declared within the bundle configuration files. Contains code bash. | [[dbx-bundle-command-group#Bundle target and identity]] |
| s3 | › › Options | L45-79 | prose, callout | *--auto-approve Skip interactive approvals that might be required for deployment. | [[dbx-bundle-command-group#Options]] |
| s4 | › › Examples | L80-95 | prose, code:bash×2 | The following example deploys a bundle using a specific cluster ID: The following example only deploys the specified resources. Contains code bash×2. | [[dbx-bundle-command-group#Examples]] |
| s5 | databricks bundle deployment | L96-103 | prose, code:text | Deployment-related commands. Contains code text. | [[dbx-bundle-command-group#databricks bundle deployment]] |
| s6 | › › Available Commands | L104-109 | list | bind - Bind a bundle-defined resource to an existing resource in the remote workspace. | [[dbx-bundle-command-group#Available Commands]] |
| s7 | › databricks bundle deployment bind | L110-128 | prose, callout, code:text | Link bundle-defined resources to existing resources in the Databricks workspace so that they become managed by Declarative Automation Bundles. Contains code text. | [[dbx-bundle-command-group#databricks bundle deployment bind]] |
| s8 | › › Arguments | L129-145 | prose, list | *KEY The key of the resource to bind *RESOURCE_ID The identifier of the existing resource to bind to. | [[dbx-bundle-command-group#Arguments]] |
| s9 | › › Options | L146-157 | prose | *--auto-approve Automatically approve the binding, instead of prompting *--force-lock Force acquisition of deployment lock. | [[dbx-bundle-command-group#Options (2)]] |
| s10 | › › Examples | L158-171 | prose, code:bash×2 | The following command binds the bundle resource hello_job to an existing job in the workspace using the job's numeric ID. Contains code bash×2. | [[dbx-bundle-command-group#Examples (2)]] |
| s11 | › databricks bundle deployment migrate | L172-181 | prose, code:text | Migrate the bundle from using the Terraform deployment engine to using the direct deployment engine. Contains code text. | [[dbx-bundle-command-group#databricks bundle deployment migrate]] |
| s12 | › › Arguments | L182-185 | prose | None | [[dbx-bundle-command-group#Arguments (2)]] |
| s13 | › › Options | L186-193 | prose | *--noplancheck Skip running bundle plan before the migration. | [[dbx-bundle-command-group#Options (3)]] |
| s14 | › › Examples | L194-201 | prose, code:bash | The following example migrates the current bundle to use the direct deployment engine: Contains code bash. | [[dbx-bundle-command-group#Examples (3)]] |
| s15 | › databricks bundle deployment unbind | L202-209 | prose, code:text | Remove the link between the resource in a bundle and its remote counterpart in a workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle deployment unbind]] |
| s16 | › › Arguments | L210-215 | prose | *KEY The key of the resource to unbind | [[dbx-bundle-command-group#Arguments (3)]] |
| s17 | › › Options | L216-223 | prose | *--force-lock Force acquisition of deployment lock. | [[dbx-bundle-command-group#Options (4)]] |
| s18 | › › Examples | L224-231 | prose, code:bash | The following example unbinds the hello_job resource: Contains code bash. | [[dbx-bundle-command-group#Examples (4)]] |
| s19 | databricks bundle-deployments | L232-242 | prose, callout, code:text | This feature is in Beta. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments]] |
| s20 | › › Available Commands | L243-255 | prose, list | get-deployment - Get a single deployment. | [[dbx-bundle-command-group#Available Commands (2)]] |
| s21 | › databricks bundle-deployments get-deployment | L256-263 | prose, code:text | Get a summary of a single deployment, including its latest version and Git information. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments get-deployment]] |
| s22 | › › Arguments | L264-269 | prose | *NAME The resource name of the deployment, in the form deployments/<id>. | [[dbx-bundle-command-group#Arguments (4)]] |
| s23 | › › Options | L270-273 | prose | Global flags | [[dbx-bundle-command-group#Options (5)]] |
| s24 | › › Examples | L274-281 | prose, code:bash | The following example gets a single deployment: Contains code bash. | [[dbx-bundle-command-group#Examples (5)]] |
| s25 | › databricks bundle-deployments get-operation | L282-289 | prose, code:text | Get details for a single operation on a resource in a deployment version. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments get-operation]] |
| s26 | › › Arguments | L290-295 | prose | *NAME The resource name of the operation, in the form deployments/<id>/versions/<version>/operations/<resource-key>. | [[dbx-bundle-command-group#Arguments (5)]] |
| s27 | › › Options | L296-299 | prose | Global flags | [[dbx-bundle-command-group#Options (6)]] |
| s28 | › › Examples | L300-307 | prose, code:bash | The following example gets a single operation: Contains code bash. | [[dbx-bundle-command-group#Examples (6)]] |
| s29 | › databricks bundle-deployments get-resource | L308-315 | prose, code:text | Get details for a single resource managed by a deployment. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments get-resource]] |
| s30 | › › Arguments | L316-321 | prose | *NAME The resource name of the managed resource, in the form deployments/<id>/resources/<resource-key>. | [[dbx-bundle-command-group#Arguments (6)]] |
| s31 | › › Options | L322-325 | prose | Global flags | [[dbx-bundle-command-group#Options (7)]] |
| s32 | › › Examples | L326-333 | prose, code:bash | The following example gets a single managed resource: Contains code bash. | [[dbx-bundle-command-group#Examples (7)]] |
| s33 | › databricks bundle-deployments get-version | L334-341 | prose, code:text | Get details for a single version of a deployment. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments get-version]] |
| s34 | › › Arguments | L342-347 | prose | *NAME The resource name of the version, in the form deployments/<id>/versions/<version>. | [[dbx-bundle-command-group#Arguments (7)]] |
| s35 | › › Options | L348-351 | prose | Global flags | [[dbx-bundle-command-group#Options (8)]] |
| s36 | › › Examples | L352-359 | prose, code:bash | The following example gets a single deployment version: Contains code bash. | [[dbx-bundle-command-group#Examples (8)]] |
| s37 | › databricks bundle-deployments list-deployments | L360-367 | prose, code:text | List the deployments in the workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments list-deployments]] |
| s38 | › › Options | L368-379 | prose | *--limit int The maximum number of results to return. | [[dbx-bundle-command-group#Options (9)]] |
| s39 | › › Examples | L380-387 | prose, code:bash | The following example lists the deployments in the workspace: Contains code bash. | [[dbx-bundle-command-group#Examples (9)]] |
| s40 | › databricks bundle-deployments list-operations | L388-395 | prose, code:text | List the operations performed on resources in a deployment version, such as creates, updates, and deletes. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments list-operations]] |
| s41 | › › Arguments | L396-401 | prose | *PARENT The resource name of the version, in the form deployments/<id>/versions/<version>. | [[dbx-bundle-command-group#Arguments (8)]] |
| s42 | › › Options | L402-413 | prose | *--limit int The maximum number of results to return. | [[dbx-bundle-command-group#Options (10)]] |
| s43 | › › Examples | L414-421 | prose, code:bash | The following example lists the operations in a deployment version: Contains code bash. | [[dbx-bundle-command-group#Examples (10)]] |
| s44 | › databricks bundle-deployments list-resources | L422-429 | prose, code:text | List the resources managed by a deployment. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments list-resources]] |
| s45 | › › Arguments | L430-435 | prose | *PARENT The resource name of the deployment, in the form deployments/<id>. | [[dbx-bundle-command-group#Arguments (9)]] |
| s46 | › › Options | L436-447 | prose | *--limit int The maximum number of results to return. | [[dbx-bundle-command-group#Options (11)]] |
| s47 | › › Examples | L448-455 | prose, code:bash | The following example lists the resources managed by a deployment: Contains code bash. | [[dbx-bundle-command-group#Examples (11)]] |
| s48 | › databricks bundle-deployments list-versions | L456-463 | prose, code:text | List the versions of a deployment. Contains code text. | [[dbx-bundle-command-group#databricks bundle-deployments list-versions]] |
| s49 | › › Arguments | L464-469 | prose | *PARENT The resource name of the deployment, in the form deployments/<id>. | [[dbx-bundle-command-group#Arguments (10)]] |
| s50 | › › Options | L470-481 | prose | *--limit int The maximum number of results to return. | [[dbx-bundle-command-group#Options (12)]] |
| s51 | › › Examples | L482-489 | prose, code:bash | The following example lists the versions of a deployment: Contains code bash. | [[dbx-bundle-command-group#Examples (12)]] |
| s52 | databricks bundle destroy | L490-507 | prose, callout, code:text | Destroying a bundle permanently deletes a bundle's previously-deployed jobs, pipelines, and artifacts. Contains code text. | [[dbx-bundle-command-group#databricks bundle destroy]] |
| s53 | › › Options | L508-519 | prose | *--auto-approve Skip interactive approvals for deleting resources and files *--force-lock Force acquisition of deployment lock. | [[dbx-bundle-command-group#Options (13)]] |
| s54 | › › Examples | L520-527 | prose, code:bash | The following command deletes all previously-deployed resources and artifacts that are defined in the bundle configuration files: Contains code bash. | [[dbx-bundle-command-group#Examples (13)]] |
| s55 | databricks bundle generate | L528-540 | prose, callout, code:text | Generate bundle configuration for a resource that already exists in your Databricks workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle generate]] |
| s56 | › › Available Commands | L541-548 | list | app - Generate bundle configuration for a Databricks app. | [[dbx-bundle-command-group#Available Commands (3)]] |
| s57 | › › Options | L549-556 | prose | *--key string Resource key to use for the generated configuration Global flags | [[dbx-bundle-command-group#Options (14)]] |
| s58 | › databricks bundle generate app | L557-564 | prose, code:text | Generate bundle configuration for an existing Databricks app in the workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle generate app]] |
| s59 | › › Options | L565-588 | prose | *--bind Automatically bind the generated resource with the existing one in the workspace. | [[dbx-bundle-command-group#Options (15)]] |
| s60 | › › Examples | L589-611 | prose, code:bash×2, code:yaml | The following example generates configuration for an existing app named my-app. Contains code bash×2, yaml. | [[dbx-bundle-command-group#Examples (14)]] |
| s61 | › databricks bundle generate dashboard | L612-622 | prose, callout, code:text | Generate configuration for an existing dashboard in the workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle generate dashboard]] |
| s62 | › › Options | L623-658 | prose | *--bind Automatically bind the generated resource with the existing one in the workspace. | [[dbx-bundle-command-group#Options (16)]] |
| s63 | › › Examples | L659-683 | prose, code:bash×2, code:yaml | The following example generates configuration by an existing dashboard ID: You can also generate configuration for an existing dashboard by workspace path. Contains code bash×2, yaml. | [[dbx-bundle-command-group#Examples (15)]] |
| s64 | › databricks bundle generate genie-space | L684-698 | prose, list, callout, code:text | Generate configuration for an existing Genie agent in the workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle generate genie-space]] |
| s65 | › › Options | L699-726 | prose | *--existing-id string ID of the Genie agent to generate configuration for *-f, --force Force overwrite existing files in the output directory *-s, --genie-space-dir string Directory to write the Genie agent… | [[dbx-bundle-command-group#Options (17)]] |
| s66 | › › Examples | L727-740 | prose, code:bash×2 | The following example generates configuration using an existing Genie agent ID: The following example keeps the bundle in sync with UI modifications to the Genie agent: Contains code bash×2. | [[dbx-bundle-command-group#Examples (16)]] |
| s67 | › databricks bundle generate job | L741-751 | prose, callout, code:text | Generate bundle configuration for a job. Contains code text. | [[dbx-bundle-command-group#databricks bundle generate job]] |
| s68 | › › Options | L752-775 | prose | *--bind Automatically bind the generated resource with the existing one in the workspace. | [[dbx-bundle-command-group#Options (18)]] |
| s69 | › › Examples | L776-798 | prose, code:bash, code:yaml | The following example generates a new hello_job.yml file in the resources bundle project folder containing the YAML below, and downloads the simple_notebook.py to the src project folder. Contains code bash, yaml. | [[dbx-bundle-command-group#Examples (17)]] |
| s70 | › databricks bundle generate pipeline | L799-809 | prose, callout, code:text | Generate bundle configuration for an existing pipeline. Contains code text. | [[dbx-bundle-command-group#databricks bundle generate pipeline]] |
| s71 | › › Options | L810-833 | prose | *--bind Automatically bind the generated resource with the existing one in the workspace. | [[dbx-bundle-command-group#Options (19)]] |
| s72 | › › Examples | L834-841 | prose, code:bash | The following example generates configuration for an existing pipeline: Contains code bash. | [[dbx-bundle-command-group#Examples (18)]] |
| s73 | databricks bundle init | L842-849 | prose, code:text | Initialize a new bundle using a bundle template. Contains code text. | [[dbx-bundle-command-group#databricks bundle init]] |
| s74 | › › Arguments | L850-855 | prose | *TEMPLATE_PATH Template to use for initialization (optional) | [[dbx-bundle-command-group#Arguments (11)]] |
| s75 | › › Options | L856-879 | prose | *--branch string Git branch to use for template initialization *--config-file string JSON file containing key value pairs of input parameters required for template initialization. | [[dbx-bundle-command-group#Options (20)]] |
| s76 | › › Examples | L880-912 | prose, code:bash×5 | The following example prompts with a list of default bundle templates from which to choose: The following example initializes a bundle using the default Python template: To create a bundle using a custom bundle… Contains code bash×5. | [[dbx-bundle-command-group#Examples (19)]] |
| s77 | databricks bundle open | L913-920 | prose, code:text | Navigate to a bundle resource in the workspace, specifying the resource to open. Contains code text. | [[dbx-bundle-command-group#databricks bundle open]] |
| s78 | › › Options | L921-928 | prose | *--force-pull Skip local cache and load the state from the remote workspace Global flags | [[dbx-bundle-command-group#Options (21)]] |
| s79 | › › Examples | L929-936 | prose, code:bash | The following example launches a browser and navigates to the baby_gender_by_county dashboard in the bundle in the Databricks workspace that is configured for the bundle: Contains code bash. | [[dbx-bundle-command-group#Examples (20)]] |
| s80 | databricks bundle plan | L937-946 | prose, code:text | Show the deployment plan for the current bundle configuration. Contains code text. | [[dbx-bundle-command-group#databricks bundle plan]] |
| s81 | › › Options | L947-962 | prose | *-c, --cluster-id string Override cluster in the deployment with the given cluster ID. | [[dbx-bundle-command-group#Options (22)]] |
| s82 | › › Examples | L963-975 | prose, code:bash, code:output | The following example outputs the deployment plan for a bundle that builds a Python wheel, and defines a job and a pipeline: Contains code bash, output. | [[dbx-bundle-command-group#Examples (21)]] |
| s83 | databricks bundle run | L976-983 | prose, code:text | Run a job, pipeline, app, or script. Contains code text. | [[dbx-bundle-command-group#databricks bundle run]] |
| s84 | › Pass job parameters | L984-1008 | prose, callout, code:bash×3 | To pass job parameters, use the --params option, followed by comma-separated key-value pairs, where the key is the parameter name. Contains code bash×3. | [[dbx-bundle-command-group#Pass job parameters]] |
| s85 | › Run specific job tasks | L1009-1027 | prose, list, code:bash×2 | To run only specific tasks in a job instead of the entire job, use the --only option with a comma-separated list of task keys. Contains code bash×2. | [[dbx-bundle-command-group#Run specific job tasks]] |
| s86 | › Validate a pipeline | L1028-1035 | prose, code:bash | If you want to do a pipeline validation run, use the --validate-only option, as shown in the following example: Contains code bash. | [[dbx-bundle-command-group#Validate a pipeline]] |
| s87 | › Run an app | L1036-1049 | prose, callout, code:bash | For Databricks Apps, databricks bundle run starts or restarts the app with the most recently deployed source code. Contains code bash. | [[dbx-bundle-command-group#Run an app]] |
| s88 | › Execute scripts | L1050-1070 | prose, list, code:bash×2, code:yaml | To execute scripts such as integration tests with a bundle's configured authentication credentials, you can either run scripts inline or run a script defined in the bundle configuration. Contains code bash×2, yaml. | [[dbx-bundle-command-group#Execute scripts]] |
| s89 | › › Arguments | L1071-1076 | prose | *KEY The unique identifier of the resource to run (optional) | [[dbx-bundle-command-group#Arguments (12)]] |
| s90 | › › Options | L1077-1088 | prose | *--no-wait Don't wait for the run to complete. | [[dbx-bundle-command-group#Options (23)]] |
| s91 | › › › Job Flags | L1089-1100 | prose | The following flags are job-level flags. | [[dbx-bundle-command-group#Job Flags]] |
| s92 | › › › Job Task Flags | L1101-1136 | prose | The following flags are task-level parameter flags. | [[dbx-bundle-command-group#Job Task Flags]] |
| s93 | › › › Pipeline Flags | L1137-1160 | prose | The following flags are pipeline flags. | [[dbx-bundle-command-group#Pipeline Flags]] |
| s94 | › › Examples | L1161-1198 | prose, code:bash×6 | The following example runs a job hello_job in the default target: The following example runs a job hello_job within the context of a target declared with the name dev: The following example cancels and restarts an… Contains code bash×6. | [[dbx-bundle-command-group#Examples (22)]] |
| s95 | databricks bundle schema | L1199-1206 | prose, code:text | Display JSON Schema for the bundle configuration. Contains code text. | [[dbx-bundle-command-group#databricks bundle schema]] |
| s96 | › › Options | L1207-1210 | prose | Global flags | [[dbx-bundle-command-group#Options (24)]] |
| s97 | › › Examples | L1211-1224 | prose, code:bash×2 | The following example outputs the JSON schema for the bundle configuration: To output the bundle configuration schema as a JSON file, run the bundle schema command and redirect the output to a JSON file. Contains code bash×2. | [[dbx-bundle-command-group#Examples (23)]] |
| s98 | databricks bundle summary | L1225-1235 | prose, callout, code:text | Output a summary of a bundle's identity and resources, including deep links for resources so that you can easily navigate to the resource in the Databricks workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle summary]] |
| s99 | › › Options | L1236-1243 | prose | *--force-pull Skip local cache and load the state from the remote workspace Global flags | [[dbx-bundle-command-group#Options (25)]] |
| s100 | › › Examples | L1244-1271 | prose, code:bash, code:text | The following example outputs a summary of a bundle's deployed resources: The following output is the summary of a bundle named my_pipeline_bundle that defines a job and a pipeline: Contains code bash, text. | [[dbx-bundle-command-group#Examples (24)]] |
| s101 | databricks bundle sync | L1272-1284 | prose, callout, code:text | Perform a one-way synchronization of a bundle's file changes within a local filesystem directory, to a directory within a remote Databricks workspace. Contains code text. | [[dbx-bundle-command-group#databricks bundle sync]] |
| s102 | › › Options | L1285-1308 | prose | *--dry-run Simulate sync execution without making actual changes *--full Perform full synchronization (default is incremental) *--interval duration File system polling interval (for --watch) (default 1s) *--output… | [[dbx-bundle-command-group#Options (26)]] |
| s103 | › › Examples | L1309-1328 | prose, code:bash×3 | The following example performs a dry run sync: The following example watches for changes and syncs automatically: The following example performs a full synchronization: Contains code bash×3. | [[dbx-bundle-command-group#Examples (25)]] |
| s104 | databricks bundle validate | L1329-1354 | prose, callout, code:text, code:output | Validate bundle configuration files are syntactically correct. Contains code text, output. | [[dbx-bundle-command-group#databricks bundle validate]] |
| s105 | › › Options | L1355-1358 | prose | Global flags | [[dbx-bundle-command-group#Options (27)]] |
| s106 | › › Examples | L1359-1366 | prose, code:bash | The following example validates the bundle configuration: Contains code bash. | [[dbx-bundle-command-group#Examples (26)]] |
| s107 | Global flags | L1367-1408 | prose | *--debug Whether to enable debug logging. | [[dbx-bundle-command-group#Global flags]] |
