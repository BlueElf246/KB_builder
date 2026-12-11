---
title: "REVOKE"
source: "https://docs.databricks.com/aws/en/sql/language-manual/security-revoke"
author:
published: 2026-09-11
created: 2026-11-30
description: "Revoke an explicitly granted or denied privilege on a securable object with REVOKE in Databricks SQL and Databricks Runtime."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
**Applies to:** **check marked yes** Databricks SQL **check marked yes** Databricks Runtime

Revokes an *explicitly* granted or denied [privilege](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#privilege-types) on a [securable object](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#securable-objects) from a [principal](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-principal).

> [!note]
> Modifying access to the `samples` catalog is not supported. This catalog is available to all workspaces, but is read-only.

Use [REVOKE ON SHARE](https://docs.databricks.com/aws/en/sql/language-manual/security-revoke-share) to revoke access on [shares](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-sharing#shares) from [recipients](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-sharing#recipients).

## Syntax

```
REVOKE privilege_types ON securable_object FROM principal

privilege_types
  { ALL PRIVILEGES |
    privilege_type [, ...] }
```

## Parameters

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

## Examples

```sql
> REVOKE ALL PRIVILEGES ON SCHEMA default FROM `alf@melmak.et`;

> REVOKE SELECT ON TABLE t FROM aliens;
```

> [!note]
> A `REVOKE` statement succeeds even if the specified privileges were not granted in the first place. It ensures that the privileges are not present, regardless of their previous state.

## Related articles

- [GRANT](https://docs.databricks.com/aws/en/sql/language-manual/security-grant)
- [REPAIR PRIVILEGES](https://docs.databricks.com/aws/en/sql/language-manual/security-msck)
- [REVOKE ON SHARE](https://docs.databricks.com/aws/en/sql/language-manual/security-revoke-share)
- [SHOW GRANTS](https://docs.databricks.com/aws/en/sql/language-manual/security-show-grant)
