---
name: auditing-knowledge-base
description: Runs the read-only audit and verification of the research_space vault (kb_audit, verify_gold, baseline) and reports findings without silently fixing them. Use when the user says audit, lint, check the vault, verify gold, or baseline, or asks why kb_audit or verify_gold failed.
---

# Auditing the knowledge base

The audit is mechanical and read-only. The rules below say what it checks and what you report.

## Workflow

Copy this checklist and tick each item as you finish it:

```
Audit progress:
- [ ] 1. Run kb_audit (full vault, or changed=[files] after an edit). Exit code 1 means new violations.
- [ ] 2. Read the findings by rule. Separate new violations from baseline entries.
- [ ] 3. Run kb_verify on the articles you changed (tier 3: missing, maybe invented, description drift)
- [ ] 4. Report what you found. Fix only what the user asked you to fix, or what a compile step needs.
- [ ] 5. After fixing, rerun the same check and confirm the count dropped
```

## Rules

- **Baseline** (`tools/kb_baseline.json`): vi phạm cũ đã biết. Chỉ chạy `kb_audit --update-baseline` sau khi đã
  **sửa** vi phạm (công cụ từ chối nếu có vi phạm mới); không bao giờ thêm khoá bằng tay.
- **"audit" / "lint"**: start with `python -I tools/kb_audit.py` (add `--json` for machine use). The script
  is read-only and runs every mechanical check below in under a second; trust its counts instead of
  re-reading files to look for the same problems. Read files only to confirm or fix what it reports. It
  does **not** judge duplicated gold content: it only lists the gold articles changed since the previous
  nightly report and identical long table/code lines shared by two articles. The duplicated-content
  check reads only those articles (and the articles they share lines with). Report (do not silently fix) —
  bronze files without silver; silver sections with an empty `gold` cell; sections claimed by two articles;
  articles whose `sources` point to missing sections; broken `[[links]]` and `^[...]` citations; relation
  names outside the vocabulary; `## Liên kết` lines that point outside their own article; gold topic folders missing from `_topics.md` (topics without a gold
  folder are fine: they simply have no article yet);
  stale serving pages; serving pages whose `## Dựa trên` links point to missing headings;
  bronze files that are older versions of a document but still outside `bronze/_superseded/`;
  silver files whose old versions are not yet in the compact `superseded:` list;
  **duplicated content between gold articles** (the same rule, table, column list or code covered in full
  in two articles instead of one home + a reference) — report the two article headings and the shared
  content; never merge or cut articles automatically.

## Reading the results

- `kb_audit` exit code 1 means violations that are not in `tools/kb_baseline.json`. The baseline only shrinks.
- `kb_verify` fails an article on **missing** content or **maybe invented** content. **Description drift** and the share of linked headings are measures, not failures.
- Duplicated gold content is judgment work. Read only the changed articles and the pairs the audit lists, and report real duplication with both article headings. Never merge or cut articles on your own.

## Related skills

- `compiling-knowledge-base`: the fix loop for silver and gold problems.
- `running-nightly-compile`: the unattended run that applies only the safe fixes.
