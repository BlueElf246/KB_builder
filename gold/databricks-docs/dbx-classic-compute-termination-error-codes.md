---
topic: databricks-docs
sources: [dbxdoc-classic-compute-termination-error-codes#s0-s41]
updated: 2026-11-30
---

# Classic compute termination error codes

Trang tài liệu chính thức Databricks (AWS): Troubleshoot common cluster termination error codes in Databricks, including cloud-specific errors for AWS, Azure, and GCP. Bài giữ nguyên nội dung gốc (tiếng Anh) của 42 mục, gồm 45 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Lỗi khởi động cluster, xung đột thư viện, out-of-memory" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-classic-compute-termination-error-codes#s0]

This article provides troubleshooting guidance for common cluster termination error codes. Use the error code from your [cluster event log](https://docs.databricks.com/aws/en/compute/clusters-manage#event-log) to find the relevant cause and recommended fix.

## AWS_INSUFFICIENT_FREE_ADDRESSES_IN_SUBNET_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s1]

The AWS subnet has insufficient free IP addresses to launch the requested instances.

**Example error message**

```
Not enough free addresses in subnet subnet-[REDACTED] (Service: AmazonEC2; Status Code: 400; Error Code: InvalidParameterValue; Request ID: [REDACTED]; Proxy: null)
```

**Troubleshooting steps**

1. Check the subnet CIDR range and available IP addresses in the AWS Console.
2. Review the number of instances currently running in the subnet.
3. Check for unused elastic network interfaces that may be consuming IP addresses.
4. Verify whether there are IP address reservations in the subnet.

**Recommended fix**

Update your cluster to use a different availability zone with sufficient IP addresses, use the `auto` availability zone setting, expand the subnet CIDR range, or clean up unused network resources. If the issue persists, contact Databricks support.

## AWS_INSUFFICIENT_INSTANCE_CAPACITY_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s2]

AWS does not have sufficient capacity for the requested instance type in the selected availability zone.

**Example error messages**

```
We currently do not have sufficient c4.8xlarge capacity in the Availability Zone you requested (us-east-1d). Our system will be working on provisioning additional capacity. You can currently get c4.8xlarge capacity by not specifying an Availability Zone in your request or choosing us-east-1a, us-east-1b, us-east-1c, us-east-1e, us-east-1f.
```
```
There is no Spot capacity available that matches your request. (Service: AmazonEC2; Status Code: 500; Error Code: InsufficientInstanceCapacity; Request ID: [REDACTED]; Proxy: null)
```

**Troubleshooting steps**

1. Verify the instance type and availability zone in your cluster configuration.
2. Check whether the issue affects spot instances only or also affects on-demand instances.
3. Review the [AWS Service Health Dashboard](https://health.aws.amazon.com/health/status) for known capacity issues.
4. Test with different instance types in the same family.

**Recommended fix**

Try launching in a different availability zone, use the `auto` availability zone setting, switch to a different instance type, or use on-demand instances instead of spot. For persistent capacity issues, contact AWS support.

To reduce future stockout errors, ask your workspace admin to enable [flexible node types](https://docs.databricks.com/aws/en/compute/flexible-node-types) so that Databricks automatically falls back to compatible instance types when your preferred type is unavailable. Flexible node types are not available for GPU instance types.

## AWS_RESOURCE_QUOTA_EXCEEDED   ^[dbxdoc-classic-compute-termination-error-codes#s3]

The cluster launch would exceed the AWS account's quota for the requested resource type.

**Troubleshooting steps**

1. Check the [AWS Service Quotas console](https://console.aws.amazon.com/servicequotas/) for current limits and usage.
2. Identify which specific quota is exceeded (instances, volumes, IPs, and so on).
3. Review resource usage across all regions.
4. Check for resources that can be cleaned up.

**Recommended fix**

Request a quota increase through the AWS Service Quotas console, clean up unused resources, distribute workloads across regions, or use different instance types. Contact AWS support for quota increase requests.

## BOOTSTRAP_TIMEOUT_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s4]

The VM bootstrap process timed out due to network connectivity issues, slow artifact downloads, or issues with the cloud provider. The bootstrap timeout is 700 seconds.

**Example error message**

```
[id: InstanceId([REDACTED]), status: INSTANCE_INITIALIZING, ...] with threshold 700 seconds timed out after 703891 milliseconds. Instance bootstrap inferred timeout reason: UnknownReason
```

**Troubleshooting steps**

1. Check connectivity to Databricks artifact storage.
2. Verify connectivity to the Databricks control plane.
3. Check DNS resolution for Databricks endpoints.
4. Verify firewall and security group rules.
5. Test whether the issue is consistent or intermittent.

**Recommended fix**

Ensure network connectivity to Databricks storage and control plane. Configure service endpoints or VPC endpoints for better network performance. Review firewall, DNS, and routing configuration. Contact Databricks support if network configuration is verified, but timeouts persist.

## CLOUD_OPERATION_CANCELLED   ^[dbxdoc-classic-compute-termination-error-codes#s5]

The cluster was terminated because an underlying cloud provider operation was cancelled before the instance launch completed.

**Example error message**

```
Cluster terminated because an underlying cloud operation was cancelled. GCP Error: GCE Operation failed: Operation was canceled by user ''.
```

**Troubleshooting steps**

1. Check cluster event logs for cloud provider error codes and messages.
2. Review whether a concurrent operation or automation cancelled the cloud resource.
3. Check cloud provider activity logs for cancelled operations.
4. Verify whether the issue is transient or reproducible.

**Recommended fix**

Retry the cluster launch. If the cancellation was caused by external automation or manual intervention, resolve the conflicting operation before retrying. Contact your cloud provider support first if the issue persists without an identifiable cause. Contact Databricks support if the cloud provider cannot identify the cause.

## CLOUD_PROVIDER_RESOURCE_STOCKOUT_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s6]

The cloud provider could not allocate the requested VM resources due to cluster configuration constraints such as instance type, availability zone, or placement settings.

**Example error message**

```
The VM launch failed due to restrictive constraint. To reduce future stockout errors, enable flexible node types if not already enabled so Databricks can automatically fall back to alternative instance types.
```

**Troubleshooting steps**

1. Review the cluster instance type and availability zone configuration.
2. Check whether flexible node types or automatic fallback is enabled.
3. Verify that the requested instance type is available in the selected zone.
4. Review cluster event logs for constraint or placement details.

**Recommended fix**

Enable [flexible node types](https://docs.databricks.com/aws/en/compute/flexible-node-types), try a different availability zone, or select alternative instance types. Update compute policies or instance type allowlists to include fallback options. Contact Databricks support if configuration changes do not resolve the stockout.

## CLOUD_PROVIDER_LAUNCH_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s7]

The cloud provider failed to launch the requested VM instance. This is usually a cloud-provider-side issue.

**Example error message**

```
Reason: CLOUD_PROVIDER_LAUNCH_FAILURE (CLOUD_FAILURE). Parameters: databricks_error_message:VM launch failed because AWS returned internal error. [details] Server.InternalError: Internal error on launch(OnDemand), instance_id:[REDACTED], aws_api_error_code:Server.InternalError
```

**Troubleshooting steps**

1. Check the `aws_error_message` in the error parameters for the specific cloud-provider failure.
1. Check the cloud provider status page for ongoing incidents in your region.
2. Review quota limits and subnet capacity if the error mentions these.

**Recommended fix**

Try again later, as most cloud provider launch failures are transient. If the issue still occurs, contact your cloud provider support with the specific detailed error from the details.

## CLUSTER_OPERATION_TIMEOUT   ^[dbxdoc-classic-compute-termination-error-codes#s8]

An internal cluster operation exceeded its deadline before the cluster reached the running state, so the cluster was terminated. This indicates a problem on the Databricks or cloud-provider side rather than a problem with your workload. The specific cause varies and is usually transient, so this error typically clears on retry.

**Example error message**

```
Cluster '[REDACTED]' was terminated. Reason: CLUSTER_OPERATION_TIMEOUT (SERVICE_FAULT). Parameters: databricks_error_message:Instance placement request [REDACTED] exceeds deadline.
```

**Recommended fix**

Retry the job or cluster launch. If the failures persist or recur across many runs, contact Databricks support with the cluster ID and the timestamp of a failed launch.

## COMMUNICATION_LOST   ^[dbxdoc-classic-compute-termination-error-codes#s9]

The cluster was terminated because the control plane lost communication with the instance. This may be caused by unexpected instance state, instance termination, or network-level issues where the control plane cannot ping the instance for a prolonged period.

**Example error message**

```
Cluster '[REDACTED]' was terminated. Reason: COMMUNICATION_LOST (CLOUD_FAILURE). Parameters: instance_id:[REDACTED], databricks_error_message:Node health check failed.
```

**Troubleshooting steps**

1. Check the network configuration between the Databricks compute plane and the SCC relay endpoint. If there is a firewall or proxy between them, it might block the health check communication. Consult with your network administrator.
2. Check CPU and memory usage of the node on cluster metrics. If resources are exhausted, the instance may not respond to the health check. Consider using a bigger instance type.
3. Check with your cloud provider if the instance was terminated or impaired externally (for example, AWS instance retirement, Azure host maintenance).
4. Review Spark driver and executor logs for errors that may have caused the instance to become unresponsive (for example, OOM or long GC pauses).

**Recommended fix**

Review firewall and proxy settings with your network administrator. If the error was caused by the cloud provider terminating the instance, try again later. If it was caused by resource exhaustion, consider upgrading to a larger instance type. If the issue persists, contact Databricks support.

## CONTROL_PLANE_REQUEST_FAILURE / CONTROL_PLANE_REQUEST_FAILURE_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s10]

The VM bootstrap process failed because the instance could not reach the Databricks control plane to retrieve bootstrap steps. Both error codes share the same underlying failure and troubleshooting guidance. `CONTROL_PLANE_REQUEST_FAILURE_DUE_TO_MISCONFIG` is typically reported when the workspace has a history of similar control plane connectivity failures.

**Example error messages**

```
Failed to get instance bootstrap steps from the Databricks Control Plane. Please check that instances have connectivity to the Databricks Control Plane.
```
```
Network health check reported that instance is unable to reach Databricks Control Plane. Please check that instances have connectivity to the Databricks Control Plane. Instance bootstrap inferred timeout reason: NetworkHealthCheck_CP_Failed
```

**Troubleshooting steps**

1. Decode any Base64-encoded error messages in the cluster event log.
2. Check DNS settings in your network configuration.
3. Review firewall rules and network security settings.
4. Test control plane connectivity from a VM in the same network.
5. Verify custom DNS servers are functional and reachable.

**Recommended fix**

Verify DNS server configuration and reachability. Ensure firewall rules allow outbound traffic to the Databricks control plane.

Contact Databricks support if the network configuration appears correct, but the issue persists.

## DOCKER_CONTAINER_CREATION_EXCEPTION   ^[dbxdoc-classic-compute-termination-error-codes#s11]

The cluster failed to create the Docker container on the instance due to a container setup error.

**Example error message**

```
Failed to launch container due to an error while creating the container. Please revisit your container setup
```

**Troubleshooting steps**

1. Verify the custom Docker image configuration and entrypoint settings.
2. Check whether the container requires root privileges or unsupported capabilities.
3. Review cluster event logs for detailed container creation errors.

**Recommended fix**

Correct the Docker container configuration based on the error message. Ensure the image follows Databricks requirements for custom containers.

For guidance on building a custom container image, see [Databricks Container Services for dedicated compute](https://docs.databricks.com/aws/en/compute/custom-containers) or [Databricks Container Services for standard compute](https://docs.databricks.com/aws/en/compute/custom-containers-standard).

Retry the cluster launch after updating the image or configuration. Contact Databricks support if the container setup appears correct.

## DOCKER_IMAGE_PULL_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s12]

The cluster failed to download the Docker image from the container registry due to network, authentication, or configuration issues.

**Example error message**

```
Failed to pull docker image: authentication required
```

**Troubleshooting steps**

1. Verify the Docker image name and tag are correct in the cluster configuration.
2. Check network connectivity to the container registry from the workspace.
3. Test registry access from a VM in the same network.
4. Verify authentication credentials for private registries.
5. Review node daemon logs for detailed error messages.

**Recommended fix**

Correct the Docker image configuration and verify authentication credentials. Ensure network rules allow access to the container registry.

For AWS ECR, configure VPC endpoints to avoid routing artifact downloads through the public internet.

Contact Databricks support if the configuration appears correct, but the issue persists.

## DOCKER_IMAGE_TOO_LARGE_FOR_INSTANCE_EXCEPTION   ^[dbxdoc-classic-compute-termination-error-codes#s13]

The Docker image size exceeds the available disk space on the selected instance type.

**Example error message**

```
Failed to launch container as the docker image is too large for the instance.
```

**Troubleshooting steps**

1. Check the Docker image size.
2. Review the instance type's disk capacity.
3. Identify unnecessary layers or files in the Docker image.
4. Check whether multiple large images are being used.

**Recommended fix**

Use an instance type with a larger disk capacity, optimize the Docker image by removing unnecessary files and layers, use multi-stage builds to reduce image size, or split functionality across multiple smaller images. Contact Databricks support for assistance with image optimization.

## DOCKER_INVALID_OS_EXCEPTION   ^[dbxdoc-classic-compute-termination-error-codes#s14]

The custom Docker container uses an operating system that is not supported for Databricks compute.

**Example error message**

```
Failed to launch container due to an invalid Docker OS. Please revisit your OS configuration.
```

**Troubleshooting steps**

1. Verify the base operating system in the custom Docker image.
2. Review Databricks documentation for supported container operating systems.
3. Check the cluster Docker image configuration for the correct image reference.

**Recommended fix**

Rebuild the Docker image using a supported operating system base image. Databricks recommends using a Databricks base image. Ubuntu and Alpine Linux are also supported.

For guidance on building a custom container image, see [Databricks Container Services for dedicated compute](https://docs.databricks.com/aws/en/compute/custom-containers) or [Databricks Container Services for standard compute](https://docs.databricks.com/aws/en/compute/custom-containers-standard).

Update the cluster configuration with the corrected image and retry the launch. Contact Databricks support if the OS should be supported.

## EOS_SPARK_IMAGE   ^[dbxdoc-classic-compute-termination-error-codes#s15]

The Databricks Runtime (DBR) version configured for the cluster has reached end of support (EOS).

**Example error message**

```
Spark image release__11.0.x-snapshot-cpu-ml-scala2.12__databricks-universe__head__[REDACTED]__format-2 does not exist with exit code 2
```

**Troubleshooting steps**

1. Check the DBR version in the cluster configuration.
2. Review the [Databricks Runtime release notes](https://docs.databricks.com/aws/en/release-notes/runtime/) for EOS dates.
3. Identify which DBR versions are currently supported.
4. Check whether notebooks or jobs have DBR version dependencies.

**Recommended fix**

Update the cluster configuration to use a supported Databricks Runtime version. Review compatibility requirements for libraries and code before deploying to production. Contact Databricks support if you need assistance with DBR migration.

## GLOBAL_INIT_SCRIPT_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s16]

A [global init script](https://docs.databricks.com/aws/en/init-scripts/global), which a workspace admin configures to run on every applicable cluster in the workspace, failed to run at startup, preventing the cluster from launching. Global init scripts run on dedicated (single-user) and no-isolation clusters, but not on standard (shared) clusters. Because the script runs on every applicable cluster, a single failure can block cluster launches across the workspace. This points to the script or its configuration rather than a problem on the Databricks side. There are two failure modes:

- The script could not be fetched. Databricks could not read the script from its configured location, often because the file does not exist at that path or its identity lacks permission to read it.
- The script ran and exited with a non-zero status.

Global init scripts are managed by workspace admins, so resolving this may require an admin to do so rather than the user launching the cluster. A failure in a [cluster-scoped init script](https://docs.databricks.com/aws/en/init-scripts/cluster-scoped) instead surfaces as [INIT\_SCRIPT\_FAILURE](#init-script-failure).

**Example error message**

```
An admin configured global init script failed. Global init script [REDACTED] failed: Script exit status is non-zero
```

**Troubleshooting steps**

1. Read the init script output in the init script logs to find which global script failed and why. See [Init script logging](https://docs.databricks.com/aws/en/init-scripts/logs).
2. If the script could not be fetched, verify it still exists at the configured path and that its identity has permission to read it and any files it references from storage.
3. If the script ran and exited non-zero, review its output for the failing command. If it installs packages, confirm the package repositories are reachable from the cluster's network.

**Recommended fix**

Have a workspace admin fix the cause identified in the init script logs: correct the script's path or storage permissions if it could not be fetched, or fix the failing command if it ran and exited with a non-zero status. Contact Databricks support if the script and its configuration appear correct.

## INIT_SCRIPT_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s17]

A [cluster-scoped init script](https://docs.databricks.com/aws/en/init-scripts/cluster-scoped) failed during startup, preventing the cluster from launching. Init scripts run on the driver and every worker node, so a failure on any node can terminate the cluster. There are two failure modes:

- The script could not be loaded from its configured location.
- The script loaded but failed while running, returning a non-zero exit status.

The error message names the failing script's path and includes the underlying error. A failure in a [global init script](https://docs.databricks.com/aws/en/init-scripts/global) instead surfaces as [GLOBAL\_INIT\_SCRIPT\_FAILURE](#global-init-script-failure).

**Example error message**

```
Cluster scoped init script /Volumes/[REDACTED]/init.sh failed: Script exit status is non-zero
```

**Troubleshooting steps**

For either failure mode, start by reviewing the init script logs to identify the cause:

1. On the failed compute details page, click the **Configuration** tab. Click the **Advanced** toggle, then the **Logging** tab. Note the cluster log delivery destination and **Log path** (or see both in the API's `cluster_log_conf` object).
2. If log delivery was not enabled for the failed launch, edit the compute configuration:
	- For all-purpose compute, click **Edit**.
	- For job compute, open the job and click **Configure** in the **Compute** section at the bottom right of the page.
	Click the **Advanced** toggle, then the **Logging** tab. Select a destination type and enter a **Log path**. Retry the compute launch or rerun the job to collect logs. See [Compute log delivery](https://docs.databricks.com/aws/en/compute/configure#cluster-log-delivery) for destination requirements.
3. At the log delivery destination, open `<log-path>/<cluster-id>/init_scripts`, where `<log-path>` is the **Log path** from the **Logging** tab. The cluster ID is the value after `/clusters/` in the cluster page's URL.
4. Open the node subdirectories (`<cluster-id>_<container-ip>`). Use the timestamps and script names in the filenames to find the logs for the failed launch. Read the `.stderr.log` files for error output and the `.stdout.log` files for standard output. See [Where are init script logs written?](https://docs.databricks.com/aws/en/init-scripts/logs#init-script-log) for log access examples.
5. If the script could not be loaded, verify that it exists at the configured init script path and that the identity used by the cluster can read it. The identity depends on the cluster's access mode. See [Cluster-scoped init scripts](https://docs.databricks.com/aws/en/init-scripts/cluster-scoped).
6. If the script ran but exited with a non-zero status, find the failing command in the log output. For package installation failures, check that the package repositories are reachable from the cluster's network.

**Recommended fix**

Correct the path, permissions, or failing command identified in the logs, then retry the cluster launch. If the failure persists, contact Databricks support with the cluster ID, failing script path, and relevant log output.

## INSTANCE_POOL_MAX_CAPACITY_REACHED   ^[dbxdoc-classic-compute-termination-error-codes#s18]

The instance pool has reached its configured maximum capacity limit and cannot provide additional instances.

**Example error message**

```
Instance pool is full, please consider increasing the pool size
```

**Troubleshooting steps**

1. Check the instance pool configuration for the maximum capacity setting.
2. Review how many instances are currently in use from the pool.
3. Identify which clusters are using the pool.
4. Check whether there are idle instances that can be freed.

**Recommended fix**

Increase the instance pool maximum capacity, create additional instance pools to distribute load, terminate idle clusters using the pool, or configure clusters to use different pools. Review pool sizing based on concurrent workload requirements.

## INSTANCE_POOL_NOT_FOUND   ^[dbxdoc-classic-compute-termination-error-codes#s19]

The cluster references an instance pool that does not exist or is no longer active.

**Example error message**

```
Instances could not be provisioned for the cluster since the instance pool is no longer active
```

**Troubleshooting steps**

1. Verify the instance pool ID in the cluster configuration.
2. Check whether the instance pool was deleted or deactivated.
3. Review cluster and job configurations for stale instance pool references.
4. Confirm the instance pool exists in the same workspace as the cluster.

**Recommended fix**

Update the cluster configuration to use an existing instance pool, or remove the instance pool reference to launch instances directly. Recreate the instance pool if needed. Contact Databricks support if the instance pool should exist but cannot be found.

## INSTANCE_UNREACHABLE / INSTANCE_UNREACHABLE_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s20]

Instances are unreachable due to network misconfiguration, firewall rules, or connectivity issues. Both error codes share the same underlying failure and troubleshooting guidance. `INSTANCE_UNREACHABLE_DUE_TO_MISCONFIG` is typically reported when the workspace has a history of similar connectivity failures.

**Example error message**

```
Bootstrap completes in the VM but control plane failed to reach the node. Please review your network configuration or firewall settings to allow Databricks to reach the node.
```

**Troubleshooting steps**

1. Review firewall rules and network security settings for required inbound ports.
2. Test connectivity from the control plane to the instance network.
3. Check for asymmetric routing issues.
4. Review firewall logs for dropped connections.
5. Verify that instances have the correct security group assignments.

**Recommended fix**

Ensure security groups or NSGs allow required inbound traffic from the Databricks control plane. Verify that route tables enable bidirectional communication. Contact Databricks support for assistance with network connectivity troubleshooting.

## INVALID_ARGUMENT   ^[dbxdoc-classic-compute-termination-error-codes#s21]

Invalid configuration parameters, missing secrets, incorrect permissions, or misconfigured cluster settings prevented the cluster from starting.

**Example error message**

```
com.databricks.backend.manager.secret.SecretPermissionDeniedException: User does not have permission with scope: [REDACTED] and key: [REDACTED]
```

**Troubleshooting steps**

1. Review the error message to identify the specific invalid parameter.
2. For secret errors, verify the secret scope and key exist using the Databricks Secrets API.
3. Check user or service principal permissions for accessing secrets.
4. Review the cluster configuration for syntax errors.
5. Check init scripts for configuration errors.

**Recommended fix**

Correct the invalid parameter based on the error message. For secrets, verify scope and key existence, check permissions, and ensure network connectivity to secret providers. Validate all cluster configuration against the documentation. Contact Databricks support if the configuration appears correct.

## INVALID_SPARK_IMAGE   ^[dbxdoc-classic-compute-termination-error-codes#s22]

A cluster node could not set up the Spark container because the Databricks Runtime image could not be retrieved during startup, so the cluster failed to launch. This points to a problem on the Databricks side rather than your cluster configuration. The most common cause is that the runtime image was not available in your region's artifact storage, so nodes could not download it.

This error indicates that the requested runtime version is valid. If it were an unknown or mistyped Databricks Runtime version, it would be rejected up front with an `INVALID_PARAMETER_VALUE` API error during cluster creation, so it would never reach launch. A version that has reached end of support instead surfaces as [EOS\_SPARK\_IMAGE](#eos-spark-image).

**Example error message**

```
Cluster '[REDACTED]' was terminated. Reason: INVALID_SPARK_IMAGE (SERVICE_FAULT). Parameters: databricks_error_message:Spark image [REDACTED] does not exist.
```

**Recommended fix**

Retry the cluster launch. If the failure persists, contact Databricks support with the cluster ID, the Databricks Runtime version, and the timestamp of a failed launch, so the runtime image can be republished to your region.

## INVALID_WORKER_ENVIRONMENT   ^[dbxdoc-classic-compute-termination-error-codes#s23]

The cluster failed to launch because the worker environment does not exist.

This error can occur immediately after workspace creation, while the worker environment is still being provisioned.

**Example error message**

```
[details] NO_SUCH_WORKER_ENVIRONMENT_EXCEPTION: Delegate unexpected exception during asynchronous instance launch com.databricks.backend.manager.util.WorkerEnvironmentNotFoundException: Worker environment
```

**Troubleshooting steps**

1. Check when the workspace was created. If it was created recently, the worker environment may still be provisioning.
2. Review cluster event logs for worker environment error details.

**Recommended fix**

Wait several minutes after workspace creation, then retry the cluster launch.

Contact Databricks support if the error persists on an active workspace that was not recently created.

## NETWORK_CHECK_CONTROL_PLANE_FAILURE / NETWORK_CHECK_CONTROL_PLANE_FAILURE_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s24]

A pre-bootstrap network health check failed when attempting to reach the Databricks control plane. Both error codes share the same underlying failure and troubleshooting guidance. `NETWORK_CHECK_CONTROL_PLANE_FAILURE_DUE_TO_MISCONFIG` is typically reported when the workspace has a history of similar network health check failures.

**Example error message**

```
Instance failed network health check before bootstrapping with fatal error: X_NHC_CONTROL_PLANE_UNREACHABLE
1 failed component(s): control_plane
Retryable: true
```

**Troubleshooting steps**

1. Review cluster event logs for specific connection failure details.
2. Test control plane connectivity from a VM in the same network.
3. Check DNS resolution for Databricks control plane endpoints.
4. Check whether a firewall is intercepting or blocking traffic.
5. Verify firewall rules and route tables allow outbound HTTPS traffic.

**Recommended fix**

Verify that security group or NSG rules allow outbound traffic to the Databricks control plane. Correct DNS, firewall, and routing configuration as needed. If using UDR with a firewall, ensure Databricks service tags route to the internet. Contact Databricks support if network configuration is verified correct but the health check still fails.

## NETWORK_CHECK_DNS_SERVER_FAILURE / NETWORK_CHECK_DNS_SERVER_FAILURE_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s25]

A pre-bootstrap network health check failed because the VM cannot reach the configured DNS server. Both error codes share the same underlying failure and troubleshooting guidance. `NETWORK_CHECK_DNS_SERVER_FAILURE_DUE_TO_MISCONFIG` is typically reported when the workspace has a history of similar network health check failures.

**Example error message**

```
[details] X_NHC_DNS_SERVER_UNREACHABLE: Instance failed network health check before bootstrapping with fatal error: X_NHC_DNS_SERVER_UNREACHABLE
4 failed component(s): control_plane dns_server internet storage
Retryable: true
```

**Troubleshooting steps**

1. Verify DNS server IP addresses configured for the subnet or VNet.
2. Test DNS server reachability from a VM in the same network.
3. Check firewall rules that may block DNS traffic on port 53.
4. Review custom DNS server configuration, forwarders, and conditional forwarding rules.
5. Test DNS resolution for Databricks control plane and storage endpoints from a VM in the same network.
6. Check for typos or unreachable DNS server IP addresses in network configuration.

**Recommended fix**

Ensure DNS servers are reachable and functional from the compute plane network. Update firewall or NSG rules to allow DNS traffic. If a custom DNS server is unreachable or misconfigured, consider switching to the cloud provider's default DNS. Correct DNS server configuration and ensure compute instances can resolve Databricks endpoints. Contact Databricks support if DNS configuration is verified but lookups still fail.

## NETWORK_CHECK_METADATA_ENDPOINT_FAILURE / NETWORK_CHECK_METADATA_ENDPOINT_FAILURE_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s26]

A pre-bootstrap network health check failed because the VM cannot reach the cloud provider's instance metadata service at the link-local address `169.254.169.254`. During bootstrap, the VM queries this service for its identity token and instance metadata. The check fails if any probed endpoint fails. Both error codes share the same underlying failure and troubleshooting guidance. `NETWORK_CHECK_METADATA_ENDPOINT_FAILURE_DUE_TO_MISCONFIG` is typically reported when the workspace has a history of similar network health check failures.

The `failed component(s)` line reports `metadata_endpoint`. The specific endpoint that failed is named by endpoint type in the failure detail. Possible endpoints are:

- `metadata_token`: the Instance Metadata Service Version 2 (IMDSv2) token endpoint (`http://169.254.169.254/latest/api/token`, requested with `PUT`). This is probed first, and the identity and instance ID endpoints are only probed after it succeeds.
- `identity`: `http://169.254.169.254/latest/dynamic/instance-identity/pkcs7`
- `instance_id`: `http://169.254.169.254/latest/meta-data/instance-id`

**Example error message**

```
Instance failed network health check before bootstrapping with fatal error: X_NHC_METADATA_ENDPOINT_UNREACHABLE
1 failed component(s): metadata_endpoint
Retryable: true
```

**Troubleshooting steps**

1. Review cluster event logs for the endpoint type in the failure detail.
2. Confirm that traffic to the link-local metadata address (`169.254.169.254`) is not blocked or redirected by a firewall, proxy, or user-defined route (UDR).
3. Check that no custom route table sends link-local traffic through an appliance that drops it.

**Recommended fix**

Ensure the instance metadata service at `169.254.169.254` is reachable from the compute plane subnets and is not intercepted by a firewall, proxy, or UDR. Retry the cluster launch, as metadata endpoint failures are often transient. Contact Databricks support if the endpoint is reachable but the health check still fails.

## NETWORK_CHECK_MULTIPLE_COMPONENTS_FAILURE / NETWORK_CHECK_MULTIPLE_COMPONENTS_FAILURE_DUE_TO_MISCONFIG   ^[dbxdoc-classic-compute-termination-error-codes#s27]

A pre-bootstrap network health check failed across multiple network components such as the control plane, storage, DNS, or internet connectivity. Both error codes share the same underlying failure and troubleshooting guidance. `NETWORK_CHECK_MULTIPLE_COMPONENTS_FAILURE_DUE_TO_MISCONFIG` is typically reported when the workspace has a history of similar network health check failures.

The `failed component(s)` line in the error message lists the specific components that failed. Use the following table to find the dedicated troubleshooting section for each component. When multiple components fail together, the root cause is usually shared (for example, a DNS or firewall change).

| Component in message | Meaning | Troubleshooting section |
| --- | --- | --- |
| `nic` | VM network interface (down or missing route) | [NETWORK\_CHECK\_NIC\_FAILURE](#network-check-nic-failure) |
| `dns_server` | Configured DNS server unreachable | [NETWORK\_CHECK\_DNS\_SERVER\_FAILURE](#network-check-dns-server-failure) |
| `metadata_endpoint` | Cloud instance metadata service (`169.254.169.254`) | [NETWORK\_CHECK\_METADATA\_ENDPOINT\_FAILURE](#network-check-metadata-endpoint-failure) |
| `storage` | Databricks artifact storage | [NETWORK\_CHECK\_STORAGE\_FAILURE](#network-check-storage-failure) |
| `control_plane` | Databricks control plane | [NETWORK\_CHECK\_CONTROL\_PLANE\_FAILURE](#network-check-control-plane-failure) |
| `internet` | General outbound internet connectivity | Not a standalone code; use it as a signal of a broad egress or DNS problem affecting the components above. |

**Example error message**

```
Instance failed network health check before bootstrapping with fatal error: X_NHC_MULTIPLE_COMPONENTS_FAILURE
3 failed component(s): control_plane internet storage
Retryable: false
```

**Troubleshooting steps**

1. Review cluster event logs to identify which components failed the health check.
2. Test connectivity to control plane, storage, and DNS endpoints from a VM in the same network.
3. Check for broad network outages or firewall changes.
4. Verify whether the issue is transient or persistent.
5. Review recent changes to firewall, DNS, proxy, or routing configuration.
6. Check whether a customer-managed VPC or VNet injection configuration blocks required traffic.

**Recommended fix**

Address the underlying network connectivity issues for all failed components. Review firewall, DNS, and routing configuration holistically. Correct network misconfiguration affecting multiple endpoints and ensure settings allow access to the Databricks control plane and artifact storage. Retry the cluster launch after network issues are resolved. Contact Databricks support if multiple components fail despite verified network configuration.

## NETWORK_CHECK_NIC_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s28]

A pre-bootstrap network health check detected a network interface card (NIC) issue such as the interface being down or missing required routes.

**Example error message**

```
Instance failed network health check before bootstrapping with fatal error: X_NHC_NIC_STATE_DOWN
1 failed component(s): nic
Retryable: true
```

**Troubleshooting steps**

1. Review cluster event logs for NIC state or routing errors.
2. Verify subnet and route table configuration.
3. Review VM OS logs and metrics for NIC or host-level networking issues on cloud provider console.
4. Confirm that the VM was provisioned with no error on cloud provider console.
5. Check for cloud provider networking incidents in the region.

**Recommended fix**

Retry the cluster launch, as NIC issues are often transient. If the issue persists, review network configuration with your cloud provider or network administrator. Contact Databricks support if failures continue across multiple retry attempts.

## NETWORK_CHECK_STORAGE_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s29]

A pre-bootstrap network health check failed because the VM cannot reach Databricks artifact storage.

**Example error message**

```
[details] X_NHC_STORAGE_UNREACHABLE: Instance failed network health check before bootstrapping with fatal error: X_NHC_STORAGE_UNREACHABLE
2 failed component(s): internet storage
Retryable: true
```

**Troubleshooting steps**

1. Test connectivity to Databricks storage endpoints from a VM in the same network.
2. Verify DNS resolution for storage URLs.
3. Check firewall, proxy, and security group or NSG rules.
4. Review whether TLS inspection devices interfere with storage connections.

**Recommended fix**

Ensure firewall rules allow access to Databricks storage endpoints. Configure VPC or service endpoints where applicable. If a custom DNS server causes resolution delays or failures for storage URLs, switch to the cloud provider's default DNS or correct the DNS configuration. Contact Databricks support if storage connectivity is verified but the health check still fails.

## NETWORK_CONFIGURATION_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s30]

A network configuration error is preventing the proper setup of VMs or clusters. This code covers a general VM network setup error (for example, an incorrect route table).

It also covers two pre-bootstrap network health check cases where the VM reaches an endpoint, but the connection fails at the TLS or HTTP layer:

- An SSL error (typically from TLS inspection on a firewall or proxy), or
- An HTTP `401` (typically from workspace access restrictions such as Private Link or IP access lists).

These TLS and HTTP-authorization cases are not retryable, because a retry cannot succeed until the underlying configuration is corrected.

**Example error message (SSL error from TLS inspection)**

```
Instance failed network health check before bootstrapping with fatal error: X_NHC_STORAGE_SSL_ERROR
2 failed component(s): internet storage
Retryable: false
```

**Example error message (workspace access restriction, HTTP 401)**

```
Instance failed network health check before bootstrapping with fatal error: X_NHC_CONTROL_PLANE_HTTP_ERROR
1 failed component(s): control_plane
Retryable: false
```

**Troubleshooting steps**

1. For general setup errors, review firewall and security group or network security group (NSG) rules, route tables, subnet configuration, IP address conflicts, and DNS settings.
2. If the detailed error message shows an SSL error, inspect any firewall, proxy, or TLS-inspection device on the path to the failed endpoint. From a VM in the same subnet, capture the TLS details:
	- `curl -vvv https://<fqdn>/`
	- `openssl s_client -showcerts -connect <fqdn>:443`
	Confirm the device is not intercepting TLS with its own certificate, supports the required TLS versions and ciphers, and is not resetting connections early.
3. If the detailed error message shows an HTTP `401`, check the workspace network access setting and any Private Link configuration. Verify that the workspace hostname resolves to the private endpoint IP (with Private Link) or that the compute plane's public IP is permitted by the IP access list (with public access).

**Recommended fix**

- For general setup errors, correct the route table, security group or NSG rules, subnet CIDR ranges, and DNS configuration based on the specific error.
- For SSL errors, configure TLS inspection correctly for the Databricks storage and control plane endpoints, or bypass inspection for them.
- For `401` errors, align the workspace access mode with your network path (private endpoint or allowed public IP). Retry the cluster after making changes.

Contact Databricks support if the configuration appears correct but the failure persists.

## NPIP_TUNNEL_SETUP_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s31]

The bootstrap script failed to set up the NPIP tunnel connection within the timeout. This occurs after the cloud provider launches the instance and the bootstrap script attempts to establish the SCC relay tunnel.

**Example error message**

```
Cluster '[REDACTED]' was terminated. Reason: NPIP_TUNNEL_SETUP_FAILURE (SERVICE_FAULT). Parameters: databricks_error_message:VM setup failed due to Ngrok setup timeout. [details] NPIP_TUNNEL_SETUP_FAILURE: Instance bootstrap failed command: WaitForNgrokTunnel Failure message: Timed out waiting for ngrok tunnel to be up(OnDemand), instance_id:[REDACTED]
```

**Troubleshooting steps**

1. Check the network configuration between the SCC relay and the Databricks compute plane subnets.
2. Review firewall and proxy settings that might block tunnel setup on port 443 or 6666.

**Recommended fix**

Ensure network connectivity from the compute plane to the SCC relay endpoint. Launch an instance in the Databricks compute plane VPC/VNet and check connectivity to the SCC relay:

```
nslookup <SCC relay fqdn>
nc -vz <SCC relay fqdn> 443
```

Replace `443` with the PL port if you use private link.

If there is a firewall or proxy, verify it allows traffic to the relay on the required ports. Consult the public network configuration docs and ensure you have the right egress rules set up and can connect to SCC endpoint from your VPC/VNet. If the issue occurs even though there is no problem in your network configuration, contact Databricks support.

## RATE_LIMITED   ^[dbxdoc-classic-compute-termination-error-codes#s32]

The cluster launch was rate limited because the workspace exceeded its capacity or request limits.

**Example error message**

```
Your workspace upsize request timed out because it exceeded the workspace-level capacity limit.
```

**Troubleshooting steps**

1. Check whether multiple clusters or jobs are launching simultaneously.
2. Review concurrent cluster and job activity in the workspace.
3. Identify whether the failure occurs during peak usage periods.
4. Check cluster event logs for workspace-level throttling messages.

**Recommended fix**

Reduce concurrent cluster launches, stagger job schedules, or wait before retrying. Request a workspace capacity limit increase through Databricks support if your workload consistently requires higher concurrency. Retry the cluster launch after throttling subsides.

## REQUEST_THROTTLED   ^[dbxdoc-classic-compute-termination-error-codes#s33]

API requests to the cloud provider are being throttled due to rate limiting.

**Example error message**

```
TEMPORARILY_UNAVAILABLE: Too many requests from workspace [REDACTED]
```

**Troubleshooting steps**

1. Check whether multiple clusters are launching simultaneously.
2. Review API request rate limits for your account.
3. Identify whether other services are making concurrent API calls.
4. Check for automated systems making frequent requests.

**Recommended fix**

Reduce concurrent cluster launches, request an API rate limit increase from your cloud provider, implement exponential backoff in automation scripts, or stagger cluster launch times.

## SPOT_INSTANCE_TERMINATION   ^[dbxdoc-classic-compute-termination-error-codes#s34]

Spot or preemptible instances were terminated by the cloud provider due to capacity needs or pricing changes.

**Example error message**

```
Server.SpotInstanceTermination: Spot instance termination
```

**Troubleshooting steps**

1. Check the cluster event logs for the termination timestamp.
2. Review spot pricing history in your region.
3. Identify whether terminations occur at specific times.
4. Check whether multiple instances were terminated simultaneously.

**Recommended fix**

Switch to on-demand instances for production workloads, implement job retry logic to handle interruptions, or use a mix of on-demand and spot instances. Spot instances are best for fault-tolerant workloads.

## SPARK_IMAGE_DOWNLOAD_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s35]

The cluster failed to download the Spark container image from Databricks artifact storage during bootstrap.

**Example error message**

```
Failed to set up spark container due to an image download failure: Exception when downloading spark image:
```

**Troubleshooting steps**

1. Check connectivity to Databricks artifact storage from the compute plane network.
2. Verify DNS resolution for storage endpoints.
3. Review firewall, proxy, and security group or NSG rules.
4. Check whether the issue affects multiple clusters or a single cluster.

**Recommended fix**

Ensure network connectivity to Databricks storage endpoints. Configure VPC or service endpoints where applicable to improve download reliability. Retry the cluster launch. Contact Databricks support if connectivity is verified but downloads still fail.

## SPARK_IMAGE_NOT_FOUND   ^[dbxdoc-classic-compute-termination-error-codes#s36]

The specified Spark image does not exist in Databricks artifact storage.

**Example error message**

```
Failed to set up the Spark container on instance [REDACTED] could not find internal Spark image snapshot__17.x-snapshot-scala2.13__databricks__17.4.0_
```

**Troubleshooting steps**

1. Verify the Databricks Runtime version configured on the cluster.
2. Check whether a custom Spark image name or tag is specified.
3. Confirm the runtime version is supported in your workspace region.
4. Review recent changes to cluster or job configuration.

**Recommended fix**

Select a supported Databricks Runtime version or verify the custom Spark image exists. Update the cluster configuration to use a valid runtime version and retry the launch. Contact Databricks support if the runtime version should be available but the image cannot be found.

## SPARK_STARTUP_FAILURE   ^[dbxdoc-classic-compute-termination-error-codes#s37]

The Spark driver failed to start within the configured timeout. This may occur when the driver daemon startup was not completed within the timeout (typically 200 seconds) on the cluster driver instance.

**Example error messages**

```
Cluster '[REDACTED]' was terminated. Reason: SPARK_STARTUP_FAILURE (SERVICE_FAULT). Parameters: databricks_error_message:Spark failed to start: DEADLINE_EXCEEDED.
```
```
Cluster '[REDACTED]' was terminated. Reason: SPARK_STARTUP_FAILURE (SERVICE_FAULT). Parameters: databricks_error_message:Spark failed to start: Timed out after 200 seconds.
```

**Troubleshooting steps**

1. Review Spark configuration for misconfigurations (for example, invalid metastore URI or conflicting settings).
2. Check your init scripts for potential errors that could delay or prevent driver startup.

**Recommended fix**

Remove custom Spark configs and init scripts to isolate the issue. Try a different instance type, as hardware slowness on smaller instances can cause driver startup timeouts. If the issue persists, contact Databricks support with the cluster ID and error details.

## STORAGE_DOWNLOAD_FAILURE_SLOW   ^[dbxdoc-classic-compute-termination-error-codes#s38]

Downloading artifacts from Databricks storage is failing or too slow due to network connectivity, firewall, or DNS issues.

**Example error message**

```
Instance bootstrap failed command: Command_UpdateWorker
Failure message: Trying DNS probe for: https://[REDACTED].blob.core.windows.net/update/worker-artifacts/...
```

**Troubleshooting steps**

1. Check firewall rules for Databricks storage endpoints.
2. Verify DNS resolution for storage URLs.
3. Test download speed from a VM in the same network.
4. Review network bandwidth utilization.
5. Check for proxy or network inspection devices.
6. Verify routes to storage endpoints.

**Recommended fix**

Ensure firewall rules allow access to Databricks storage endpoints.

Configure VPC endpoints for S3 to avoid routing artifact downloads through the public internet.

Review and optimize network inspection devices if present. Contact Databricks support if connectivity to storage endpoints is verified but downloads still fail.

## STORAGE_DOWNLOAD_FAILURE_THROTTLED   ^[dbxdoc-classic-compute-termination-error-codes#s39]

Artifact downloads during bootstrap are being throttled by the cloud storage provider due to elevated load or egress limits.

**Example error message**

```
Worker artifact download servers are seeing elevated load and throttling requests.
```

**Troubleshooting steps**

1. Review cluster event logs for storage-specific throttling errors (for example, HTTP 503 or `ServerBusy`).

**Recommended fix**

Retry the cluster launch after a short delay. Contact Databricks support if the issue persists across multiple retry attempts.

## WORKSPACE_CANCELLED_ERROR   ^[dbxdoc-classic-compute-termination-error-codes#s40]

The cluster launch failed because the workspace was cancelled while the cluster was being provisioned.

**Example error message**

```
Workspace Cancelled Error
```

**Troubleshooting steps**

1. Check whether the workspace was cancelled or deleted during cluster launch.
2. Review workspace status in the account console.
3. Identify whether cluster upsize requests were in progress when the workspace was cancelled.

**Recommended fix**

Create a new workspace. Contact Databricks support if the workspace appears active but clusters still terminate with this error.

## WORKSPACE_CONFIGURATION_ERROR   ^[dbxdoc-classic-compute-termination-error-codes#s41]

Workspace-level misconfiguration is preventing cluster launch, including issues with IAM roles or service principal permissions.

**Example error message**

```
User: arn:aws:iam::[REDACTED]:user/ConsolidatedManagerIAMUser is not authorized to perform: sts:AssumeRole on resource: arn:aws:iam::[REDACTED]:role/databricks-workspace-stack-role
```

**Troubleshooting steps**

1. Review recent changes to workspace configuration.
2. Check the cloud provider console for policy or permission changes.
1. Verify the cross-account IAM role trust relationship configuration and instance profile permissions to assume required roles.

**Recommended fix**

Verify IAM role trust relationships and instance profile permissions. Review workspace security configuration.

Contact Databricks support if the workspace configuration appears correct or if the cross-account role setup needs verification.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-classic-compute-termination-error-codes]] (silver) — https://docs.databricks.com/aws/en/compute/troubleshooting/cluster-error-codes
