# US0 — Baseline trước khi sửa (T001)

Ngày: 2026-12-11. Máy Windows, `uv run --no-project --with-requirements tools/requirements-kbgraph.txt`,
model MiniLM, DB `tools/_cache/kbgraph/kbgraph.db` dựng 2026-12-11T09:11:49 (schema v3, 270 bài,
3.355 section, 1.637 cạnh section, 992 cạnh bài↔bài, 1 hub, 0 cạnh bị bỏ, 0 bài stale).

## Lệnh

```powershell
python -I -X utf8 tools/kb_graph.py eval --strategy global  --limit 50 --json > checks/baseline-global.json
python -I -X utf8 tools/kb_graph.py eval --strategy default --limit 50 --json > checks/baseline-default.json
```

## Kết quả (34 trang serving, `limit` 50)

| strategy | recall TB | recall chuẩn hoá TB | recall bài TB | bài tune | bài holdout | trang <30% (chuẩn hoá / bài) |
| --- | --- | --- | --- | --- | --- | --- |
| `global` | 55,8% | 56,0% | **86,0%** | **82,4%** | **89,7%** | 9 / 3 |
| `default` | 56,4% | 56,6% | 83,7% | 79,7% | 87,8% | 8 / 4 |

Miss `global`: `no_entry_point` 4, `seed_cap` 64, `beyond_depth` 172, `ranked_below_limit` 94 (334).
Miss `default`: 4 / 75 / 209 / 44 (332).

Khớp với `reports/kbgraph-eval-2026-12-11.md` (global) và `specs/005-structure-aware-retrieval/checks/us1-structure.md`.
Chênh 0,1–0,2 điểm do nhiễu làm tròn/corpus.

## Cổng cần giữ

- US1/US2/US3: recall bài `global` ≥ 82,4 / 89,7; `default` ≥ 79,7 / 87,8.
- Hash JSON: `checks/baseline-global.json`, `checks/baseline-default.json`.

## Lưu ý

- PowerShell `>` ghi UTF-16; đọc JSON phải `encoding='utf-16'`. Các lần sau dùng `--json` ghi qua Python
  hoặc chuyển encoding.
