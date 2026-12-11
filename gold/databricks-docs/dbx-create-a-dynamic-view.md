---
topic: databricks-docs
sources: [dbxdoc-create-a-dynamic-view#s0-s4]
updated: 2026-11-30
---

# Create a dynamic view

Trang tài liệu chính thức Databricks (AWS): Learn what a dynamic view is on Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 3 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Column masking và row-level security" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-create-a-dynamic-view#s0]

In Unity Catalog, you can use dynamic views to configure fine-grained access control, including:

- Security at the level of columns or rows.
- Data masking.

Unity Catalog introduces the following functions, which allow you to dynamically limit which users can access a row, column, or record in a view:

- [`session_user()`](https://docs.databricks.com/aws/en/sql/language-manual/functions/session_user): Returns the current user's email address.
- `is_account_group_member()`: Returns `TRUE` if the current user is a member of a specific account-level group. Recommended for use in dynamic views against Unity Catalog data.
- `is_member()`: Returns `TRUE` if the current user is a member of a specific workspace-level group. This function is provided for compatibility with the existing Hive metastore. Avoid using it with views against Unity Catalog data, because it does not evaluate account-level group membership.

Databricks recommends that you not grant users the ability to read the tables and views referenced in the view.

The following examples illustrate how to create dynamic views in Unity Catalog.

## Requirements   ^[dbxdoc-create-a-dynamic-view#s1]

To create or read dynamic views, requirements are the same as [those for standard views](https://docs.databricks.com/aws/en/views/create-views), except for compute requirements. You must use one of the following compute resources:

- A SQL warehouse.
- Compute with standard access mode (formerly shared access mode).
- Compute with dedicated access mode (formerly single user access mode) on Databricks Runtime 15.4 LTS or above.

You cannot read dynamic views using dedicated compute on Databricks Runtime 15.3 or below.

To take advantage of the data filtering provided in Databricks Runtime 15.4 LTS and above, you must also verify that *your workspace is enabled for serverless compute*, because the data filtering functionality that supports dynamic views runs on serverless compute. You might therefore be charged for serverless compute resources when you use dedicated compute to read dynamic views. See [Fine-grained access control on dedicated compute](https://docs.databricks.com/aws/en/compute/single-user-fgac).

## Column-level permissions   ^[dbxdoc-create-a-dynamic-view#s2]

With a dynamic view, you can limit the columns a specific user or group can access. In the following example, only members of the `auditors` group can access email addresses from the `sales_raw` table. During query analysis, Apache Spark replaces the `CASE` statement with either the literal string `REDACTED` or the actual contents of the email address column. Other columns are returned as normal. This strategy has no negative impact on the query performance.

```sql
-- Alias the field 'email' to itself (as 'email') to prevent the
-- permission logic from showing up directly in the column name results.
CREATE VIEW sales_redacted AS
SELECT
  user_id,
  CASE WHEN
    is_account_group_member('auditors') THEN email
    ELSE 'REDACTED'
  END AS email,
  country,
  product,
  total
FROM sales_raw
```

## Row-level permissions   ^[dbxdoc-create-a-dynamic-view#s3]

With a dynamic view, you can specify permissions down to the row or field level. In the following example, only members of the `managers` group can view transaction amounts when they exceed $1,000,000. Matching results are filtered out for other users.

```sql
CREATE VIEW sales_redacted AS
SELECT
  user_id,
  country,
  product,
  total
FROM sales_raw
WHERE
  CASE
    WHEN is_account_group_member('managers') THEN TRUE
    ELSE total <= 1000000
  END;
```

## Data masking   ^[dbxdoc-create-a-dynamic-view#s4]

Because views in Unity Catalog use Spark SQL, you can implement advanced data masking by using more complex SQL expressions and regular expressions. In the following example, all users can analyze email domains, but only members of the `auditors` group can view a user's entire email address.

```sql
-- The regexp_extract function takes an email address such as
-- user.x.lastname@example.com and extracts 'example', allowing
-- analysts to query the domain name.

CREATE VIEW sales_redacted AS
SELECT
  user_id,
  region,
  CASE
    WHEN is_account_group_member('auditors') THEN email
    ELSE regexp_extract(email, '^.*@(.*)$', 1)
  END
  FROM sales_raw
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-create-a-dynamic-view]] (silver) — https://docs.databricks.com/aws/en/views/dynamic
