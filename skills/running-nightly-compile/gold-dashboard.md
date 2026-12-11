# Gold dashboard (nightly step 3b)

Reference for `running-nightly-compile`. Rules for rewriting `gold-dashboard.md` at the vault root.

**Gold dashboard (giới thiệu kiến thức):** always rewrite `gold-dashboard.md` at the vault root (even when
nothing was compiled). It introduces what the gold layer knows, written like a magazine feature, and shows
**only learning / research knowledge**:
- **Include** articles whose subject is general knowledge for learning or research: theory, books, talks,
  interviews, public articles, tools and techniques explained in general (e.g. data-engineering-fundamentals,
  knowledge-graphs, the general SDD / agent articles in ai-coding-agents, investing-basics).
- **Exclude** internal working knowledge: articles whose sources are `drd` / `brd` / `design` in silver, the
  whole `drd-fpt-retail` and `databricks-job-migration` topics, and any article about one internal ticket,
  feature, repo or pipeline (ticket ids such as GORIC-/NSC-, internal repos, feature folders, UAT runs,
  drafts for an internal codebase). When unsure, exclude.
- **Style**: Vietnamese, journalistic, easy and engaging — a short lead for the whole vault, then one section
  per theme with a hook sentence and 2–4 highlighted articles, each with a 1–2 sentence teaser saying what
  the reader will learn and why it matters, linked as `[[gold/<topic>/<article>|title]]`. Add a short
  "Mới cập nhật" block for included articles whose `updated` is within the last 7 days. Front matter:
  `generated: <YYYY-MM-DD HH:MM>`. Keep the page readable in about 5 minutes.
- **Visuals** (the page must look lively, like a magazine): start with `![[assets/gold-dashboard/hero.svg]]`;
  put the theme banner `![[assets/gold-dashboard/<topic-slug>.svg]]` above each theme section (the Databricks
  governance / DataOps theme uses `data-governance-dataops.svg`; a topic with no banner uses `fallback.svg`
  and is listed in the report as "needs a banner"); one emoji in each section heading; a Mermaid `mindmap`
  of shown themes → a few highlighted subjects (node text in plain words, no `;`, no internal names);
  the hook as a `[!question]` callout, each highlighted article as a `[!tip]` callout (`[!example]` for
  talks / case stories, `[!warning]` for a sobering finding), caveats as a `[!note]` callout, "Mới cập
  nhật" as a `[!success]` callout; `---` between sections. Never edit or delete files in
  `assets/gold-dashboard/`.
- **Never** include code, SQL, syntax, table/column names, ticket ids, step-by-step procedures or long
  number lists; give the idea, not the detail. Write only what gold articles state (grounding rule); no
  invented claims or hype.
- End with one line: how many articles are shown and how many internal articles are left out (no titles).
- `tools/gold_dashboard.py` and `gold-reading-log.md` are no longer run or updated by nightly; leave both as
  they are (never delete them).
