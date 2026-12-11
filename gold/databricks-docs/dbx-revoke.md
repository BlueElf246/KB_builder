---
topic: databricks-docs
sources: [dbxdoc-revoke#s0-s4]
updated: 2026-11-30
---

# REVOKE

Trang tài liệu chính thức Databricks (AWS): Revoke an explicitly granted or denied privilege on a securable object with REVOKE in Databricks SQL and Databricks Runtime. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-revoke#s0]

**Applies to:** **check marked yes** Databricks SQL **check marked yes** Databricks Runtime

Revokes an *explicitly* granted or denied [privilege](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#privilege-types) on a [securable object](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#securable-objects) from a [principal](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-principal).

> [!note]
> Modifying access to the `samples` catalog is not supported. This catalog is available to all workspaces, but is read-only.

Use [REVOKE ON SHARE](https://docs.databricks.com/aws/en/sql/language-manual/security-revoke-share) to revoke access on [shares](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-sharing#shares) from [recipients](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-sharing#recipients).

## Syntax   ^[dbxdoc-revoke#s1]

```
REVOKE privilege_types ON securable_object FROM principal

privilege_types
  { ALL PRIVILEGES |
    privilege_type [, ...] }
```

## Parameters   ^[dbxdoc-revoke#s2]

- **privilege\_types**
	This identifies one or more privileges to be revoked from the `principal`.
	- **`ALL PRIVILEGES`**
		Revoke all privileges applicable to the `securable_object`. In Unity Catalog, when `ALL PRIVILEGES` is revoked, both the `ALL PRIVILEGES` grant and any individual privileges implied by it are revoked. Privileges that are not part of `ALL PRIVILEGES`, such as `MANAGE`, `READ METADATA`, `EXTERNAL USE LOCATION`, and `EXTERNAL USE SCHEMA`, are not affected.
	- **[privilege\_type](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#privilege-types)**
		The specific privilege to be revoked on the `securable_object` from the `principal`.
- **[securable\_object](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#securable-objects)**
	The object on which the privileges are granted to the principal.
- **[principal](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-principal)**
	A user, service principal, or group from which the privileges are revoked. You must enclose users, service principals, and group names with [special characters](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-identifiers#delimited-identifiers) in backticks (`` ` ` ``).

## Examples   ^[dbxdoc-revoke#s3]

```sql
> REVOKE ALL PRIVILEGES ON SCHEMA default FROM `alf@melmak.et`;

> REVOKE SELECT ON TABLE t FROM aliens;
```

> [!note]
> A `REVOKE` statement succeeds even if the specified privileges were not granted in the first place. It ensures that the privileges are not present, regardless of their previous state.

## Related articles   ^[dbxdoc-revoke#s4]

- [GRANT](https://docs.databricks.com/aws/en/sql/language-manual/security-grant)
- [REPAIR PRIVILEGES](https://docs.databricks.com/aws/en/sql/language-manual/security-msck)
- [REVOKE ON SHARE](https://docs.databricks.com/aws/en/sql/language-manual/security-revoke-share)
- [SHOW GRANTS](https://docs.databricks.com/aws/en/sql/language-manual/security-show-grant)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-grant]] — trang gốc có link tới trang *GRANT*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-revoke]] (silver) — https://docs.databricks.com/aws/en/sql/language-manual/security-revoke
