---
title: "is_account_group_member function"
source: "https://docs.databricks.com/aws/en/sql/language-manual/functions/is_account_group_member"
author:
published: 2026-11-19
created: 2026-11-30
description: "Learn the syntax of the is\\_account\\_group\\_member function of the SQL language in Databricks SQL and Databricks Runtime."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
**Applies to:** **check marked yes** Databricks SQL **check marked yes** Databricks Runtime **check marked yes** Unity Catalog only

Returns true if the [session (connected) user](https://docs.databricks.com/aws/en/sql/language-manual/functions/session_user) is a direct or indirect member of the specified group at the account level.

## Syntax

```
is_account_group_member(group)
```

## Arguments

- `group`: A `STRING` expression specifying a group.

## Returns

A `BOOLEAN`.

## Examples

```sql
> SELECT is_account_group_member('admins');
 false

> SELECT is_account_group_member('dev');
 true
```

## Related functions

- [`current_user` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/current_user)
- [`session_user` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/session_user)
- [`user_identity_attribute_values` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/user_identity_attribute_values)
