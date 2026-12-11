---
doc_id: dbxdoc-tutorial-load-and-transform-data-using-apache-spark-dataframes
title: "Tutorial: Load and transform data using Apache Spark DataFrames"
bronze: "bronze/databricks-docs-de-associate/Tutorial Load and transform data using Apache Spark DataFrames.md"
bronze_sha1: ea2c2bce6ced
source_url: https://docs.databricks.com/aws/en/getting-started/dataframes
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Tutorial: Load and transform data using Apache Spark DataFrames

Trang tài liệu chính thức Databricks (AWS). Learn how to load and transform data using the Apache Spark Python (PySpark) DataFrame API, the Apache Spark Scala DataFrame API, and the SparkR SparkDataFrame API in Databricks. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-52 | prose, list, callout | This tutorial shows you how to load and transform data using the Apache Spark Python (PySpark) DataFrame API, the Apache Spark Scala DataFrame API, and the SparkR SparkDataFrame API in Databricks. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Giới thiệu]] |
| s1 | What is a DataFrame? | L53-58 | prose | A DataFrame is a two-dimensional labeled data structure with columns of potentially different types. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#What is a DataFrame?]] |
| s2 | Requirements | L59-73 | prose, list, callout | To complete the following tutorial, you must meet the following requirements: To use the examples in this tutorial, your workspace must have Unity Catalog enabled. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Requirements]] |
| s3 | Step 1: Define variables and load CSV file | L74-154 | prose, list, callout, code:sql, code:python×2, code:scala×2, code:r×2 | This step defines variables for use in this tutorial and then loads a CSV file containing baby name data from health.data.ny.gov into your Unity Catalog volume. Contains code sql, python×2, scala×2, r×2. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 1: Define variables and load CSV file]] |
| s4 | Step 2: Create a DataFrame | L155-192 | prose, list, code:python, code:scala, code:r | This step creates a DataFrame named df1 with test data and then displays its contents. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 2: Create a DataFrame]] |
| s5 | Step 3: Load data into a DataFrame from CSV file | L193-227 | prose, list, code:python, code:scala, code:r | This step creates a DataFrame named df_csv from the CSV file that you previously loaded into your Unity Catalog volume. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 3: Load data into a DataFrame from CSV file]] |
| s6 | Step 4: View and interact with your DataFrame | L228-231 | prose | View and interact with your baby names DataFrames using the following methods. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 4: View and interact with your DataFrame]] |
| s7 | › Print the DataFrame schema | L232-256 | prose, list, callout, code:python, code:scala, code:r | Learn how to display the schema of an Apache Spark DataFrame. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Print the DataFrame schema]] |
| s8 | › Rename column in the DataFrame | L257-279 | prose, list, code:python, code:scala, code:r | Learn how to rename a column in a DataFrame. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Rename column in the DataFrame]] |
| s9 | › Combine DataFrames | L280-300 | prose, list, code:python, code:scala, code:r | Learn how to create a new DataFrame that adds the rows of one DataFrame to another. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Combine DataFrames]] |
| s10 | › Filter rows in a DataFrame | L301-304 | prose | Discover the most popular baby names in your data set by filtering rows, using the Apache Spark .filter() or .where() methods. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Filter rows in a DataFrame]] |
| s11 | › › Using.filter() method | L305-321 | prose, list, code:python, code:scala, code:r | Copy and paste the following code into an empty notebook cell. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Using.filter() method]] |
| s12 | › › Using.where() method | L322-338 | prose, list, code:python, code:scala, code:r | Copy and paste the following code into an empty notebook cell. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Using.where() method]] |
| s13 | › Select columns from a DataFrame and order by frequency | L339-361 | prose, list, code:python, code:scala, code:r | Learn about which baby name frequency with the select() method to specify the columns from the DataFrame to return. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Select columns from a DataFrame and order by frequency]] |
| s14 | › Create a subset DataFrame | L362-383 | prose, list, code:python, code:scala, code:r | Learn how to create a subset DataFrame from an existing DataFrame. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Create a subset DataFrame]] |
| s15 | Step 5: Save the DataFrame | L384-387 | prose | Learn how to save a DataFrame,. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 5: Save the DataFrame]] |
| s16 | › Save the DataFrame to a table | L388-408 | prose, list, code:python, code:scala, code:r | Databricks uses the Delta Lake format for all tables by default. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Save the DataFrame to a table]] |
| s17 | › Save the DataFrame to JSON files | L409-425 | prose, list, code:python, code:scala, code:r | Copy and paste the following code into an empty notebook cell. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Save the DataFrame to JSON files]] |
| s18 | › Read the DataFrame from a JSON file | L426-444 | prose, list, code:python, code:scala, code:r | Learn how to use the Apache Spark spark.read.format() method to read JSON data from a directory into a DataFrame. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Read the DataFrame from a JSON file]] |
| s19 | Additional tasks: Run SQL queries in PySpark, Scala, and R | L445-448 | prose | Apache Spark DataFrames provide the following options to combine SQL with PySpark, Scala, and R. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Additional tasks: Run SQL queries in PySpark, Scala, and R]] |
| s20 | › Specify a column as a SQL query | L449-467 | prose, list, code:python, code:scala, code:r | Learn how to use the Apache Spark selectExpr() method. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Specify a column as a SQL query]] |
| s21 | › Use expr() to use SQL syntax for a column | L468-490 | prose, list, code:python, code:scala, code:r | Learn how to import and use the Apache Spark expr() function to use SQL syntax anywhere a column would be specified. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Use expr() to use SQL syntax for a column]] |
| s22 | › Run an arbitrary SQL query using spark.sql() function | L491-509 | prose, list, code:python, code:scala, code:r | Learn how to use the Apache Spark spark.sql() function to run arbitrary SQL queries. Contains code python, scala, r. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Run an arbitrary SQL query using spark.sql() function]] |
| s23 | DataFrame tutorial notebooks | L510-515 | prose | The following notebooks include the examples queries from this tutorial. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#DataFrame tutorial notebooks]] |
| s24 | › › DataFrames tutorial using Python | L516-519 | prose | *Scala | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#DataFrames tutorial using Python]] |
| s25 | › › DataFrames tutorial using Scala | L520-523 | prose | *R | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#DataFrames tutorial using Scala]] |
| s26 | › › DataFrames tutorial using R | L524-525 | — | Heading only. | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#DataFrames tutorial using R]] |
| s27 | Additional resources | L526-532 | list | PySpark on Databricks; Reference for Apache Spark APIs; Convert between PySpark and pandas DataFrames; Pandas API on Spark | [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Additional resources]] |
