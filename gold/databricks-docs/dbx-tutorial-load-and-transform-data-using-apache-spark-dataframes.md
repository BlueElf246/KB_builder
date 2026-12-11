---
topic: databricks-docs
sources: [dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s0-s27]
updated: 2026-12-03
---

# Tutorial: Load and transform data using Apache Spark DataFrames

Trang tài liệu chính thức Databricks (AWS): Learn how to load and transform data using the Apache Spark Python (PySpark) DataFrame API, the Apache Spark Scala DataFrame API, and the SparkR SparkDataFrame API in Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 28 mục, gồm 52 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s0]

This tutorial shows you how to load and transform data using the Apache Spark Python (PySpark) DataFrame API, the Apache Spark Scala DataFrame API, and the SparkR SparkDataFrame API in Databricks.

> [!note]
> If you are using [Databricks Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations), select the **Python** tab for all code examples in this tutorial. Free Edition does not support R or Scala. Additionally, Free Edition restricts outbound internet access, so you must upload the CSV file using the workspace UI instead of downloading it with code. See [Step 1](#define-variables) for detailed instructions.

By the end of this tutorial, you will understand what a [DataFrame](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe) is and be familiar with the following tasks:

**Python**

- [Define variables and copy public data into a Unity Catalog volume](#define-variables)
- [Create a DataFrame with Python](#create-dataframe)
- [Load data into a DataFrame from CSV file](#create-dataframe-from-csv)
- [View and interact with a DataFrame](#interact-with-dataframe)
- [Save the DataFrame](#save-dataframe)
- [Run SQL queries in PySpark](#run-sql)

See also [Apache Spark PySpark API reference](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe).

**Scala**

- [Define variables and copy public data into a Unity Catalog volume](#define-variables)
- [Create a DataFrame with Scala](#create-dataframe)
- [Load data into a DataFrame from CSV file](#create-dataframe-from-csv)
- [View and interacting with a DataFrame](#interact-with-dataframe)
- [Save the DataFrame](#save-dataframe)
- [Run SQL queries in Apache Spark](#run-sql)

See also [Apache Spark Scala API reference](https://spark.apache.org/docs/latest/api/scala/org/apache/spark/index.html).

**R**

- [Define variables and copy public data into a Unity Catalog volume](#define-variables)
- [Create a SparkR SparkDataFrames](#create-dataframe)
- [Load data into a DataFrame from CSV file](#create-dataframe-from-csv)
- [View and interact with a DataFrame](#interact-with-dataframe)
- [Save the DataFrame](#save-dataframe)
- [Run SQL queries in SparkR](#run-sql)

See also [Apache SparkR API reference](https://spark.apache.org/docs/latest/sparkr.html#sparkdataframe).

## What is a DataFrame?   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s1]

A DataFrame is a two-dimensional labeled data structure with columns of potentially different types. You can think of a DataFrame like a spreadsheet, a SQL table, or a dictionary of series objects. Apache Spark DataFrames provide a rich set of functions (select columns, filter, join, aggregate) that allow you to solve common data analysis problems efficiently.

Apache Spark DataFrames are an abstraction built on top of Resilient Distributed Datasets (RDDs). Spark DataFrames and Spark SQL use a unified planning and optimization engine, allowing you to get nearly identical performance across all supported languages on Databricks (Python, SQL, Scala, and R).

## Requirements   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s2]

To complete the following tutorial, you must meet the following requirements:

- To use the examples in this tutorial, your workspace must have [Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) enabled. Databricks Free Edition and free trial workspaces have Unity Catalog enabled by default.
- The examples in this tutorial use a Unity Catalog [volume](https://docs.databricks.com/aws/en/volumes/) to store sample data. To use these examples, create a volume and use that volume's catalog, schema, and volume names to set the volume path used by the examples. Free Edition users have access to the workspace catalog and the `default` schema by default.
- You must have the following permissions in Unity Catalog:
	- `READ VOLUME` and `WRITE VOLUME` for the volume used for this tutorial
	- `USE SCHEMA` for the schema used for this tutorial
	- `USE CATALOG` for the catalog used for this tutorial
	To set these permissions, see your Databricks administrator or [Unity Catalog privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference). Free Edition users have these privileges on the workspace catalog and `default` schema by default.

> [!tip]
> For a completed notebook for this article, see [DataFrame tutorial notebooks](#notebook).

## Step 1: Define variables and load CSV file   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s3]

This step defines variables for use in this tutorial and then loads a CSV file containing baby name data from [health.data.ny.gov](https://health.data.ny.gov/api/views/jxy9-yhdk/rows.csv) into your Unity Catalog volume. You need the names of a Unity Catalog catalog, schema, and volume.

> [!tip]
> If you don't know your catalog and schema names, click **Data icon.** **Catalog** in the sidebar. The workspace catalog shares a name with your workspace and is listed in the catalog panel. Expand it to see available schemas. Free Edition and free trial users can use the workspace catalog and the `default` schema.
> 
> If you don't have a volume, create one by running the following command in a notebook cell (replace `<catalog_name>` and `<schema_name>` with your values):
> 
> ```sql
> CREATE VOLUME IF NOT EXISTS <catalog_name>.<schema_name>.my_volume
> ```

1. Open a new notebook by clicking the **New Icon** icon. To learn how to navigate Databricks notebooks, see [Customize Databricks notebook appearance](https://docs.databricks.com/aws/en/notebooks/notebook-ui).
2. Copy and paste the following code into the new empty notebook cell. Replace `<catalog-name>`, `<schema-name>`, and `<volume-name>` with the catalog, schema, and volume names for a Unity Catalog volume. Replace `<table_name>` with a table name of your choice. You load baby name data into this table later in this tutorial.
	**Python**
	```python
	catalog = "<catalog_name>"
	schema = "<schema_name>"
	volume = "<volume_name>"
	download_url = "https://health.data.ny.gov/api/views/jxy9-yhdk/rows.csv"
	file_name = "rows.csv"
	table_name = "<table_name>"
	path_volume = "/Volumes/" + catalog + "/" + schema + "/" + volume
	path_table = catalog + "." + schema
	print(path_table) # Show the complete path
	print(path_volume) # Show the complete path
	```
	**Scala**
	```scala
	val catalog = "<catalog_name>"
	val schema = "<schema_name>"
	val volume = "<volume_name>"
	val downloadUrl = "https://health.data.ny.gov/api/views/jxy9-yhdk/rows.csv"
	val fileName = "rows.csv"
	val tableName = "<table_name>"
	val pathVolume = s"/Volumes/$catalog/$schema/$volume"
	val pathTable = s"$catalog.$schema"
	print(pathVolume) // Show the complete path
	print(pathTable) // Show the complete path
	```
	**R**
	```r
	catalog <- "<catalog_name>"
	schema <- "<schema_name>"
	volume <- "<volume_name>"
	download_url <- "https://health.data.ny.gov/api/views/jxy9-yhdk/rows.csv"
	file_name <- "rows.csv"
	table_name <- "<table_name>"
	path_volume <- paste("/Volumes/", catalog, "/", schema, "/", volume, sep = "")
	path_table <- paste(catalog, ".", schema, sep = "")
	print(path_volume) # Show the complete path
	print(path_table) # Show the complete path
	```
3. Press `Shift+Enter` to run the cell and create a new blank cell.
4. Load the CSV file into your volume. Choose one of the following methods:
	- **Upload using the workspace UI** — Use this method if you are on [Databricks Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations), or if the code download in option B fails with a network error. Free Edition and other serverless compute environments restrict outbound internet access, so you must upload the file from your local machine.
	- **Download using code** — Use this method if your compute environment has outbound internet access.
	**Option A: Upload using the workspace UI**
	1. On your local machine, open [health.data.ny.gov/api/views/jxy9-yhdk/rows.csv](https://health.data.ny.gov/api/views/jxy9-yhdk/rows.csv) in your browser. The file downloads to your computer as `rows.csv`, which matches the `file_name` variable defined previously.
	2. Go back to your Databricks workspace. In the sidebar, click **New Icon** **New > Add or upload data**.
	3. Click **Upload files to a volume**.
	4. Click **browse** and select the `rows.csv` file, or drag and drop it into the upload area.
	5. Under **Destination volume**, select the volume you specified above.
	6. After the upload finishes, return to your notebook and continue with [Step 2](#create-dataframe).
	For more details about uploading files, see [Work with files in Unity Catalog volumes](https://docs.databricks.com/aws/en/volumes/volume-files).
	**Option B: Download using code**
	Copy and paste the following code into the new empty notebook cell. This code copies the `rows.csv` file from [health.data.ny.gov](https://health.data.ny.gov/api/views/jxy9-yhdk/rows.csv) into your Unity Catalog volume using the [Databricks dbutils](https://docs.databricks.com/aws/en/dev-tools/databricks-utils#cp-command-dbutilsfscp) command. Press `Shift+Enter` to run the cell and then move to the next cell.
	**Python**
	```python
	dbutils.fs.cp(f"{download_url}", f"{path_volume}/{file_name}")
	```
	**Scala**
	```scala
	dbutils.fs.cp(downloadUrl, s"$pathVolume/$fileName")
	```
	**R**
	```r
	dbutils.fs.cp(download_url, paste(path_volume, "/", file_name, sep = ""))
	```

## Step 2: Create a DataFrame   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s4]

This step creates a DataFrame named `df1` with test data and then displays its contents.

1. Copy and paste the following code into the new empty notebook cell. This code creates the DataFrame with test data, and then displays the contents and the schema of the DataFrame.
	**Python**
	```python
	data = [[2021, "test", "Albany", "M", 42]]
	columns = ["Year", "First_Name", "County", "Sex", "Count"]
	df1 = spark.createDataFrame(data, schema="Year int, First_Name STRING, County STRING, Sex STRING, Count int")
	display(df1) # The display() method is specific to Databricks notebooks and provides a richer visualization.
	# df1.show() The show() method is a part of the Apache Spark DataFrame API and provides basic visualization.
	```
	**Scala**
	```scala
	val data = Seq((2021, "test", "Albany", "M", 42))
	val columns = Seq("Year", "First_Name", "County", "Sex", "Count")
	val df1 = data.toDF(columns: _*)
	display(df1) // The display() method is specific to Databricks notebooks and provides a richer visualization.
	// df1.show() The show() method is a part of the Apache Spark DataFrame API and provides basic visualization.
	```
	**R**
	```r
	# Load the SparkR package that is already preinstalled on the cluster.
	library(SparkR)
	data <- data.frame(
	  Year = as.integer(c(2021)),
	  First_Name = c("test"),
	  County = c("Albany"),
	  Sex = c("M"),
	  Count = as.integer(c(42))
	)
	df1 <- createDataFrame(data)
	display(df1) # The display() method is specific to Databricks notebooks and provides a richer visualization.
	# head(df1) The head() method is a part of the Apache SparkR DataFrame API and provides basic visualization.
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

## Step 3: Load data into a DataFrame from CSV file   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s5]

This step creates a DataFrame named `df_csv` from the CSV file that you previously loaded into your Unity Catalog volume. See [spark.read.csv](https://spark.apache.org/docs/latest/sql-data-sources-csv.html).

1. Copy and paste the following code into the new empty notebook cell. This code loads baby name data into DataFrame `df_csv` from the CSV file and then displays the contents of the DataFrame.
	**Python**
	```python
	df_csv = spark.read.csv(f"{path_volume}/{file_name}",
	    header=True,
	    inferSchema=True,
	    sep=",")
	display(df_csv)
	```
	**Scala**
	```scala
	val dfCsv = spark.read
	    .option("header", "true")
	    .option("inferSchema", "true")
	    .option("delimiter", ",")
	    .csv(s"$pathVolume/$fileName")
	display(dfCsv)
	```
	**R**
	```r
	df_csv <- read.df(paste(path_volume, "/", file_name, sep=""),
	    source="csv",
	    header = TRUE,
	    inferSchema = TRUE,
	    delimiter = ",")
	display(df_csv)
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

You can load data from many [supported file formats](https://docs.databricks.com/aws/en/query/formats/).

## Step 4: View and interact with your DataFrame   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s6]

View and interact with your baby names DataFrames using the following methods.

### Print the DataFrame schema   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s7]

Learn how to display the schema of an Apache Spark DataFrame. Apache Spark uses the term *schema* to refer to the names and data types of the columns in the DataFrame.

> [!note]
> Databricks also uses the term schema to describe a collection of tables registered to a catalog.

1. Copy and paste the following code into an empty notebook cell. This code shows the schema of your DataFrames with the `.printSchema()` method to view the schemas of the two DataFrames - to prepare to union the two DataFrames.
	**Python**
	```python
	df_csv.printSchema()
	df1.printSchema()
	```
	**Scala**
	```scala
	dfCsv.printSchema()
	df1.printSchema()
	```
	**R**
	```r
	printSchema(df_csv)
	printSchema(df1)
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Rename column in the DataFrame   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s8]

Learn how to rename a column in a DataFrame.

1. Copy and paste the following code into an empty notebook cell. This code renames a column in the `df1_csv` DataFrame to match the respective column in the `df1` DataFrame. This code uses the Apache Spark `withColumnRenamed()` method.
	**Python**
	```python
	df_csv = df_csv.withColumnRenamed("First Name", "First_Name")
	df_csv.printSchema()
	```
	**Scala**
	```scala
	val dfCsvRenamed = dfCsv.withColumnRenamed("First Name", "First_Name")
	// when modifying a DataFrame in Scala, you must assign it to a new variable
	dfCsvRenamed.printSchema()
	```
	**R**
	```r
	df_csv <- withColumnRenamed(df_csv, "First Name", "First_Name")
	printSchema(df_csv)
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Combine DataFrames   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s9]

Learn how to create a new DataFrame that adds the rows of one DataFrame to another.

1. Copy and paste the following code into an empty notebook cell. This code uses the Apache Spark `union()` method to combine the contents of your first DataFrame `df` with DataFrame `df_csv` containing the baby names data loaded from the CSV file.
	**Python**
	```python
	df = df1.union(df_csv)
	display(df)
	```
	**Scala**
	```scala
	val df = df1.union(dfCsvRenamed)
	display(df)
	```
	**R**
	```r
	display(df <- union(df1, df_csv))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Filter rows in a DataFrame   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s10]

Discover the most popular baby names in your data set by filtering rows, using the Apache Spark `.filter()` or `.where()` methods. Use filtering to select a subset of rows to return or modify in a DataFrame. There is no difference in performance or syntax, as seen in the following examples.

#### Using.filter() method   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s11]

1. Copy and paste the following code into an empty notebook cell. This code uses the Apache Spark `.filter()` method to display those rows in the DataFrame with a count of more than 50.
	**Python**
	```python
	display(df.filter(df["Count"] > 50))
	```
	**Scala**
	```scala
	display(df.filter(df("Count") > 50))
	```
	**R**
	```r
	display(filteredDF <- filter(df, df$Count > 50))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

#### Using.where() method   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s12]

1. Copy and paste the following code into an empty notebook cell. This code uses the Apache Spark `.where()` method to display those rows in the DataFrame with a count of more than 50.
	**Python**
	```python
	display(df.where(df["Count"] > 50))
	```
	**Scala**
	```scala
	display(df.where(df("Count") > 50))
	```
	**R**
	```r
	display(filtered_df <- where(df, df$Count > 50))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Select columns from a DataFrame and order by frequency   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s13]

Learn about which baby name frequency with the `select()` method to specify the columns from the DataFrame to return. Use the Apache Spark `orderby` and `desc` functions to order the results.

The pyspark.sql module for Apache Spark provides support for SQL functions. Among these functions that we use in this tutorial are the Apache Spark `orderBy()`, `desc()`, and `expr()` functions. You enable the use of these functions by importing them into your session as needed.

1. Copy and paste the following code into an empty notebook cell. This code imports the `desc()` function and then uses the Apache Spark `select()` method and Apache Spark `orderBy()` and `desc()` functions to display the most common names and their counts in descending order.
	**Python**
	```python
	from pyspark.sql.functions import desc
	display(df.select("First_Name", "Count").orderBy(desc("Count")))
	```
	**Scala**
	```scala
	import org.apache.spark.sql.functions.desc
	display(df.select("First_Name", "Count").orderBy(desc("Count")))
	```
	**R**
	```r
	display(arrange(select(df, df$First_Name, df$Count), desc(df$Count)))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Create a subset DataFrame   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s14]

Learn how to create a subset DataFrame from an existing DataFrame.

1. Copy and paste the following code into an empty notebook cell. This code uses the Apache Spark `filter` method to create a new DataFrame restricting the data by year, count, and sex. It uses the Apache Spark `select()` method to limit the columns. It also uses the Apache Spark `orderBy()` and `desc()` functions to sort the new DataFrame by count.
	**Python**
	```python
	subsetDF = df.filter((df["Year"] == 2009) & (df["Count"] > 100) & (df["Sex"] == "F")).select("First_Name", "County", "Count").orderBy(desc("Count"))
	display(subsetDF)
	```
	**Scala**
	```scala
	val subsetDF = df.filter((df("Year") === 2009) && (df("Count") > 100) && (df("Sex") === "F")).select("First_Name", "County", "Count").orderBy(desc("Count"))
	display(subsetDF)
	```
	**R**
	```r
	subsetDF <- select(filter(df, (df$Count > 100) & (df$year == 2009) & df["Sex"] == "F")), "First_Name", "County", "Count")
	display(subsetDF)
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

## Step 5: Save the DataFrame   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s15]

Learn how to save a DataFrame,. You can either save your DataFrame to a table or write the DataFrame to a file or multiple files.

### Save the DataFrame to a table   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s16]

Databricks uses the Delta Lake format for all tables by default. To save your DataFrame, you must have `CREATE` table privileges on the catalog and schema.

1. Copy and paste the following code into an empty notebook cell. This code saves the contents of the DataFrame to a table using the variable you defined at the start of this tutorial.
	**Python**
	```python
	df.write.mode("overwrite").saveAsTable(f"{path_table}.{table_name}")
	```
	**Scala**
	```scala
	df.write.mode("overwrite").saveAsTable(s"$pathTable" + "." + s"$tableName")
	```
	**R**
	```r
	saveAsTable(df, paste(path_table, ".", table_name), mode = "overwrite")
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

Most Apache Spark applications work on large data sets and in a distributed fashion. Apache Spark writes out a directory of files rather than a single file. Delta Lake splits the Parquet folders and files. Many data systems can read these directories of files. Databricks recommends using tables over file paths for most applications.

### Save the DataFrame to JSON files   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s17]

1. Copy and paste the following code into an empty notebook cell. This code saves the DataFrame to a directory of JSON files.
	**Python**
	```python
	df.write.format("json").mode("overwrite").save("/tmp/json_data")
	```
	**Scala**
	```scala
	df.write.format("json").mode("overwrite").save("/tmp/json_data")
	```
	**R**
	```r
	write.df(df, path = "/tmp/json_data", source = "json", mode = "overwrite")
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Read the DataFrame from a JSON file   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s18]

Learn how to use the Apache Spark `spark.read.format()` method to read JSON data from a directory into a DataFrame.

1. Copy and paste the following code into an empty notebook cell. This code displays the JSON files you saved in the previous example.
	**Python**
	```python
	display(spark.read.format("json").json("/tmp/json_data"))
	```
	**Scala**
	```scala
	display(spark.read.format("json").json("/tmp/json_data"))
	```
	**R**
	```r
	display(read.json("/tmp/json_data"))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

## Additional tasks: Run SQL queries in PySpark, Scala, and R   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s19]

Apache Spark DataFrames provide the following options to combine SQL with PySpark, Scala, and R. You can run the following code in the same notebook that you created for this tutorial.

### Specify a column as a SQL query   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s20]

Learn how to use the Apache Spark `selectExpr()` method. This is a variant of the `select()` method that accepts SQL expressions and return an updated DataFrame. This method allows you to use a SQL expression, such as `upper`.

1. Copy and paste the following code into an empty notebook cell. This code uses the Apache Spark `selectExpr()` method and the SQL `upper` expression to convert a string column to upper case (and rename the column).
	**Python**
	```python
	display(df.selectExpr("Count", "upper(County) as big_name"))
	```
	**Scala**
	```scala
	display(df.selectExpr("Count", "upper(County) as big_name"))
	```
	**R**
	```r
	display(df_selected <- selectExpr(df, "Count", "upper(County) as big_name"))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Use expr() to use SQL syntax for a column   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s21]

Learn how to import and use the Apache Spark `expr()` function to use SQL syntax anywhere a column would be specified.

1. Copy and paste the following code into an empty notebook cell. This code imports the `expr()` function and then uses the Apache Spark `expr()` function and the SQL `lower` expression to convert a string column to lower case (and rename the column).
	**Python**
	```python
	from pyspark.sql.functions import expr
	display(df.select("Count", expr("lower(County) as little_name")))
	```
	**Scala**
	```scala
	import org.apache.spark.sql.functions.{col, expr}
	// Scala requires us to import the col() function as well as the expr() function
	display(df.select(col("Count"), expr("lower(County) as little_name")))
	```
	**R**
	```r
	display(df_selected <- selectExpr(df, "Count", "lower(County) as little_name"))
	# expr() function is not supported in R, selectExpr in SparkR replicates this functionality
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

### Run an arbitrary SQL query using spark.sql() function   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s22]

Learn how to use the Apache Spark `spark.sql()` function to run arbitrary SQL queries.

1. Copy and paste the following code into an empty notebook cell. This code uses the Apache Spark `spark.sql()` function to query a SQL table using SQL syntax.
	**Python**
	```python
	display(spark.sql(f"SELECT * FROM {path_table}.{table_name}"))
	```
	**Scala**
	```scala
	display(spark.sql(s"SELECT * FROM $pathTable.$tableName"))
	```
	**R**
	```r
	display(sql(paste("SELECT * FROM", path_table, ".", table_name)))
	```
2. Press `Shift+Enter` to run the cell and then move to the next cell.

## DataFrame tutorial notebooks   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s23]

The following notebooks include the examples queries from this tutorial.

**Python**

#### DataFrames tutorial using Python   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s24]

**Scala**

#### DataFrames tutorial using Scala   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s25]

**R**

#### DataFrames tutorial using R   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s26]

## Additional resources   ^[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes#s27]

- [PySpark on Databricks](https://docs.databricks.com/aws/en/pyspark/)
- [Reference for Apache Spark APIs](https://docs.databricks.com/aws/en/reference/spark)
- [Convert between PySpark and pandas DataFrames](https://docs.databricks.com/aws/en/pandas/pyspark-pandas-conversion)
- [Pandas API on Spark](https://docs.databricks.com/aws/en/pandas/pandas-on-spark)

## Liên kết
- [[#Step 4: View and interact with your DataFrame]] **DETAILS** → [[#Print the DataFrame schema]] — mục con *Print the DataFrame schema*
- [[#Step 4: View and interact with your DataFrame]] **DETAILS** → [[#Rename column in the DataFrame]] — mục con *Rename column in the DataFrame*
- [[#Step 4: View and interact with your DataFrame]] **DETAILS** → [[#Combine DataFrames]] — mục con *Combine DataFrames*
- [[#Step 4: View and interact with your DataFrame]] **DETAILS** → [[#Filter rows in a DataFrame]] — mục con *Filter rows in a DataFrame*
- [[#Step 4: View and interact with your DataFrame]] **DETAILS** → [[#Select columns from a DataFrame and order by frequency]] — mục con *Select columns from a DataFrame and order by frequency*
- [[#Step 4: View and interact with your DataFrame]] **DETAILS** → [[#Create a subset DataFrame]] — mục con *Create a subset DataFrame*
- [[#Filter rows in a DataFrame]] **DETAILS** → [[#Using.filter() method]] — mục con *Using.filter() method*
- [[#Filter rows in a DataFrame]] **DETAILS** → [[#Using.where() method]] — mục con *Using.where() method*
- [[#Step 5: Save the DataFrame]] **DETAILS** → [[#Save the DataFrame to a table]] — mục con *Save the DataFrame to a table*
- [[#Step 5: Save the DataFrame]] **DETAILS** → [[#Save the DataFrame to JSON files]] — mục con *Save the DataFrame to JSON files*
- [[#Step 5: Save the DataFrame]] **DETAILS** → [[#Read the DataFrame from a JSON file]] — mục con *Read the DataFrame from a JSON file*
- [[#Additional tasks: Run SQL queries in PySpark, Scala, and R]] **DETAILS** → [[#Specify a column as a SQL query]] — mục con *Specify a column as a SQL query*
- [[#Additional tasks: Run SQL queries in PySpark, Scala, and R]] **DETAILS** → [[#Use expr() to use SQL syntax for a column]] — mục con *Use expr() to use SQL syntax for a column*
- [[#Additional tasks: Run SQL queries in PySpark, Scala, and R]] **DETAILS** → [[#Run an arbitrary SQL query using spark.sql() function]] — mục con *Run an arbitrary SQL query using spark.sql() function*
- [[#DataFrame tutorial notebooks]] **DETAILS** → [[#DataFrames tutorial using Python]] — mục con *DataFrames tutorial using Python*
- [[#DataFrame tutorial notebooks]] **DETAILS** → [[#DataFrames tutorial using Scala]] — mục con *DataFrames tutorial using Scala*
- [[#DataFrame tutorial notebooks]] **DETAILS** → [[#DataFrames tutorial using R]] — mục con *DataFrames tutorial using R*

## Liên quan
- [[dbx-databricks-free-edition-limitations]] — trang gốc có link tới trang *Databricks Free Edition limitations*
- [[dbx-what-is-unity-catalog]] — trang gốc có link tới trang *What is Unity Catalog?*
- [[dbx-unity-catalog-privileges-reference]] — trang gốc có link tới trang *Unity Catalog privileges reference*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes]] (silver) — https://docs.databricks.com/aws/en/getting-started/dataframes
