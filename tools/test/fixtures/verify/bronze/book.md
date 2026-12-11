---
title: "Book"
source: "https://example.com/book"
---
# Chapter 1

The pipeline ingests 3,000 rows per batch into `stg_orders`, then the `load_fact` job writes to fact_orders.

| Column | Meaning |
| --- | --- |
| order_id | key |
| amount | value in VND |

```sql
SELECT order_id, amount
FROM stg_orders
WHERE amount > 0
```

```python
print("dedupe")
```

```bash
make deploy
```

# About the Authors

Joe Reis and Matt Housley are data engineers.

# Colophon

The animal on the cover is a sockeye salmon. The font is Guardian Sans.
