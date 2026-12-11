# research_space: knowledge base rules

This file holds what you need in almost every session. Task workflows live in skills under `skills/`; open the matching skill before you start the task (see "Which skill to use").

This is an LLM-maintained knowledge base and you are the librarian. Data moves through four layers,
each one built only from the layer before it:

```
bronze/   raw .md exactly as clipped            (user drops files here; never edited)
   │  classify + split into sections + describe each section
silver/   one index file per document           (topic, doc type, section index with descriptions)
   │  write topic articles that cover every section in full
gold/     the wiki: topics -> articles           (what people read; sections linked inside articles)
   │  answer questions by combining several articles, possibly across topics
serving/  saved answer pages                     (one page per question, citing gold headings)
```

The user rarely edits silver/, gold/ or serving/ by hand. Old layout is kept read-only in `raw_bk/`,
`wiki_bk/`, `output_bk/` until migration is done; do not write to them.

## Hard rules

- **Bronze is immutable (C1).** Never edit, rename or delete a bronze file. The only allowed change is moving a superseded version to `bronze/_superseded/<doc_id>/`, which `kb_supersede` does.
- Never write to `raw/`, `raw_bk/`, `wiki_bk/` or `output_bk/`. Never delete a gold or serving page.
- Do not write to the vault silently. Confirm with the user before you save a serving page or add notes, unless the user asked for a compile.
- The constitution `.specify/memory/constitution.md` (C1–C19) outranks this file. When the two disagree, fix both in the same change. Tool design and specs: `specs/001-kb-compile/`.
- Run scripts from the vault root with `python -I`. Tools preview by default and write only with `--apply` / `apply=true`.

## How to behave

1. **Think before you change.** Read the work list first (`kb_pending`, audit output). State your assumptions. In an interactive session, ask when a topic or scope is ambiguous. An unattended run never asks.
2. **Smallest change that works.** One home article per section. Add a topic, article or serving page only when the task needs it or the user asks.
3. **Surgical edits.** Touch only the files the task needs. Edit an article in place. Do not reformat or "improve" other files.
4. **Verify and report.** Run `kb_audit` on the files you touched and `verify_gold` on every article you edited. Say what you verified and what you did not.

## Ids used in every layer

- **doc_id**: the ticket / key when the document has one (`GORIC-3378`), otherwise a kebab-case slug of the
  bronze file name (`practical-graphrag-neo4j`). Stable once given.
- **section id**: `s<N>`, N = order of the heading in the file (s1 = first heading); `s0` = text before the
  first heading (only when it has text); a document without headings is one section `s0`. The only parser is
  `tools/kblib/parse.py` (constitution C5) — never split sections by hand or with another script.
  Full reference to a section: `<doc_id>#s<N>`.

## Values that tools read from this file

`kb_audit` (rule C7) reads the allowed silver `doc_type` values from the line below. Keep it exactly in this shape (one `doc_type:` line with a `#` comment that lists the values separated by `|`). The full silver format is in `skills/compiling-knowledge-base/bronze-silver-format.md`.

```
doc_type: drd            # drd | brd | design | article | transcript | paper | repo | book | news | note
```

## Answering questions

**Grounding rule (strict): every answer is built only from gold data. No inference, no invention.**
- Every fact, number, table/column name, rule, step, relationship and example in the answer must be stated
  in a gold heading (or its `^[doc_id#sN]` source in silver/bronze). If it is not written there, it does not
  go in the answer.
- Do not infer what the source does not say: no guessing which table/dim is joined at which step, what a
  status code means, why a rule exists, or how two documents relate, even if it looks obvious.
- Do not fill gaps from general knowledge, memory or the web. General terms may be explained in plain
  words (e.g. what a percentile is) only to make a gold fact readable, never to add a new fact.
- When gold is silent or ambiguous, say so explicitly in the answer (the Vietnamese phrase
  "Gold không ghi ..." means "gold does not state ...") and name the bronze material that would cover it,
  instead of filling the gap.
- Diagrams follow the same rule: draw only nodes and edges that gold states.

**Before answering any question, open skill `answering-from-gold` and follow its workflow.** Read the serving
layer first (`serving/_index.md`); go to gold only when serving has no fresh answer. Workflow, `kb_retrieve` and
serving pages: skill `answering-from-gold`.

## Tools

When the session has the `kb-tools` MCP server (`tools/kb_mcp.py`), run the deterministic steps through its
tools instead of the shell: each tool runs the right script at the vault root and returns the full
`exit_code` / `stdout` / `stderr`, independent of the terminal. Use the shell commands in the "Replaces"
column below only when the session has no `kb-tools`.

