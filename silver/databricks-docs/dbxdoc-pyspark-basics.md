---
doc_id: dbxdoc-pyspark-basics
title: "PySpark basics"
bronze: "bronze/databricks-docs-de-associate/PySpark basics.md"
bronze_sha1: 27402db147cb
source_url: https://docs.databricks.com/aws/en/pyspark/basics
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# PySpark basics

Trang tài liệu chính thức Databricks (AWS). Discover everything you need to know to quickly start using PySpark. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This article walks through simple examples to illustrate usage of PySpark. | [[dbx-pyspark-basics#Giới thiệu]] |
| s1 | Upload data | L15-18 | prose | Some examples in this article use Databricks-provided sample data to demonstrate using DataFrames to load, transform, and save data. | [[dbx-pyspark-basics#Upload data]] |
| s2 | › About Databricks sample data | L19-25 | prose, list | Databricks provides sample data in the samples catalog and in the /databricks-datasets directory. | [[dbx-pyspark-basics#About Databricks sample data]] |
| s3 | Import data types | L26-43 | prose, code:python | Many PySpark operations require that you use SQL functions or interact with native Spark types. Contains code python. | [[dbx-pyspark-basics#Import data types]] |
| s4 | Create a DataFrame | L44-47 | prose | There are several ways to create a DataFrame. | [[dbx-pyspark-basics#Create a DataFrame]] |
| s5 | › Create a DataFrame with specified values | L48-73 | prose, code:python×2 | To create a DataFrame with specified values, use the createDataFrame method, where rows are expressed as a list of tuples: Notice in the output that the data types of columns of df_children are automatically inferred. Contains code python×2. | [[dbx-pyspark-basics#Create a DataFrame with specified values]] |
| s6 | › Create a DataFrame from a table in Unity Catalog | L74-84 | prose, code:python | To create a DataFrame from a table in Unity Catalog, use the table method identifying the table using the format <catalog-name>.<schema-name>.<table-name>. Contains code python. | [[dbx-pyspark-basics#Create a DataFrame from a table in Unity Catalog]] |
| s7 | › Create a DataFrame from an uploaded file | L85-105 | prose, code:python | To create a DataFrame from a file you uploaded to Unity Catalog volumes, use the read property. Contains code python. | [[dbx-pyspark-basics#Create a DataFrame from an uploaded file]] |
| s8 | › Create a DataFrame from a JSON response | L106-126 | prose, callout, code:python | To create a DataFrame from a JSON response payload returned by a REST API, use the Python requests package to query and parse the response. Contains code python. | [[dbx-pyspark-basics#Create a DataFrame from a JSON response]] |
| s9 | › › Select a JSON field or object | L127-140 | prose, code:python×2 | To select a specific field or object from the converted JSON, use the [] notation. Contains code python×2. | [[dbx-pyspark-basics#Select a JSON field or object]] |
| s10 | › Create a DataFrame from a file | L141-168 | prose, code:python×3 | To demonstrate creating a DataFrame from a file, this example loads CSV data in the /databricks-datasets directory. Contains code python×3. | [[dbx-pyspark-basics#Create a DataFrame from a file]] |
| s11 | Transform data with DataFrames | L169-178 | prose, list | DataFrames make it easy to transform data using built-in methods to sort, filter and aggregate data. | [[dbx-pyspark-basics#Transform data with DataFrames]] |
| s12 | › Column operations | L179-191 | prose, list, callout | Spark provides many basic column operations: Select columns; Create columns; Rename columns; Cast column types; Remove columns; To output all of the columns in a DataFrame, use columns, for example df_customer.columns. | [[dbx-pyspark-basics#Column operations]] |
| s13 | › › Select columns | L192-248 | prose, code:python×6 | You can select specific columns using select and col. Contains code python×6. | [[dbx-pyspark-basics#Select columns]] |
| s14 | › › Create columns | L249-256 | prose, code:python | To create a new column, use the withColumn method. Contains code python. | [[dbx-pyspark-basics#Create columns]] |
| s15 | › › Rename columns | L257-276 | prose, code:python×2 | To rename a column, use the withColumnRenamed method, which accepts the existing and new column names: The alias method is especially helpful when you want to rename your columns as part of aggregations: Contains code python×2. | [[dbx-pyspark-basics#Rename columns]] |
| s16 | › › Cast column types | L277-287 | prose, code:python | In some cases you may want to change the data type for one or more of the columns in your DataFrame. Contains code python. | [[dbx-pyspark-basics#Cast column types]] |
| s17 | › › Remove columns | L288-301 | prose, code:python×2 | To remove columns, you can omit columns during a select or select(*) except or you can use the drop method: You can also drop multiple columns at once: Contains code python×2. | [[dbx-pyspark-basics#Remove columns]] |
| s18 | › Row operations | L302-312 | prose, list | Spark provides many basic row operations: Filter rows; Remove duplicate rows; Handle null values; Append rows; Sort rows; Filter rows | [[dbx-pyspark-basics#Row operations]] |
| s19 | › › Filter rows | L313-331 | prose, code:python×3 | To filter rows, use the filter or where method on a DataFrame to return only certain rows. Contains code python×3. | [[dbx-pyspark-basics#Filter rows]] |
| s20 | › › Remove duplicate rows | L332-339 | prose, code:python | To de-duplicate rows, use distinct, which returns only the unique rows. Contains code python. | [[dbx-pyspark-basics#Remove duplicate rows]] |
| s21 | › › Handle null values | L340-374 | prose, code:python×5 | To handle null values, drop rows that contain null values using the na.drop method. Contains code python×5. | [[dbx-pyspark-basics#Handle null values]] |
| s22 | › › Append rows | L375-387 | prose, callout, code:python | To append rows you need to use the union method to create a new DataFrame. Contains code python. | [[dbx-pyspark-basics#Append rows]] |
| s23 | › › Sort rows | L388-417 | prose, callout, code:python×4 | Sorting can be expensive at scale, and if you store sorted data and reload the data with Spark, order is not guaranteed. Contains code python×4. | [[dbx-pyspark-basics#Sort rows]] |
| s24 | › Join DataFrames | L418-457 | prose, list, code:python×2 | To join two or more DataFrames, use the join method. Contains code python×2. | [[dbx-pyspark-basics#Join DataFrames]] |
| s25 | › Aggregate data | L458-490 | prose, code:python×3 | To aggregate data in a DataFrame, similar to a GROUP BY in SQL, use the groupBy method to specify columns to group by and the agg method to specify aggregations. Contains code python×3. | [[dbx-pyspark-basics#Aggregate data]] |
| s26 | › Chaining calls | L491-507 | prose, code:python | Methods that transform DataFrames return DataFrames, and Spark does not act on transformations until actions are called. Contains code python. | [[dbx-pyspark-basics#Chaining calls]] |
| s27 | Visualize your DataFrame | L508-517 | prose, code:python | To visualize a DataFrame in a notebook, click the + sign next to table on the top left of the DataFrame, then select Visualization to add one or more charts based on your DataFrame. Contains code python. | [[dbx-pyspark-basics#Visualize your DataFrame]] |
| s28 | Save your data | L518-521 | prose | Once you have transformed your data, you can save it using the DataFrameWriter methods. | [[dbx-pyspark-basics#Save your data]] |
| s29 | › Save your DataFrame as a table | L522-529 | prose, code:python | To save your DataFrame as a table in Unity Catalog, use the write.saveAsTable method and specify the path in the format <catalog-name>.<schema-name>.<table-name>. Contains code python. | [[dbx-pyspark-basics#Save your DataFrame as a table]] |
| s30 | › Write your DataFrame as CSV | L530-550 | prose, list, code:python | To write your DataFrame to *.csv format, use the write.csv method, specifying the format and options. Contains code python. | [[dbx-pyspark-basics#Write your DataFrame as CSV]] |
| s31 | Additional resources | L551-561 | prose, list | To leverage more Spark capabilities on Databricks, see: Visualizations; Automation with jobs; IDEs and SDKs; UDFs (User Defined Functions); Structured Streaming; Machine Learning Library (MLlib) | [[dbx-pyspark-basics#Additional resources]] |
