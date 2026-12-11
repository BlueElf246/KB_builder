---
topic: databricks-docs
sources: [dbxdoc-install-libraries#s0-s9]
updated: 2026-11-30
---

# Install libraries

Trang tài liệu chính thức Databricks (AWS): Learn how to make third-party or custom code available in Databricks using libraries. Learn about the different modes for installing libraries on Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 10 mục, gồm 0 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Lỗi khởi động cluster, xung đột thư viện, out-of-memory" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-install-libraries#s0]

> [!info]
> This section doesn't apply to compute that [manages dependencies with environments](https://docs.databricks.com/aws/en/compute/environments-mode). On that compute, you manage dependencies with base environments instead of cluster libraries.

To make third-party or custom code available to notebooks and jobs running on your compute resources, you can install a library. Libraries can be written in Python, Java, Scala, and R. You can upload Python, Java, and Scala libraries and point to external packages in PyPI, Maven, and CRAN repositories.

Databricks includes many common libraries in Databricks Runtime. To see which libraries are included in Databricks Runtime, look at the **System Environment** subsection of the [Databricks Runtime release notes](https://docs.databricks.com/aws/en/release-notes/runtime/) for your Databricks Runtime version.

## Compute-scoped libraries   ^[dbxdoc-install-libraries#s1]

You can install libraries on a compute resource so that they can be used by all notebooks and jobs running on the compute. Databricks supports Python, JAR, and R libraries. See [Compute-scoped libraries](https://docs.databricks.com/aws/en/libraries/cluster-libraries).

You can install a compute-scoped library directly from the following sources:

- A [package repository](https://docs.databricks.com/aws/en/libraries/package-repositories) such as PyPI, Maven, or CRAN
- [Workspace files](https://docs.databricks.com/aws/en/libraries/workspace-files-libraries)
- Unity Catalog [volumes](https://docs.databricks.com/aws/en/libraries/volume-libraries)
- A [cloud object storage](https://docs.databricks.com/aws/en/libraries/object-storage-libraries) location
- A path on your local machine

Not all locations are supported for all types of libraries or all compute configurations. See [Recommendations for uploading libraries](#recommendations) for configuration recommendations.

> [!important]
> Libraries can be installed from DBFS when using Databricks Runtime 14.3 LTS and below. However, any workspace user can modify library files stored in DBFS. To improve the security of libraries in a Databricks workspace, storing library files in the DBFS root is deprecated and disabled by default in Databricks Runtime 15.1 and above. See [Storing libraries in DBFS root is deprecated and disabled by default](https://docs.databricks.com/aws/en/release-notes/runtime/15.1#libraries-dbfs-deprecation).
> 
> Instead, Databricks [recommends](https://docs.databricks.com/aws/en/libraries/#recommendations) uploading all libraries, including Python libraries, JAR files, and Spark connectors, to workspace files or Unity Catalog volumes, or using library package repositories. If your workload does not support these patterns, you can also use libraries stored in cloud object storage.

For complete library support information, see [Python library support](#python-library-support), [Java and Scala library support](#jar-library-support), and [R library support](#r-library-support).

### Recommendations for uploading libraries   ^[dbxdoc-install-libraries#s2]

Databricks supports most configuration installations of Python, JAR, and R libraries, but there are some unsupported scenarios. It is recommended that you upload libraries to source locations that support installation onto compute with standard access mode (formerly shared access mode), as this is the recommended mode for all workloads. See [Access modes](https://docs.databricks.com/aws/en/compute/configure#access-mode). When scheduling jobs with standard access mode run the job with a [service principal](https://docs.databricks.com/aws/en/admin/users-groups/best-practices).

> [!important]
> Only use compute with dedicated access mode (formerly single user access mode) if required functionality is not supported by standard access mode. No isolation shared access mode is a legacy configuration on Databricks that is not recommended.

The following table provides recommendations organized by Databricks Runtime version and Unity Catalog enablement.

| Configuration | Recommendation |
| --- | --- |
| Databricks Runtime 13.3 LTS and above with Unity Catalog | Install libraries on compute with [standard access mode](https://docs.databricks.com/aws/en/compute/configure#access-mode) from Unity Catalog [volumes](https://docs.databricks.com/aws/en/volumes/volume-files). Grant users who need the libraries the [READ VOLUME](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference#read-volume) privilege on the volume, plus `USE CATALOG` on its parent catalog and `USE SCHEMA` on its parent schema.  If applicable, Maven coordinates and JAR library paths need to be added to the [allowlist](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/allowlist). |
| Databricks Runtime 11.3 LTS and above without Unity Catalog | Install libraries from [workspace files](https://docs.databricks.com/aws/en/libraries/workspace-files-libraries). (File size limit is 500 MB.) |
| Databricks Runtime 10.4 LTS and below | Install libraries from [cloud object storage](https://docs.databricks.com/aws/en/archive/storage/connect-storage-index). |

### Python library support   ^[dbxdoc-install-libraries#s3]

The following table indicates Databricks Runtime version compatibility for Python wheel files for different compute access modes based on the library source location. See [Databricks Runtime release notes versions and compatibility](https://docs.databricks.com/aws/en/release-notes/runtime/) and [Access modes](https://docs.databricks.com/aws/en/compute/configure#access-mode).

In Databricks Runtime 15.0 and above, you can use [requirements.txt files](https://pip.pypa.io/en/stable/reference/requirements-file-format/) to manage your Python dependencies. These files can be uploaded to any supported source location.

> [!note]
> When you install a Python wheel file as a compute-scoped library, its dependencies can't point to other files in workspace files or volumes. For example, if the wheel's `install_requires` includes `mydep @ file:///Volumes/<catalog>/<schema>/<volume>/mydep.whl`, the library fails to install. Instead, publish the dependency to a [package repository](https://docs.databricks.com/aws/en/libraries/package-repositories#pypi-libraries) and declare it by package name.

|  | Standard access mode | Dedicated access mode | No isolation shared access mode *(Legacy)* |
| --- | --- | --- | --- |
| **PyPI** | 13.3 LTS and above | All supported Databricks Runtime versions | All supported Databricks Runtime versions |
| **Workspace files** | 13.3 LTS and above | 13.3 LTS and above | 14.1 and above |
| **Volumes** | 13.3 LTS and above | 13.3 LTS and above | Not supported |
| **Cloud storage** | 13.3 LTS and above | All supported Databricks Runtime versions | All supported Databricks Runtime versions |
| **DBFS *(Not recommended)*** | Not supported | 14.3 and below | 14.3 and below |

### Java and Scala library support   ^[dbxdoc-install-libraries#s4]

The following table indicates Databricks Runtime version compatibility for JAR files for different compute access modes based on the library source location. See [Databricks Runtime release notes versions and compatibility](https://docs.databricks.com/aws/en/release-notes/runtime/) and [Access modes](https://docs.databricks.com/aws/en/compute/configure#access-mode).

For details on how to deploy Scala JAR files on a Unity Catalog-enabled cluster in standard access mode, see [Tutorial: Run Scala code on serverless compute](https://docs.databricks.com/aws/en/dev-tools/databricks-connect/scala/jar-compile). Note that on Unity Catalog standard clusters, classes in JAR libraries must be in a named package, such as `com.databricks.MyClass`, or errors will occur when importing the library.

> [!note]
> Standard access mode requires a user with the `MANAGE ALLOWLIST` privilege to add Maven coordinates and paths for JAR libraries to an `allowlist`. See [Allowlist libraries and init scripts on compute with standard access mode (formerly shared access mode)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/allowlist).

|  | Standard access mode | Dedicated access mode | No isolation shared access mode *(Legacy)* |
| --- | --- | --- | --- |
| **Maven** | 13.3 LTS and above | All supported Databricks Runtime versions | All supported Databricks Runtime versions |
| **Workspace files** | Not supported | Not supported | 14.1 and above |
| **Volumes** | 13.3 LTS and above | 13.3 LTS and above | Not supported |
| **Cloud storage** | 13.3 LTS and above | All supported Databricks Runtime versions | All supported Databricks Runtime versions |
| **DBFS *(Not recommended)*** | Not supported | 14.3 and below | 14.3 and below |

### R library support   ^[dbxdoc-install-libraries#s5]

The following table indicates Databricks Runtime version compatibility for CRAN packages for different compute access modes. See [Databricks Runtime release notes versions and compatibility](https://docs.databricks.com/aws/en/release-notes/runtime/) and [Access modes](https://docs.databricks.com/aws/en/compute/configure#access-mode).

|  | Standard access mode | Dedicated access mode | No isolation shared access mode *(Legacy)* |
| --- | --- | --- | --- |
| **CRAN** | Not supported | All supported Databricks Runtime versions | All supported Databricks Runtime versions |

### Installer identity   ^[dbxdoc-install-libraries#s6]

When you install a library from Workspace files or Unity Catalog volumes, an identity may be associated with the installation depending on the compute access mode. The identity must have read access on the library file.

| Standard access mode | Dedicated access mode | No isolation shared access mode *(Legacy)* |
| --- | --- | --- |
| The identity of the user who installs the library | The identity of the dedicated principal | No identity |

## Notebook-scoped libraries   ^[dbxdoc-install-libraries#s7]

Notebook-scoped libraries, available for Python and R, allow you to install libraries and create an environment scoped to a notebook session. These libraries do not affect other notebooks running on the same compute. Notebook-scoped libraries do not persist and must be re-installed for each session. Use notebook-scoped libraries when you need a custom environment for a specific notebook.

- [Notebook-scoped Python libraries](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries)
- [Notebook-scoped R libraries](https://docs.databricks.com/aws/en/libraries/notebooks-r-libraries)

> [!note]
> JARs cannot be installed at the notebook level.

> [!important]
> Workspace libraries have been deprecated and should not be used. See [Workspace libraries (legacy)](https://docs.databricks.com/aws/en/archive/legacy/workspace-libraries). However, storing libraries as workspace files is distinct from workspace libraries and is still fully supported. You can install libraries stored as workspace files directly to compute or job tasks.

## Python environment management   ^[dbxdoc-install-libraries#s8]

The following table provides an overview of options you can use to install Python libraries in Databricks.

| Python package source | [Notebook-scoped libraries with %pip](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries) | [Notebook-scoped libraries with base environment YAML file](https://docs.databricks.com/aws/en/compute/serverless/dependencies#base-environment) | [Compute-scoped libraries](https://docs.databricks.com/aws/en/libraries/cluster-libraries) | [Job libraries](https://docs.databricks.com/api/workspace/libraries) with [Jobs API](https://docs.databricks.com/api/workspace/jobs) |
| --- | --- | --- | --- | --- |
| PyPI | Use `%pip install`. See [example](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries#pip-install). | Add a PyPI package name to a base environment YAML file. See [example](https://docs.databricks.com/aws/en/compute/serverless/dependencies#base-environment). | Select [PyPI as the source](https://docs.databricks.com/aws/en/libraries/package-repositories#pypi-libraries). | Add a new `pypi` object to the job libraries and specify the `package` field. |
| Private PyPI mirror, such as Nexus or Artifactory | Use `%pip install` with the `--index-url` option. [Secret management](https://docs.databricks.com/aws/en/security/secrets/) is available. See [example](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries#pip-install-private). | Add the `-–index-url` to a base environment YAML file. [Secret management](https://docs.databricks.com/aws/en/security/secrets/) is available. See [example](https://docs.databricks.com/aws/en/compute/serverless/dependencies#base-environment). | Select [PyPI as the source](https://docs.databricks.com/aws/en/libraries/package-repositories#pypi-libraries) and enter the mirror URL in the **Index URL** field. Secret management isn't available for this field. For a mirror that needs credentials, configure it as a [default package repository](https://docs.databricks.com/aws/en/admin/workspace-settings/default-package-repositories). | Not supported. |
| VCS, such as GitHub, with raw source | Use `%pip install` and specify the repository URL as the package name. See [example](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries#pip-install-vcs). | Add a repository URL as a package name to a base environment YAML file. See [example](https://docs.databricks.com/aws/en/compute/serverless/dependencies#base-environment). | Select [PyPI as the source](https://docs.databricks.com/aws/en/libraries/package-repositories#pypi-libraries) and specify the repository URL as the package name. | Add a new `pypi` object to the job libraries and specify the repository URL as the `package` field. |
| Private VCS with raw source | Use `%pip install` and specify the repository URL with basic authentication as the package name. [Secret management](https://docs.databricks.com/aws/en/security/secrets/) is available. See [example](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries#pip-install-private). | Add a repository with basic authentication as the package name to a base environment YAML file. See [example](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries#pip-install-private). | Not supported. | Not supported. |
| File path | Use `%pip install`. See [example](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries#workspace-files). | Add a file path as a package name to a base environment YAML file. See [example](https://docs.databricks.com/aws/en/compute/serverless/dependencies#base-environment). | Select **File path/S3** as the source. | Add a new `egg` or `whl` object to the job libraries and specify the file path as the `package` field. |
| S3 | Use `%pip install` together with a pre-signed URL. Paths with the S3 protocol `s3://` are not supported. | Add a pre-signed URL as a package name to a base environment YAML file. Paths with the S3 protocol `s3://` are not supported. | Select **File path/S3** as the source. | Add a new `egg` or `whl` object to the job libraries and specify the S3 path as the `package` field. |

## Python library precedence   ^[dbxdoc-install-libraries#s9]

You might encounter a situation where you need to override the version for a built-in library, or have a custom library that conflicts in name with another library installed on the compute resource. When you run `import <library>`, the library with the high precedence is imported.

> [!important]
> Libraries stored in workspace files have different precedence depending on how they are added to the Python `sys.path`. A Databricks Git folder adds the current working directory to the path before all other libraries, while notebooks outside Git folders add the current working directory after other libraries are installed. If you manually append workspace directories to your path, these always have the lowest precedence.

The following list orders precedence from highest to lowest. In this list, a lower number means higher precedence.

1. Libraries in the current working directory (Git folders only).
2. Libraries in the Git folder root directory (Git folders only).
3. Notebook-scoped libraries (`%pip install` in notebooks).
4. Compute-scoped libraries (using the UI, CLI, or API).
5. Libraries included in Databricks Runtime.
	- Libraries installed with init scripts might resolve before or after built-in libraries, depending on how they are installed. Databricks does not recommend installing libraries with init scripts.
6. Libraries in the current working directory (not in Git folders).
7. Workspace files appended to the `sys.path`.

## Liên kết
- [[#Compute-scoped libraries]] **DETAILS** → [[#Recommendations for uploading libraries]] — mục con *Recommendations for uploading libraries*
- [[#Compute-scoped libraries]] **DETAILS** → [[#Python library support]] — mục con *Python library support*
- [[#Compute-scoped libraries]] **DETAILS** → [[#Java and Scala library support]] — mục con *Java and Scala library support*
- [[#Compute-scoped libraries]] **DETAILS** → [[#R library support]] — mục con *R library support*
- [[#Compute-scoped libraries]] **DETAILS** → [[#Installer identity]] — mục con *Installer identity*

## Liên quan
- [[dbx-unity-catalog-privileges-reference]] — trang gốc có link tới trang *Unity Catalog privileges reference*
- [[dbx-notebook-scoped-python-libraries]] — trang gốc có link tới trang *Notebook-scoped Python libraries*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-install-libraries]] (silver) — https://docs.databricks.com/aws/en/libraries