| Tool | Replaces | Writes files |
| --- | --- | --- |
| `kb_pending` | `kb_compile.py pending` | no |
| `kb_silver(files, topic, apply)` | `kb_compile.py silver <bronze> --topic <slug> [--apply]` | when `apply=true` |
| `kb_supersede(apply)` | `kb_compile.py supersede [--apply]` | when `apply=true` |
| `kb_state_init(apply)` | `kb_compile.py state --init [--apply]` | when `apply=true` |
| `kb_changed` | `kb_compile.py changed` | no |
| `kb_bookkeep(apply)` | `kb_compile.py bookkeep [--apply]` | when `apply=true` |
| `kb_audit(as_json, changed)` | `kb_audit.py --baseline tools/kb_baseline.json [--json] [--changed ...]` | no |
| `kb_verify(article, topic, as_json)` | `verify_gold.py [--article topic/slug] [--topic t] [--json]` | report `reports/verify-gold-<date>.md` |
| `kb_clip(urls, out, tags, dry_run, new_version, strict, no_images)` | `node tools/clipper/clip.mjs ...` | when `dry_run=false` |
| `kb_clip_check(target)` | `npm run check -- <folder>` (clipper tier 2) | no |
| `kb_graph_build(apply)` | `kb_graph.py build [--apply]` | when `apply=true` (only `tools/_cache/kbgraph/kbgraph.db`) |
| `kb_retrieve(question, kind, seeds, depth, limit, include_hubs, max_chars, strategy, auto, organize)` | `kb_graph.py query --json` | no |
| `kb_graph_eval(page, as_json, set)` | `kb_graph.py eval [--page] [--set serving\|fixture\|all] [--json]` | report `reports/kbgraph-eval-<date>.md` unless `as_json=true` |

- A tool with `apply` / `dry_run` only prints a plan by default: run the preview, read the result, then call
  it again with `apply=true` / `dry_run=false`.

Rules and limits for these tools: `skills/compiling-knowledge-base/kb-tools-notes.md`.

## Which skill to use

| The user says or asks | Skill |
| --- | --- |
| compile, ingest, silver, add or update a document, re-cut or fix an article | `compiling-knowledge-base` |
| a question the vault may cover, "refresh serving", save an answer | `answering-from-gold` |
| audit, lint, verify gold, baseline | `auditing-knowledge-base` |
| nightly (the scheduled task `kb-nightly-compile`) | `running-nightly-compile` |
| clip a URL, crawl a docs site, add web pages | `ingesting-web-sources` |
| dev: add or change a transform, write a transform notebook in the `poc` repo, "DE" | `building-databricks-transforms` |
| tester: write test cases, test a table, test GORIC-xxxx / LCR25-xxxx | `writing-data-test-cases` |
| dev một tính năng mới, feature mới, làm chức năng, setup SDD / Spec Kit / constitution cho repo | `dev-tinh-nang-moi` |

Open `skills/<name>/SKILL.md` and follow it. `.claude/skills/<name>` is a junction to the same folder, so
Claude Code finds the skills there. If your session does not load skills by itself (for example Kiro, or a
session started outside this folder), read the file directly.

## Codebase dev & test (outside the vault)

Two repos used often; they are **not part of the vault** (read/write only when the task requires it):

| Repo | Path | Role | Skill |
| --- | --- | --- | --- |
| `poc` | `C:\Users\DatLM11\Documents\poc` | Dev codebase: Databricks notebooks under `transform/` (gold / platinum / silver), `config/`, `resources/jobs/`, `unit_test/`, `schema_manager/` | `building-databricks-transforms` |
| `data-testing-datdev` | `C:\Users\DatLM11\Documents\testing_framwork\data-testing-datdev` | Test codebase: test notebooks under `notebooks/datlm11/<ticket>/<layer>/<schema.table>/`, reference sample `GORIC-2279` | `writing-data-test-cases` |

- When a task touches both, work in this order: dev in `poc` → comparison test in `data-testing-datdev`
  (the test rebuilds the logic and compares it with the real UAT table; it **never modifies the target data**).
- Do not `git commit` / `push` in either repo unless the user asks. Anything that touches Jira
  (`upload_testcases`, `transition_tickets`) or writes a prod table needs explicit confirmation first.
- Detailed conventions: `skills/building-databricks-transforms/poc-conventions.md` (dev repo)
  and `skills/writing-data-test-cases/test-notebook-format.md` (test repo).

## Nightly safe fixes (C17)

During the nightly run, after the audit and verify, apply only these fixes automatically. The full run is in skill `running-nightly-compile`.

`kb_compile.py bookkeep --apply` (missing rows in `_index.md` / `_master-index.md`; empty `gold` cell when
exactly one article lists that section in `sources`); add a gold topic folder missing from `_topics.md`;
fix a `[[link]]` / `^[...]` citation whose target was renamed and has exactly one unambiguous match;
refresh stale serving pages; `kb_audit --update-baseline` only to drop keys of violations that are fixed.
Duplicated gold content is **reported only** (see audit). New violations (`kb_audit` exit code 1) and
articles that fail `verify_gold` are reported as open issues.

Everything else (sections claimed by two articles, unmatched links, bad relation names, re-cutting
articles, anything needing judgment) is **reported, not fixed**.
