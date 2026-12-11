---
doc_id: dbxdoc-tutorial-configure-abac-with-sql
title: "Tutorial: Configure ABAC with SQL"
bronze: "bronze/databricks-docs-de-associate/Tutorial Configure ABAC with SQL.md"
bronze_sha1: 6b3c97520946
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/tutorial-sql
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Tutorial: Configure ABAC with SQL

Trang tài liệu chính thức Databricks (AWS). Create ABAC row filter, column mask, and conditional email masking policies in Unity Catalog using SQL DDL. Thuộc phần *Governance and Security* (15%), mục tiêu "ABAC policy của Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-30 | prose, list | This tutorial shows you how to configure row filter and column mask ABAC policies in Unity Catalog using SQL. | [[dbx-tutorial-configure-abac-with-sql#Giới thiệu]] |
| s1 | Prerequisites | L31-39 | prose, list | Databricks Runtime 16.4 or above, or serverless compute. | [[dbx-tutorial-configure-abac-with-sql#Prerequisites]] |
| s2 | Step 1: Create governed tags | L40-61 | prose, list, callout | Governed tags are key-value pairs defined at the account level. | [[dbx-tutorial-configure-abac-with-sql#Step 1: Create governed tags]] |
| s3 | Step 2: Create the customers table | L62-107 | prose, code:sql×3 | Create a catalog, schema, and table with customer profiles. Contains code sql×3. | [[dbx-tutorial-configure-abac-with-sql#Step 2: Create the customers table]] |
| s4 | Step 3: Add governed tags to columns | L108-131 | prose, code:sql | Tag the ssn_number, home_address, and email columns with the pii governed tag. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 3: Add governed tags to columns]] |
| s5 | Step 4: Create a UDF to detect EU addresses | L132-154 | prose, list, callout, code:sql | This UDF is passed the value of every column tagged pii = address and returns: FALSE if the address contains EU, E.U., or Europe — the row is hidden. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 4: Create a UDF to detect EU addresses]] |
| s6 | Step 5: Create a row filter policy | L155-170 | prose, code:sql | To create a policy, you must have MANAGE on the object or ownership of the object. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 5: Create a row filter policy]] |
| s7 | Step 6: Test the row filter | L171-180 | prose, code:sql | Run the following query to verify that the row filter policy is working. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 6: Test the row filter]] |
| s8 | Step 7: Create a UDF to mask SSNs | L181-190 | prose, code:sql | This UDF returns a fully-redacted placeholder for any SSN value passed to it. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 7: Create a UDF to mask SSNs]] |
| s9 | Step 8: Create a column mask policy | L191-204 | prose, code:sql | Create a policy that targets all columns tagged pii = ssn and applies the redact_ssn function to each. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 8: Create a column mask policy]] |
| s10 | Step 9: Test the column mask | L205-214 | prose, code:sql | Run the following query to verify that both the row filter and column mask are active. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 9: Test the column mask]] |
| s11 | Extend: Conditional email masking | L215-218 | prose | The following steps extend the tutorial with consent-aware email masking. | [[dbx-tutorial-configure-abac-with-sql#Extend: Conditional email masking]] |
| s12 | › Step 10: Create a consent-aware email masking UDF | L219-233 | prose, list, code:sql | This UDF takes two arguments: email: the actual email value from the matched column; consent: the value of the has_consent column on the same row Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 10: Create a consent-aware email masking UDF]] |
| s13 | › Step 11: Create the conditional email masking policy | L234-252 | prose, callout, code:sql | This policy targets columns tagged pii = email and passes the has_consent column to the UDF. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 11: Create the conditional email masking policy]] |
| s14 | › Step 12: Test conditional email masking | L253-275 | prose, table, code:sql | Run the following query to verify that all three policies are working together. Contains table columns first_name, has_consent, email, ssn_number; code sql. | [[dbx-tutorial-configure-abac-with-sql#Step 12: Test conditional email masking]] |
| s15 | Summary | L276-283 | prose, list | This tutorial demonstrated three ABAC patterns: Row filtering: hide rows based on column values matched by governed tags; Column masking: mask columns matched by governed tags; Conditional masking: mask a column… | [[dbx-tutorial-configure-abac-with-sql#Summary]] |
| s16 | Clean up | L284-300 | prose, code:sql | To remove all objects created in this tutorial, run the following. Contains code sql. | [[dbx-tutorial-configure-abac-with-sql#Clean up]] |
