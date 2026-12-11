---
topic: databricks-docs
sources: [dbxdoc-jdbc-connection#s0-s26]
updated: 2026-11-30
---

# JDBC connection

Trang tài liệu chính thức Databricks (AWS): Learn how to connect to external databases using JDBC with Unity Catalog connections, including driver installation, query options, and migration guidance. Bài giữ nguyên nội dung gốc (tiếng Anh) của 27 mục, gồm 14 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-jdbc-connection#s0]

Databricks supports connecting to external databases using JDBC. You can use a JDBC Unity Catalog connection to read and write to a data source with the [Spark Data Source API](https://spark.apache.org/docs/latest/sql-data-sources-jdbc.html) or Databricks [Remote Query SQL API](https://docs.databricks.com/aws/en/query-federation/remote-queries). The JDBC connection is a securable object in Unity Catalog that specifies the JDBC driver, the URL path, and credentials for accessing an external database. The JDBC connection is supported across Unity Catalog compute types, including serverless, standard clusters, dedicated clusters, and Databricks SQL.

## Benefits of using a JDBC connection   ^[dbxdoc-jdbc-connection#s1]

- Read and write to data sources using JDBC with the Spark Data Source API.
- Read from data sources with JDBC using the Remote Query SQL API.
- Governed access to the data source using a Unity Catalog connection.
- Create the connection one time and reuse it across any Unity Catalog compute.
- Stable for Spark and compute upgrades.
- Connection credentials are hidden from the querying user.

## JDBC versus query federation   ^[dbxdoc-jdbc-connection#s2]

JDBC is complementary to [query federation](https://docs.databricks.com/aws/en/query-federation/database-federation). Databricks recommends choosing query federation for the following reasons:

- Query federation provides fine-grained access controls and governance at table-level using a foreign catalog. JDBC Unity Catalog connection provides governance only at the connection level.
- Query federation pushes down Spark queries for optimal query performance.

> [!note]
> Query federation supports many popular databases, including [Oracle](https://docs.databricks.com/aws/en/query-federation/oracle), [MySQL](https://docs.databricks.com/aws/en/query-federation/mysql), [PostgreSQL](https://docs.databricks.com/aws/en/query-federation/postgresql), [SQL Server](https://docs.databricks.com/aws/en/query-federation/sql-server), and [Snowflake](https://docs.databricks.com/aws/en/query-federation/snowflake). If your database is supported, Databricks recommends using query federation instead of a JDBC connection. See [Lakehouse Federation](https://docs.databricks.com/aws/en/query-federation/database-federation) for the full list of supported databases.

However, choose to use a JDBC Unity Catalog connection in the following scenarios:

- Your database is not supported by query federation.
- You want to use a specific JDBC driver.
- You need to write to the data source using Spark (query federation doesn't support writes).
- You need more flexibility, performance, and parallelization control through Spark Data Source API options.
- You want to push down source SQL queries with the Spark `query` option.

## Why use JDBC versus PySpark data sources?   ^[dbxdoc-jdbc-connection#s3]

[PySpark data sources](https://docs.databricks.com/aws/en/pyspark/datasources) are an alternative to the JDBC Spark data source.

**Use a JDBC connection:**

- If you want to use the built-in Spark JDBC support.
- If you want to use an out-of-the-box JDBC driver that already exists.
- If you need Unity Catalog governance at the connection level.
- If you want to connect from any Unity Catalog compute type: serverless, standard, dedicated, SQL API.
- If you want to use your connection with Python, Scala, and SQL APIs.

**Use a PySpark data source:**

- If you want to have the flexibility to develop and design your Spark data source or data sink using Python.
- If you only use it in notebooks or PySpark workloads.
- If you want to implement custom partitioning logic.

Neither JDBC nor PySpark data sources expose statistics to the query optimizer to help select the order of operations.

## How it works   ^[dbxdoc-jdbc-connection#s4]

To connect to a data source using a JDBC connection, install the JDBC driver on Spark compute. The connection enables you to specify and install the JDBC driver in an isolated sandbox accessible by Spark compute to ensure Spark security and Unity Catalog governance. For more information about sandboxing, see [How does Databricks enforce user isolation?](https://docs.databricks.com/aws/en/compute/lakeguard).

## Requirements   ^[dbxdoc-jdbc-connection#s5]

To use a JDBC connection with the Spark Data Source API on serverless and standard clusters, you must first meet the following requirements:

**Workspace requirements:**

- A Databricks workspace enabled for Unity Catalog

**Compute requirements:**

- Network connectivity from your compute resource to the target database system. See [Network connectivity](#network-connectivity).
- Databricks compute must use serverless, or Databricks Runtime 17.3 LTS or above on standard mode or dedicated access mode. JDBC connections are generally available in Databricks Runtime 19 and above, and in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types) in Databricks Runtime 17.3 LTS through Databricks Runtime 18 LTS. Databricks recommends that Public Preview users migrate to Databricks Runtime 19 or above.
- SQL warehouses must be pro or serverless and must use 2025.40 or above.
- For serverless SQL warehouses, the **Enable networking for isolated workloads in Serverless SQL Warehouses** preview must be enabled. See [Manage previews](https://docs.databricks.com/aws/en/admin/workspace-settings/manage-previews).
- To install the JDBC driver from a Maven coordinate, use serverless compute, classic compute on Databricks Runtime 19 or above, or SQL warehouses on 2026.43 or above. The compute must have outbound network access to Maven Central. See [Maven coordinates](#maven-coordinates).

**Permissions required:**

- To create a connection, you must have the `CREATE CONNECTION` privilege on the metastore attached to the workspace.
- `CREATE` or `MANAGE` access to a Unity Catalog volume by the connection creator, if the connection installs the JDBC driver JAR from a volume.
- Volume access by the user querying the connection, if the connection installs the JDBC driver JAR from a volume.

## Authentication methods   ^[dbxdoc-jdbc-connection#s6]

Static Credential

Static credential authentication stores credentials directly on the connection — for example, a username and password, an API key, or any other credential field accepted by the target JDBC driver. The credentials are passed through to the JDBC driver as-is when the connection is used.

OAuth Machine-to-Machine

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

OAuth Machine-to-Machine (M2M) authentication is used when two systems or applications communicate without direct user involvement. Tokens are issued to a registered machine client, that uses its own credentials to authenticate. This authentication method is ideal for service-to-service communication, microservices, and automation tasks in which no user context is needed.

When the JDBC connection uses OAuth M2M, Unity Catalog exchanges the client credentials at the configured token endpoint and passes only the resulting short-lived access token to the JDBC driver using the driver's token parameter.

## Step 1: Create a volume and install the JDBC JAR   ^[dbxdoc-jdbc-connection#s7]

The JDBC connection installs the JDBC driver from JAR files in a Unity Catalog volume or from Maven coordinates. If you install the driver from Maven coordinates, skip this step. See [Maven coordinates](#maven-coordinates).

1. If you don't have write and read access to an existing volume, [create a new volume](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-volume):
	```sql
	CREATE VOLUME IF NOT EXISTS my_catalog.my_schema.my_volume_JARs
	```
2. [Upload the JDBC driver JAR](https://docs.databricks.com/aws/en/volumes/volume-files) to the volume.
3. Grant read access on the volume to the users who query the connection:
	```sql
	GRANT READ VOLUME ON VOLUME my_catalog.my_schema.my_volume_JARs TO `account users`
	```

## Step 2: Create a JDBC connection   ^[dbxdoc-jdbc-connection#s8]

A JDBC connection is a securable object in Unity Catalog. It specifies the JDBC driver, the URL path, credentials for accessing an external database system, and allowlisted options that the querying user can specify. To create a connection, use Catalog Explorer or the `CREATE CONNECTION` SQL command in a Databricks notebook or the Databricks SQL query editor. See [Authentication methods](#authentication-methods) for the supported authentication methods.

> [!note]
> You can also use the Databricks REST API or the Databricks CLI to create a connection. See [POST /api/2.1/unity-catalog/connections](https://docs.databricks.com/api/workspace/connections/create) and [Unity Catalog commands](https://docs.databricks.com/aws/en/dev-tools/cli/commands#unity-catalog-commands).

Before you create a connection, note the following:

- The metastore admin or user creating the connection must have the `CREATE CONNECTION` privilege.
- The URL and credentials are the only required options. Don't embed credentials in the URL, because logs or errors can expose them. Use the dedicated credential options for your chosen [authentication method](#authentication-methods).
- Use `externalOptionsAllowList` to control which Spark data source options users can specify at query time. If not specified, the default is `'dbtable,query,partitionColumn,lowerBound,upperBound,numPartitions'`. Set it to an empty string to restrict users to only the options defined in the connection. Users can never specify `url` or `host`.
- If your target database requires selecting a database at query time (for example, SQL Server, where the database isn't pinned by the connection URL), include `database` in `externalOptionsAllowList` so that querying users can pass it. `database` is not in the default allowlist.

**Catalog Explorer**

1. In your Databricks workspace, click **Data icon.** **Catalog**.
2. Click **Plug icon.** **Connect**, then click **Connections**.
3. Click **Create connection**.
4. On the **Connection basics** page of the **Set up connection** wizard, enter a user-friendly **Connection name**.
5. For **Connection type**, select **JDBC**.
6. (Optional) Add a comment.
7. Click **Next**.
8. On the **Connection details** page, enter the following connection properties:
	| Property | Description |
	| --- | --- |
	| **Url** | The JDBC URL for your database, in the form `jdbc:subprotocol:subname` (for example, `jdbc:oracle:thin:@<host>:<port>:<SID>`). |
	| **Java dependencies** | The JDBC driver, as JAR files in Unity Catalog volumes or as Maven coordinates. Click **Add Volume JAR** to add each JAR from a volume (for example, `/Volumes/<catalog>/<schema>/<volume_name>/ojdbc11.jar`). Click **Add Maven coordinate** to add each driver from Maven Central in the form `groupId:artifactId:version` (for example, `org.postgresql:postgresql:42.7.7`). To find a package on Maven Central, click **Search icon.** next to the coordinate. See [Maven coordinates](#maven-coordinates). |
	| **External options allow list** | Comma-separated list of [Spark data source options](https://spark.apache.org/docs/latest/sql-data-sources-jdbc.html#data-source-option) that querying users can specify at query time. Defaults to `dbtable,query,partitionColumn,lowerBound,upperBound,numPartitions`. Set to an empty value to restrict users to only the options defined on the connection. |
	| **User provided server certificate** | Optional. A PEM-encoded certificate that the JDBC driver trusts when it verifies the database server during the TLS handshake. See [(Optional) Add an SSL certificate](#ssl-certificate). |
	| **Additional Options** | Arbitrary JDBC driver options passed through to the driver as key-value pairs. Use this section to set database credentials (for example, key `user` and key `password`) and any other driver-specific properties. Switch between **UI** and **JSON** input modes as needed. |
9. Click **Create connection**.

OAuth Machine-to-Machine (Beta)

> [!beta]
> This feature is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

When the `jdbc_oauth_m2m_connector` preview is enabled in your workspace, the **Auth type** field appears on the **Connection basics** page with **Static Credential** and **OAuth Machine to Machine** options. To create an OAuth M2M JDBC connection:

1. On the **Connection basics** page, set **Auth type** to **OAuth Machine to Machine**.
2. Click **Next**.
3. On the **Connection details** page, enter the following properties in addition to **Url** and **Java dependencies**:
	| Property | Description |
	| --- | --- |
	| **Client ID** | The OAuth client ID issued for the application. |
	| **Client secret** | The OAuth client secret issued for the application. |
	| **OAuth scope** | Scope to request during the token exchange. Expressed as a space-delimited list of case-sensitive strings. |
	| **Token endpoint** | The OAuth 2.0 token endpoint used to exchange the client credentials for an access token. Usually in the format `https://authorization-server.com/oauth/token`. |
	| **OAuth credential exchange method** | How the client credentials are passed to the token endpoint:  - **header\_and\_body** — credentials are sent in both the `Authorization` header and the request body (default). - **body\_only** — credentials are sent in the request body only. - **header\_only** — credentials are sent in the `Authorization` header only. |
	| **JDBC token parameter name** | The property **KEY** required by the target JDBC driver to accept the OAuth access token. Databricks dynamically populates this parameter **VALUE** with a generated valid OAuth access token. Typical **KEYs**: `access_token`, `oauthToken`, or `password`. Refer to your JDBC driver's documentation for the correct parameter **KEY** name. |
4. Click **Create connection**.

**SQL**

Use the `CREATE CONNECTION` SQL command in a notebook or the Databricks SQL query editor.

Static Credential

Run the following command, adjusting the corresponding volume, URL, credentials, and `externalOptionsAllowList`:

```sql
DROP CONNECTION IF EXISTS <JDBC-connection-name>;

CREATE CONNECTION <JDBC-connection-name> TYPE JDBC
ENVIRONMENT (
  java_dependencies '["/Volumes/<catalog>/<Schema>/<volume_name>/JDBC_DRIVER_JAR_NAME.jar"]'
)
OPTIONS (
  url 'jdbc:<database_URL_host_port>',
  user '<user>',
  password '<password>',
  externalOptionsAllowList 'dbtable,query,partitionColumn,lowerBound,upperBound,numPartitions'
);

DESCRIBE CONNECTION <JDBC-connection-name>;
```

**Example: Oracle JDBC connection**

The following example creates a JDBC connection to an Oracle database using the Oracle thin driver. Download the Oracle JDBC driver JAR (for example, `ojdbc11.jar`) from the [Oracle JDBC downloads page](https://www.oracle.com/database/technologies/appdev/jdbc-downloads.html) and upload it to a Unity Catalog volume before running this command.

```sql
CREATE CONNECTION oracle_connection TYPE JDBC
ENVIRONMENT (
  java_dependencies '["/Volumes/my_catalog/my_schema/my_volume_JARs/ojdbc11.jar"]'
)
OPTIONS (
  url 'jdbc:oracle:thin:@<host>:<port>:<SID>',
  user '<oracle_user>',
  password '<oracle_password>',
  externalOptionsAllowList 'dbtable,query'
);
```

**Example: PostgreSQL JDBC connection with a Maven coordinate**

The following example installs the PostgreSQL JDBC driver from Maven Central, so you don't need to upload the driver JAR to a volume. See [Maven coordinates](#maven-coordinates).

```sql
CREATE CONNECTION postgres_maven_connection TYPE JDBC
ENVIRONMENT (
  java_dependencies '["org.postgresql:postgresql:42.7.7"]'
)
OPTIONS (
  url 'jdbc:postgresql://<host>:<port>/<database>',
  user '<postgres_user>',
  password '<postgres_password>',
  externalOptionsAllowList 'dbtable,query'
);
```

OAuth Machine to Machine

Run the following command, adjusting the corresponding volume, URL, credentials, and `externalOptionsAllowList`:

```sql
CREATE CONNECTION <JDBC-connection-name> TYPE JDBC
ENVIRONMENT (
  java_dependencies '["/Volumes/<catalog>/<schema>/<volume_name>/JDBC_DRIVER_JAR_NAME.jar"]'
)
OPTIONS (
  url 'jdbc:<database_URL_host_port>',
  client_id '<client-id>',
  client_secret '<client-secret>',
  oauth_scope '<scope>',
  token_endpoint '<https://authorization-server.com/oauth/token>',
  oauth_credential_exchange_method 'header_and_body',
  jdbc_token_parameter_name '<driver-token-parameter-name>',
  externalOptionsAllowList 'dbtable,query,partitionColumn,lowerBound,upperBound,numPartitions'
);
```

**Example: PostgreSQL JDBC connection with OAuth M2M**

The following example creates a JDBC connection to a PostgreSQL database using OAuth Machine-to-Machine authentication. Download the PostgreSQL JDBC driver JAR (for example, `postgresql-42.7.3.jar`) from the [PostgreSQL JDBC downloads page](https://jdbc.postgresql.org/download/) and upload it to a Unity Catalog volume before running this command. For PostgreSQL deployments configured to accept an OAuth access token in the password field, set `jdbc_token_parameter_name` to `password`.

```sql
CREATE CONNECTION postgres_oauth_connection TYPE JDBC
ENVIRONMENT (
  java_dependencies '["/Volumes/my_catalog/my_schema/my_volume_JARs/postgresql-42.7.3.jar"]'
)
OPTIONS (
  url 'jdbc:postgresql://<host>:<port>/<database>?sslmode=require',
  client_id '<client-id>',
  client_secret '<client-secret>',
  oauth_scope '<scope>',
  token_endpoint 'https://authorization-server.com/oauth/token',
  oauth_credential_exchange_method 'header_and_body',
  jdbc_token_parameter_name 'password',
  externalOptionsAllowList 'dbtable,query'
);
```

The connection owner or manager can add to the connection any extra options supported by the JDBC driver. For security reasons, options defined in the connection can't be overridden at query time.

### (Optional) Install the JDBC driver from Maven   ^[dbxdoc-jdbc-connection#s9]

Instead of uploading the JDBC driver JAR to a volume, you can add the driver to `java_dependencies` as a Maven coordinate. When a query uses the connection, Databricks downloads the driver and its transitive dependencies from Maven Central and installs them in the sandbox that runs the JDBC driver.

In Catalog Explorer, click **Add Maven coordinate** in the **Java dependencies** field on the **Connection details** page. In SQL, add the coordinate to the `java_dependencies` array. For an example, see **Example: PostgreSQL JDBC connection with a Maven coordinate** in the **SQL** tab.

Maven coordinates have the following requirements:

- Use the form `groupId:artifactId:version`, for example `org.postgresql:postgresql:42.7.7`. If you omit the version (`groupId:artifactId`), Databricks installs the latest release of the package that is available when the driver is installed. Databricks recommends that you specify a version so that the driver version doesn't change between installations.
- Use serverless compute, classic compute on Databricks Runtime 19 or above, or SQL warehouses on 2026.43 or above. On earlier versions, queries that use the connection fail with the error `Maven coordinate installation is not supported for environment version 'None'`.
- The compute must have outbound network access to Maven Central (`repo.maven.apache.org`).
- Don't set `environment_version` in the connection's `ENVIRONMENT` clause. Databricks installs Maven coordinates in the latest environment version.
- Custom Maven repositories, including a primary Maven repository that an admin configures for the workspace, aren't supported. When the workspace has a primary Maven repository, the Maven package search in Catalog Explorer is turned off. Enter the coordinate directly instead.

### (Optional) Add an SSL certificate   ^[dbxdoc-jdbc-connection#s10]

If your database server presents a certificate from a private or internal certificate authority that isn't in the default Java trust store, add the certificate to the connection with the `userProvidedServerCertificate` option. Every time the connection is used, Databricks adds the certificate to the default Java trust store of the sandbox that runs the JDBC driver, on any compute that uses the connection. This requires serverless compute or Databricks Runtime 19 and above.

In Catalog Explorer, paste the certificate into the **User provided server certificate** field on the **Connection details** page. In SQL, set the `userProvidedServerCertificate` option. The following example creates a Db2 connection that verifies the server certificate:

```sql
CREATE CONNECTION db2_ssl_connection TYPE JDBC
ENVIRONMENT (
  java_dependencies '["/Volumes/my_catalog/my_schema/my_volume_JARs/db2-driver.jar"]'
)
OPTIONS (
  url 'jdbc:db2://<host>:<ssl-port>/<database>:sslConnection=true;',
  user '<user>',
  password '<password>',
  externalOptionsAllowList 'dbtable,query',
  userProvidedServerCertificate '-----BEGIN CERTIFICATE-----
<certificate-content>
-----END CERTIFICATE-----'
);
```

The certificate only establishes trust. It doesn't turn on SSL. Enable SSL and server certificate verification in the JDBC URL using the parameters that your driver requires, such as `sslConnection=true` for Db2. The driver must validate server certificates against the default Java trust store. Drivers that use their own trust store configuration ignore this certificate.

## Step 3: Grant the USE privilege   ^[dbxdoc-jdbc-connection#s11]

Grant the `USE` privilege on the connection to the users:

```sql
GRANT USE CONNECTION ON CONNECTION <connection-name> TO <user-name>;
```

For information about managing existing connections, see [Manage connections for Lakehouse Federation](https://docs.databricks.com/aws/en/query-federation/connections).

## Step 4: Query the data source   ^[dbxdoc-jdbc-connection#s12]

Users with the `USE CONNECTION` privilege can query the data source using the JDBC connection through Spark or the remote queries SQL API. Users can add any Spark data source options that are supported by the JDBC driver and specified in the `externalOptionsAllowList` in the JDBC connection (for example, in this case: `'dbtable,query,partitionColumn,lowerBound,upperBound,numPartitions'`). To view the allowed options, run the following query:

```sql
DESCRIBE CONNECTION <JDBC-connection-name>;
```

> [!note]
> The `query` string runs in the source database's native SQL dialect, so quote any identifiers (database, schema, table, and column names) that contain special characters, spaces, or reserved words using that database's syntax. For example, use brackets `[...]` for SQL Server, double quotes `"..."` for PostgreSQL and Oracle, and backticks for MySQL.

**Python**

```python
df = (
  spark.read.format('jdbc')
  .option('databricks.connection', '<JDBC-connection-name>')
  .option('query', 'select * from <table_name>') # query in source SQL language - Option specified by querying user
  .load()
)

df.display()
```

**SQL**

```sql
SELECT * FROM
remote_query('<JDBC-connection-name>', query => 'SELECT * FROM <table>'); -- query in source SQL language - Option specified by querying user
```

For databases that require selecting the target database at query time, pass the `database` option. The following SQL Server example also quotes the schema and table names with brackets (`[...]`) to handle special characters and reserved words:

```sql
SELECT * FROM remote_query(
  '<JDBC-connection-name>',
  database => 'test-db',
  query => 'SELECT TOP 100 * FROM [dbo].[FactFinance]'
);
```

## Migration   ^[dbxdoc-jdbc-connection#s13]

To migrate from existing Spark Data Source API workloads, Databricks recommends doing the following:

- Remove the URL and credentials from the options in the Spark Data Source API.
- Add the `databricks.connection` in the options in the Spark Data Source API.
- Create a JDBC connection with the corresponding URL and credentials.
- In the connection, specify the options that should be static and should not be specified by querying users.
- In the connection's `externalOptionsAllowList`, specify the data source options that should be adjusted or modified by the users at query time in the Spark Data Source API code (for example, `'dbtable,query,partitionColumn,lowerBound,upperBound,numPartitions'`).

## Limitations   ^[dbxdoc-jdbc-connection#s14]

### Spark Data Source API   ^[dbxdoc-jdbc-connection#s15]

- URL and host cannot be included in the Spark Data Source API.
- `.option("databricks.connection", "<Connection_name>")` is required.
- Options defined in the connection cannot be used on the Data Source API in your code at query time.
- Only the options specified in the `externalOptionsAllowList` can be used by querying users.
- The memory limit for the JDBC driver is 400 MiB. Consider using a smaller `fetchSize` if the limit is reached.
- The Spark JDBC data source does not support arbitrary DML statements, such as `UPDATE` or `DELETE`, against the external database. It supports reading data and appending or overwriting entire tables, not row-level modifications.

### Support   ^[dbxdoc-jdbc-connection#s16]

- Spark data sources are not supported.
- Lakeflow pipelines is not supported.
- Connection dependency at creation: `java_dependencies` supports JDBC driver JARs in Unity Catalog volumes and Maven coordinates from Maven Central.
- Connection dependency at query: For a JDBC driver JAR in a volume, the connection user needs `READ` access to the volume where the JAR is located.
- On dedicated access mode (formerly single-user access mode), you must be an owner or a manager of the connection to use it.
- Foreign catalogs are not supported with JDBC connections.

### Authentication   ^[dbxdoc-jdbc-connection#s17]

- This connector supports Static Credential and OAuth Machine-to-Machine. It doesn't support Unity Catalog credentials or service credentials.

### SSL certificates   ^[dbxdoc-jdbc-connection#s18]

- `userProvidedServerCertificate` requires serverless compute or Databricks Runtime 19 and above.
- Provide one PEM-encoded certificate per connection. If the value contains more than one certificate, only the first one is loaded.
- The certificate value can be at most 10 KB.

### Maven coordinates   ^[dbxdoc-jdbc-connection#s19]

- Packages are downloaded from Maven Central. Custom Maven repositories aren't supported.
- A connection with Maven coordinates can't set `environment_version`.

### Networking   ^[dbxdoc-jdbc-connection#s20]

- The target database system and the Databricks workspace cannot be in the same VPC.

## Network connectivity   ^[dbxdoc-jdbc-connection#s21]

Network connectivity from your compute resource to the target database system is required. See [Networking recommendations for Lakehouse Federation](https://docs.databricks.com/aws/en/query-federation/networking) for general networking guidance.

### Classic compute: standard and dedicated clusters   ^[dbxdoc-jdbc-connection#s22]

Databricks VPCs are configured to allow only Spark clusters. To connect to another infrastructure, place the target database system in a different VPC and use VPC peering. After VPC peering is established, check your connectivity with the `connectionTest` UDF on the cluster or warehouse.

If your Databricks workspace and target database systems are in the same VPC, Databricks recommends one of the following:

- Use serverless compute.
- Configure your target database to allow TCP and UDP traffic over ports 80 and 443, and specify these ports in the connection.

### Serverless   ^[dbxdoc-jdbc-connection#s23]

When using your JDBC connection on serverless compute, you can [configure a firewall for serverless compute access](https://docs.databricks.com/aws/en/security/network/serverless-network-security/serverless-firewall-config) to the target database system by adding outbound IPs to an allowlist. Alternatively, you can [configure private connectivity](https://docs.databricks.com/aws/en/security/network/serverless-network-security/pl-to-internal-network).

### Connectivity test   ^[dbxdoc-jdbc-connection#s24]

To test the connectivity between the Databricks compute and your database system, use the following UDF:

```sql
CREATE OR REPLACE TEMPORARY FUNCTION connectionTest(host string, port string) RETURNS string LANGUAGE PYTHON AS $$
import subprocess
try:
    command = ['nc', '-zv', host, str(port)]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return str(result.returncode) + "|" + result.stdout.decode() + result.stderr.decode()
except Exception as e:
    return str(e)
$$;

SELECT connectionTest('<database-host>', '<database-port>');
```

## FAQ   ^[dbxdoc-jdbc-connection#s25]

The following frequently asked questions cover predicate pushdown behavior for JDBC connections.

### Does JDBC support predicate pushdown?   ^[dbxdoc-jdbc-connection#s26]

Yes. Filters are pushed down to the remote database by default for both the Spark Data Source API (`format('jdbc')`) and the [`remote_query` SQL function](https://docs.databricks.com/aws/en/query-federation/remote-queries). Which predicates can be pushed depends on the JDBC driver and dialect, so run `EXPLAIN` on your query and inspect the physical plan to confirm which filters are pushed to the source. For the `remote_query` SQL function, you can control specific pushdowns (filters, limits, offsets, and aggregates) with options such as `pushdown.filters.enabled`; all are enabled by default.

Predicate pushdown is distinct from exposing table statistics to the query optimizer. JDBC and PySpark data sources don't expose statistics to the query optimizer to help select the order of operations, regardless of whether predicates are pushed down.

## Liên kết
- [[#Step 2: Create a JDBC connection]] **DETAILS** → [[#(Optional) Install the JDBC driver from Maven]] — mục con *(Optional) Install the JDBC driver from Maven*
- [[#Step 2: Create a JDBC connection]] **DETAILS** → [[#(Optional) Add an SSL certificate]] — mục con *(Optional) Add an SSL certificate*
- [[#Limitations]] **DETAILS** → [[#Spark Data Source API]] — mục con *Spark Data Source API*
- [[#Limitations]] **DETAILS** → [[#Support]] — mục con *Support*
- [[#Limitations]] **DETAILS** → [[#Authentication]] — mục con *Authentication*
- [[#Limitations]] **DETAILS** → [[#SSL certificates]] — mục con *SSL certificates*
- [[#Limitations]] **DETAILS** → [[#Maven coordinates]] — mục con *Maven coordinates*
- [[#Limitations]] **DETAILS** → [[#Networking]] — mục con *Networking*
- [[#Network connectivity]] **DETAILS** → [[#Classic compute: standard and dedicated clusters]] — mục con *Classic compute: standard and dedicated clusters*
- [[#Network connectivity]] **DETAILS** → [[#Serverless]] — mục con *Serverless*
- [[#Network connectivity]] **DETAILS** → [[#Connectivity test]] — mục con *Connectivity test*
- [[#FAQ]] **DETAILS** → [[#Does JDBC support predicate pushdown?]] — mục con *Does JDBC support predicate pushdown?*

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-jdbc-connection]] (silver) — https://docs.databricks.com/aws/en/connect/jdbc-connection
