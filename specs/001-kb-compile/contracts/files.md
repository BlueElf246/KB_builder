# Contract: file do máy ghi

## `silver/_state/<doc_id>.json`

Xem [data-model.md](../data-model.md#statefile-silver_statedoc_idjson). Ràng buộc:
- Chỉ `kb_compile silver|state --apply` ghi. `bronze_sha1` phải bằng `bronze_sha1` trong silver cùng doc_id.
- `parser_version` khác `kblib.parse.PARSER_VERSION` → `changed` báo "cần `state --init` lại", không tự so lệch.

## `tools/kb_baseline.json`

```json
{
  "version": 1,
  "created": "YYYY-MM-DD",
  "updated": "YYYY-MM-DD",
  "keys": {
    "C6":  ["C6|silver/drd-fpt-retail/NSC-4653.md|tail"],
    "C18": ["C18|gold/databricks-docs/dbx-copy-into.md"]
  }
}
```

- Khoá không chứa số dòng, để sửa chỗ khác trong file không làm khoá đổi.
- Số khoá mỗi luật chỉ được giảm (FR-013).

## `reports/verify-gold-<YYYY-MM-DD>.md`

```markdown
---
run: verify-gold
date: YYYY-MM-DD
articles: <n>
fail: <n>
---

# Verify gold — YYYY-MM-DD

| Bài | Thiếu | Có thể bịa | Mô tả lệch | Heading có liên kết |
| --- | --- | --- | --- | --- |
| data-engineering-fundamentals/queries | 37 | 0 | 0 | 14/20 |

## data-engineering-fundamentals/queries — KHÔNG ĐẠT

| Section | Loại | Giá trị |
| --- | --- | --- |
| fundamentals-of-data-engineering#s412 | number | 1,000,000 |
```

Báo cáo chỉ mang tính bằng chứng; nightly đọc nó và đưa phần không đạt vào "Open issues".
