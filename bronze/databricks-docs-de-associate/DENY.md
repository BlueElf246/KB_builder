---
title: "DENY"
source: "https://docs.databricks.com/aws/en/sql/language-manual/security-deny"
author:
published: 2026-09-11
created: 2026-11-30
description: "Deny a privilege on a securable object to a principal with DENY in Databricks SQL and Databricks Runtime."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
**Applies to:** **check marked yes** Databricks SQL **check marked yes** Databricks Runtime

> [!important]
> This function is not supported by Unity Catalog.

Denies a [privilege](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#privilege-types) on a [securable object](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#securable-objects) to a [principal](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-principal). Denying a privilege takes precedent over any explicit or implicit grant.

Denying a privilege on a schema (for example a `SELECT` privilege) has the effect of implicitly denying that privilege on all objects in that schema. Denying a specific privilege on the catalog implicitly denies that privilege on all schemas in the catalog.

> [!note]
> This statement applies only to the `hive_metastore` catalog and its objects. If you're looking for ABAC DENY policies in Unity Catalog, see [ABAC DENY policies (Beta)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/deny-policies).

> [!important]
> To undo a `DENY` you **`REVOKE`** the same privilege from the principal.

## Syntax

```
DENY privilege_types ON securable_object TO principal

privilege_types
   { ALL PRIVLEGES |
     privilege_type [, ...] }
```

## Parameters

- **privilege\_types**
	This identifies one or more privileges the `principal` is denied.
	- **`ALL PRIVILEGES`**
		Deny all privileges applicable to the `securable_object`.
	- **[privilege\_type](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#privilege-types)**
		A specific privilege to deny the `principal` on this `securable_object`
- **[securable\_object](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-privileges#securable-objects)**
	The object on which the privileges are denied to the principal.
- **[principal](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-principal)**
	The user or group whose privileges are denied.

## Example

```sql
-- Deny Alf the right to query `t`.
> DENY SELECT ON TABLE t TO `alf@melmak.et`;

-- Undo the `DENY`.
> REVOKE SELECT ON TABLE t FROM `alf@melmak.et`;
```

## Related

- [GRANT](https://docs.databricks.com/aws/en/sql/language-manual/security-grant)
- [REPAIR PRIVILEGES](https://docs.databricks.com/aws/en/sql/language-manual/security-msck)
- [REVOKE](https://docs.databricks.com/aws/en/sql/language-manual/security-revoke)
- [SHOW GRANTS](https://docs.databricks.com/aws/en/sql/language-manual/security-show-grant)
