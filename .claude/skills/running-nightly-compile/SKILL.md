---
name: running-nightly-compile
description: Runs the unattended nightly maintenance of the research_space vault: compile pending bronze, archive superseded versions, compact silver, audit, verify, apply only the safe fixes, rewrite gold-dashboard.md and write the nightly report in reports/. Use when the scheduled task kb-nightly-compile runs or the user says nightly.
---

# Running the nightly compile

This run has no human in the loop. Do not ask questions. Step numbers below (1, 1b, 1c, 1d, 2, 3, 3b, 4) are the ones the scheduled task refers to, so keep them.

Limits:
- Apply only the safe fixes listed under "Nightly safe fixes (C17)" in `CLAUDE.md`. Report everything else.
- Never edit or delete bronze. Moving superseded versions (step 1b) is the only allowed change.
- Never touch `raw/` or `*_bk/`. Never delete a gold or serving page.

## Workflow

```
Nightly progress:
- [ ] 1.  Compile every pending bronze file (latest version only)
- [ ] 1b. Archive superseded versions
- [ ] 1c. Compact silver
- [ ] 1d. Rewrite queue (at most 2 articles)
- [ ] 2.  Audit, verify, apply the safe fixes, rerun the audit
- [ ] 3.  Report everything else without fixing it
- [ ] 3b. Rewrite gold-dashboard.md
- [ ] 4.  Write reports/nightly-<YYYY-MM-DD>.md
```

1. Run **compile** (skill `compiling-knowledge-base`) for every pending bronze file: `kb_compile.py pending` lists them and
   `kb_compile.py silver` compiles only the **latest** version of each document (C3). EMPTY bronze is never
   compiled — list it as an open issue.
1b. **Cleanup — update latest:** `kb_compile.py supersede --apply` moves older versions to
   `bronze/_superseded/<doc_id>/` (only after the latest has silver) and records them in the compact
   `superseded:` list. Then make sure the gold articles are compiled from the latest version
   (`kb_compile.py changed`).
1c. **Compact silver:** rewrite any old-style `## Phiên bản bronze cũ` (one YAML block per file, or prose)
   into the single compact `superseded:` list. Keep every path + `bronze_sha1`; drop nothing.
1d. **Rewrite queue (FoDE):** if `tools/rewrite/fode_queue.md` still has `pending` rows, rewrite at most **2**
   articles per run (top of the table first) following `tools/rewrite/fode_brief.md` (diễn giải đủ ý, ratio 0,9–1,3,
   headings and Liên kết / Liên quan / Nguồn unchanged, `verify_gold` pass). Mark each row `done <date>` with the new
   ratio, or restore the backup and mark `blocked <date>` after 2 failed fix attempts. List the articles rewritten (and
   any blocked, as open issues) in the report. Skip this step when no `pending` row is left.

2. **Audit, verify, safe fixes.** Run `kb_audit.py --baseline tools/kb_baseline.json` and `verify_gold.py`. Apply only the safe fixes in `CLAUDE.md`, rerun the audit, and confirm the fixed counts dropped. Duplicated gold content is reported only. New violations and articles that fail `verify_gold` become open issues.
3. **Everything else** (sections claimed by two articles, unmatched links, bad relation names, re-cutting articles, anything that needs judgment) is reported, not fixed.

3b. **Gold dashboard.** Always rewrite `gold-dashboard.md` at the vault root, even when nothing was compiled. Rules: [gold-dashboard.md](gold-dashboard.md).

4. Write `reports/nightly-<YYYY-MM-DD>.md`: files compiled, topics created, fixes applied (file + what),
   files moved to `bronze/_superseded/` (from → to), silver files compacted, duplicated gold content found,
   `kb_audit` new violations and baseline size per rule, `verify_gold` fail count (link to its report),
   gold dashboard counts (shown / left out), open issues for the user. Never edit or delete bronze (moving superseded versions as in 1b is the only
   allowed change), `raw/`, `*_bk/`. Never delete gold/serving pages.

## References

- [gold-dashboard.md](gold-dashboard.md): what the dashboard shows and excludes, its style and visuals.
- `compiling-knowledge-base`: the compile steps that step 1 runs.
- `auditing-knowledge-base`: how to read the audit output in step 2.
