---
topic: t
sources: [book#s1]
updated: 2026-12-02
---

# Bài a

Tóm tắt.

## Chương 1   ^[book#s1]

Pipeline nạp 3.000 dòng mỗi batch vào `stg_orders`, rồi job `load_fact` ghi vào fact_orders. Mỗi batch mất 45 phút.

| Cột | Nghĩa |
| --- | --- |
| order_id | khoá |
| amount | giá trị VND |

```sql
SELECT order_id, amount
FROM stg_orders
WHERE amount > 0
```

```python
print("dedupe")
```

## Ghi chú

Không có nguồn.

## Liên kết
- [[#Ghi chú]] **DETAILS** → [[#Chương 1]] — ghi chú cho chương 1

## Liên quan
- [[b]] — bài khác 2026
