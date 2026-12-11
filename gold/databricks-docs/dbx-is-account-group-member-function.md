---
topic: databricks-docs
sources: [dbxdoc-is-account-group-member-function#s0-s5]
updated: 2026-11-30
---

# is_account_group_member function

Trang tài liệu chính thức Databricks (AWS): Learn the syntax of the is\\_account\\_group\\_member function of the SQL language in Databricks SQL and Databricks Runtime. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Column masking và row-level security" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-is-account-group-member-function#s0]

**Applies to:** **check marked yes** Databricks SQL **check marked yes** Databricks Runtime **check marked yes** Unity Catalog only

Returns true if the [session (connected) user](https://docs.databricks.com/aws/en/sql/language-manual/functions/session_user) is a direct or indirect member of the specified group at the account level.

## Syntax   ^[dbxdoc-is-account-group-member-function#s1]

```
is_account_group_member(group)
```

## Arguments   ^[dbxdoc-is-account-group-member-function#s2]

- `group`: A `STRING` expression specifying a group.

## Returns   ^[dbxdoc-is-account-group-member-function#s3]

A `BOOLEAN`.

## Examples   ^[dbxdoc-is-account-group-member-function#s4]

```sql
> SELECT is_account_group_member('admins');
 false

> SELECT is_account_group_member('dev');
 true
```

## Related functions   ^[dbxdoc-is-account-group-member-function#s5]

- [`current_user` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/current_user)
- [`session_user` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/session_user)
- [`user_identity_attribute_values` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/user_identity_attribute_values)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-is-account-group-member-function]] (silver) — https://docs.databricks.com/aws/en/sql/language-manual/functions/is_account_group_member
