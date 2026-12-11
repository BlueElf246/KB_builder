# Current `kblib` retrieval vs the GraphRAG retriever framework

Scope: read-only mapping of the retrieval implementation in `tools/kblib/` + `tools/kb_graph.py` + `tools/kb_mcp.py`, measured against the 5-component GraphRAG framework (query processor / retriever / organizer / generator / data source) and the retriever families in `serving/graphrag-retrievers-khi-nao-dung.md`. Every code claim cites `file:line`; every number cites a report or check file. Where I infer something the source does not state, it is under **Inferences**. Nothing in the vault was modified.

Convention: `retrieve.py:389-416` = `tools/kblib/retrieve.py` lines 389-416. Report names are `reports/<name>.md`.

---

## KQ1 — What exactly happens from question to hits?

### Takeaway
`kblib` is a deterministic hybrid retriever: keyword (FTS5/BM25) + vector (cosine) candidate pools are fused with RRF into up to 5 seed sections, expanded by BFS over the gold link graph to depth 2, ranked by a PPR+RRF blend, then the top `limit` headings are returned with verbatim gold text and a path. There is no query processor beyond diacritic-insensitive tokenisation, no LLM anywhere, and no entity extraction.

### Cited Findings — stage by stage

**Call surfaces (all funnel into `retrieve.retrieve`).**
- CLI `kb_graph.py query` → `cmd_query` → `retrieve.retrieve` (`kb_graph.py:173-211`, call at `182-184`).
- MCP `kb_retrieve` → `retrieve.retrieve` in-process (`kb_mcp.py:246-281`, call at `271-273`); params validated by `validate_retrieve_args` (`kb_mcp.py:224-236`).
- Test app API `api_retrieve` → `retrieve.retrieve` (`kbgraph_app_api.py:49-69`).
- Signature/defaults: `retrieve(con, vault, question, *, embedder, kind=None, seeds=5, depth=2, limit=25, include_hubs=False, max_chars=4000, strategy="default", params=None, index=None, trace=False)` (`retrieve.py:370-373`).
- `validate_params` enforces `KINDS`, `STRATEGIES`, `LIMITS`, `PARAM_RANGES` (`retrieve.py:140-162`; constants `19-59`).

**Stage 0 — index load (offline build is separate).**
- `Index.__init__` loads `built_at`, the graph, and all vectors for the model; unit-normalises vectors; builds a numpy matrix if numpy is present (`retrieve.py:109-121`). `Index.is_current` compares `built_at` (`123-124`).
- `_validate_vectors` raises `StoreError` if the DB has no vectors for the model, if dims differ, or if any section lacks a vector (`retrieve.py:267-275`).
- The graph itself is built offline by `graph.build` (`graph.py:212-325`) from gold `## Liên kết` (typed section edges) and `## Liên quan` (article edges), plus `embed_text` (`graph.py:196-209`) and `store.save_graph` (`store.py:147-179`). Build never calls the network; only `embed.download_model` does (`embed.py:100-107`; `kblib-api.md:3-4`).

**Stage 1 — query text processing (the only "query processing" in kblib).**
- `textindex.fts_query(question)` normalises (`normalize`, `textindex.py:15-23`: lower-case, NFD strip, `đ`→`d`, non-alnum→space), dedupes tokens, quotes each, joins with `OR`, caps at 64 tokens (`textindex.py:30-42`).
- `kind` is **not inferred**: it is a caller argument mapped to a relation allow-list by `KIND_RELS` (`retrieve.py:19-26`), used only to filter section edges (`retrieve.py:419`). The answering skill tells the Claude session to pick it by hand (`skills/answering-from-gold/SKILL.md:21-23`).
- No entity extraction, no relation extraction from the question, no rewrite/expansion, no HyDE (grep for `hypothetical|HyDE|rewrite|entity` in `tools/*.py` returns nothing).

**Stage 2 — two candidate pools.**
- Keyword: `store.fts_search` runs FTS5 `bm25(fts, w_heading, w_desc, w_title)` over `fts` (columns `heading`, `description`, `article_title`), `LIMIT 50` (`store.py:247-255`; `DDL_FTS` at `store.py:24`). Filter `s >= min_fts` (`retrieve.py:390-392`).
- Vector: embed the question with `kind="query"` (`retrieve.py:393`), score all sections with `Index.cosines` (`retrieve.py:126-132`; numpy or pure Python), take top `COS_POOL=50` with `cos >= min_cos` (`retrieve.py:394-396`; pools at `55-56`).
- If both pools are empty → `status="no_entry_point"` and a note, no hits (`retrieve.py:397-401`).

**Stage 3 — seed selection (fusion + cap).**
- `seeds_rrf` fuses the two ranked lists: `score = Σ 1/(k + rank)` with `k = rrf_k = 60`, tie-break by id (`retrieve.py:165-173`; call `402`).
- Walk the fused list, cap each article at `max_seeds_per_article = 3`, stop at `seeds = 5` (`retrieve.py:406-416`).
- `res.seeds` records `{section, fts_rank, cos, rrf}` (`retrieve.py:416`).

**Stage 4 — graph traversal (BFS to `depth`).**
- `dist` starts at the seeds; for `d in range(depth)` (default 2) it expands section neighbours (optionally filtered by `KIND_RELS[kind]`) and article neighbours (`retrieve.py:418-452`).
- Hub article edges are skipped unless `include_hubs` (`retrieve.py:436-439`; `graph.neighbors` `graph.py:107-117`); skipped hubs are reported in `res.notes` (`retrieve.py:450-452`).
- When a new article is reached, at most `neighbor_sections = 3` of its sections are added, ordered by cosine (`retrieve.py:440-448`).
- `parent` map stores the first step that reached each node, later replayed as the path (`retrieve.py:424-433`, `_path` `510-515`, `_step` `506-507`).

**Stage 5 — Personalized PageRank on the visited subgraph.**
- Build an undirected weighted adjacency over the visited set: section↔section `w_section_edge=1.0`, section↔its article `w_has_section=0.3`, article↔article `w_article_edge=0.5` (`retrieve.py:454-474`).
- `ppr(adj, start={seed: rrf}, restart=0.5, iters=20)` power-iterates; dangling nodes keep their mass (`retrieve.py:176-197`; call `475`).

**Stage 6 — final blend and cut.**
- `score = blend_ppr * PPR/pmax + (1 - blend_ppr) * RRF/rmax`, with `blend_ppr = 0.3` (so 0.3·PPR + 0.7·RRF), sort desc, take `limit` (default 25) (`retrieve.py:477-484`).

**Stage 7 — text extraction and Hit assembly.**
- `section_text` reads the gold file, from the heading line to just before the next heading of equal/higher level (children included), capped at `max_chars=4000` with a `truncated` flag and full length (`retrieve.py:214-234`).
- Each `Hit` carries `section/article/topic/heading/updated/score/rrf/ppr/is_seed/path/cites/text/truncated/text_chars/parent` (`retrieve.py:62-78`, assembly `492-502`). `parent` is the in-article ancestor section id+title, `{}` at top level (`retrieve.py:309-315`, `497`).
- `trace=True` adds `pool`, `visited`, `seeds`, and `reach` (a depth-10 reachability map) used only by `eval` (`retrieve.py:486-488`; `reach` `237-264`).

**Stage 8 — `global` branch (strategy = "global").**
- `_retrieve_global` first calls `retrieve` with `strategy="default"` and `depth=max(depth,3)`, copies status/seeds/notes/stale/trace, then supplements with article summaries (`retrieve.py:318-367`; dispatch `384-387`). Details in KQ6.

### Inferences
- The pipeline is essentially HippoRAG-style "vector/keyword seeds → graph propagation": the design doc cites HippoRAG and a hybrid GraphRAG pattern as the rationale (`research.md:120-125`).
- The only query-side intelligence is diacritic folding; everything else (kind, strategy) is supplied by the calling LLM session, so the "query processor" component lives outside `kblib` (in the Claude session following `answering-from-gold`).
- `no_entry_point` is overloaded: `retrieve` returns it only when both pools are empty (`retrieve.py:397-401`), but `evaluate.classify_miss` also labels any missing heading that is neither visited nor in the pool nor reachable as `no_entry_point` (`evaluate.py:78-91`), so the eval cause mixes "no seed at all" with "gold has no path to this heading".

### Gaps
- No stage-by-stage latency breakdown in the reports for the current code; only aggregate query times (SC-002: model load 2.58 s, in-process query 0.23–0.28 s; `spec.md:182`).
- The reports do not state which `strategy` produced `reports/kbgraph-eval-2026-12-11.md`; the strategy attribution is inferred from matching numbers (see KQ3).

---

## KQ2 — Parameters, defaults, and what tuning changed

### Takeaway
All ranking constants live in `DEFAULTS` and are overridable via `params`/`--param` (`retrieve.py:30-54`). Tuning kept exactly two ranking changes (`max_seeds_per_article` 2→3, `blend_ppr` 0.7→0.3), one embedding change (body lead 500 chars), one `limit` change (15→25), and added `global_top=10`; `traverse`, `rerank`, and the US1 code-column feature were all removed.

### Cited Findings

**Ranking constants (`retrieve.py:30-46`), with ranges (`47-54`) and tuning history (`reports/kbgraph-tuning-2026-12-08.md`).**

| parameter | default | range | tuning evidence |
| --- | --- | --- | --- |
| `fts_w_heading` | 3.0 | 0–100 | tried 1.5 / 6.0 → no gain (tuning 12-08 #33-34) |
| `fts_w_desc` | 1.5 | 0–100 | tried 0.75 / 3.0 → 41.3 / 40.4 ( #35-36) |
| `fts_w_title` | 1.0 | 0–100 | not varied in the report |
| `min_fts` | 0.01 | 0–1000 | tried 1/3/6 → no change ( #28-30) |
| `rrf_k` | 60 | 1–1000 | tried 20 / 120 → 41.3 both ( #31-32) |
| `min_cos` | 0.30 | −1–1 | 0.4→40.6, 0.5→35.5, 0.2→41.8 ( #25-27) |
| `max_seeds_per_article` | 3 | 1–20 | **2→3 kept** (40.9 vs 39.4); 5→38.6, 1→35.8 ( #10-12) |
| `neighbor_sections` | 3 | 0–10 | 5/8/10/1 all reverted ( #1-4, #38-41) |
| `ppr_restart` | 0.5 | 0.01–0.99 | 0.3 / 0.7 → no gain ( #16-17) |
| `ppr_iters` | 20 | 1–200 | not varied in the report |
| `w_section_edge` | 1.0 | 0–100 | 0.5 / 2.0 → no gain ( #23-24) |
| `w_article_edge` | 0.5 | 0–100 | 0.25 / 1.0 / 2.0 → no gain ( #18-20) |
| `w_has_section` | 0.3 | 0–100 | 0.1 / 1.0 → no gain ( #21-22) |
| `blend_ppr` | 0.3 | 0–1 | **0.7→0.3 kept** (41.8); 0.5→41.3, 0.85→41.8 ( #13-15) |
| `global_top` | 10 | 0–50 | introduced with `global` (`retrieve.py:45`; `tasks.md:124`) |

**Query-level knobs** (`retrieve.py:57`, `kb_graph.py:309-323`, `kb_mcp.py:247-248`): `seeds` 5 (1–20), `depth` 2 (0–4), `limit` 25 (1–50), `max_chars` 4000 (200–20000), `include_hubs` False, `kind` None, `strategy` `default`.
- `limit` default was raised 15→25 by user decision on 2026-12-09 (`reports/kbgraph-tuning-2026-12-09.md:125-132`; `tasks.md:128`). `data-model.md:102` still says 15 (stale doc).
- Build-time knobs: `hub_degree` 40 (`graph.py:18`), `BODY_CHARS = BODY_STORE = 500` (`graph.py:21-22`).

**What tuning changed and why.**
- 2026-12-08 round: 54 attempts, 14 tune pages, `limit` 15 (`reports/kbgraph-tuning-2026-12-08.md`). Kept only `max_seeds_per_article` 2→3 and `blend_ppr` 0.7→0.3; tune recall 39.4%→41.8% (`:5`, `:18-25`). Main finding: widening only moves misses from `beyond_depth` to `ranked_below_limit` — the bottleneck is ranking, not traversal (`research.md:131-132`).
- 2026-12-09 T034: add body lead to `embed_text`; `BODY_CHARS=500` → tune 31.6%→34.5%, holdout 38.3%→41.2% (`reports/kbgraph-tuning-2026-12-09.md:21-28`). Three pages dropped exactly 12.5 points, violating the "keep" rule, so it needed user approval (`:30-33`).
- 2026-12-09 T035: mpnet (768d, 1.07 GB, 42.88 min build) was worse than MiniLM (tune 45.8 vs 51.0, holdout 31.8 vs 34.2 at limit 25) → not kept (`reports/kbgraph-tuning-2026-12-09.md:134-150`).
- 2026-12-09 T052/T053: `traverse` (tune 53.8 / holdout 36.5) and `rerank` (55.3 / 38.0) at limit 25 (`reports/kbgraph-tuning-2026-12-09.md:67-73`, `93-96`).
- 2026-12-10 T055/T056: `global` added; then `traverse` and `rerank` removed because they lost at the new article-level SC-001 (default 76.2/78.4, global 85.9/85.8 vs traverse 59.0/50.3, rerank 58.2/64.5) (`tasks.md:124-125`).
- 2026-12-11 spec 005 US1: separate FTS columns for code/frontmatter were reverted after three measurements (best 82.5 = baseline; no eval question matches code) (`specs/005-structure-aware-retrieval/spec.md:14-26`; `checks/us1-structure.md`). US2 (`parent_id`) kept (`spec.md:28-40`).

### Inferences
- `blend_ppr=0.3` multiplies the PPR term, so the final score is 0.3·PPR + 0.7·RRF. `research.md:117` still describes it as "0.7 × PPR + 0.3 × RRF" — the doc was not updated after the tuning swap.
- The tuning surface is almost exhausted: 54 attempts on the 2026-12-08 round found only two small wins, and later rounds (body lead, limit) helped less than the corpus/page-set changes. This is consistent with the stated conclusion that ranking, not connectivity, is the bottleneck.

### Gaps
- `ppr_iters`, `fts_w_title`, and `global_top` have no published sweep in the reports I read.
- No parameter controls for query-side behaviour (no entity weights, no rewrite switches) because those stages do not exist.

---

## KQ3 — Measured recall and miss-cause counts

### Takeaway
On the latest 34-page eval, `global` at `limit` 50 reaches 86.0% article recall (82.4% tune / 89.7% holdout) but only ~56% heading recall; the dominant miss cause is `beyond_depth` (172 of 334), and only 5 misses are truly disconnected from any seed.

### Cited Findings

**Latest full eval — `reports/kbgraph-eval-2026-12-11.md`** (MiniLM, `limit` 50, 34 pages; strategy not printed in the report):
- all: recall 55.8%, recall chuẩn hoá 56.0%, recall bài 86.0%; min article 16.7%; 9 pages <30% (normalized) / 3 pages <30% (article) (`:48`).
- tune (17): 56.2 / 56.5 / 82.4; holdout (17): 55.5 / 55.5 / 89.7 (`:49-50`).
- misses: `no_entry_point` 4, `seed_cap` 64, `beyond_depth` 172, `ranked_below_limit` 94; total 334; not connected 5; invalid refs 6 (`:54-61`).
- The report's numbers match the `global @50` baseline in `specs/005-structure-aware-retrieval/checks/us1-structure.md:16-17` (tune article 82.5, holdout 89.7) and `checks/us2-parent.md:62` ("Eval global @50: recall bài tune 82,4 / holdout 89,7"), so the 2026-12-11 report is a `global` run.

**`reports/kbgraph-eval-2026-12-10.md`** (default, `limit` 50, 34 pages; includes the since-removed `w_code`/`w_front`/`code_rrf_k` params):
- all: 56.4 / 56.6 / 83.8; tune 55.7 / 56.0 / 79.8; holdout 57.1 / 57.1 / 87.8 (`:48-50`).
- misses: 4 / 75 / 209 / 44; total 332; not connected 5; invalid refs 6 (`:54-61`).

**Baseline before US2, same corpus — `specs/005-structure-aware-retrieval/checks/us1-structure.md:14-19`** (34 pages, `limit` 50):
- `global`: tune heading 56.1 / article 82.5; holdout heading 55.5 / article 89.7.
- `default`: tune heading 56.0 / article 79.8; holdout heading 57.1 / article 87.8.

**Earlier baseline — `reports/kbgraph-eval-2026-12-08.md`** (default, `limit` 15, 28 pages):
- all 31.6 / 35.7; tune 38.1 / 41.8; holdout 25.1 / 29.6 (`:42-44`).
- misses: `no_entry_point` 5, `seed_cap` 64, `beyond_depth` 216, `ranked_below_limit` 117; total 402; not connected 5; invalid 6 (`:48-55`).
- `checks/us2-eval-baseline.md:27-36` gives the same run as 214/124/62/5 (405 total) with slightly different rounding; it also notes `include_hubs=True` was measured and rejected (31.4% → 30.4%, `:38-47`).

**Strategy comparisons.**
- `reports/kbgraph-tuning-2026-12-09.md:67-73`: at limit 25, `default` 51.0/34.2, `traverse` 53.8/36.5, `rerank` 55.3/38.0; at limit 50, `default` 62.4/48.6, `traverse` 61.2/53.6, `rerank` 61.4/47.3.
- `reports/kbgraph-tuning-2026-12-09.md:105-122`: `global` at limit 50 gave article recall 85.9/85.8 on 32 pages; three wide pages stayed <30% at article level (`on-tap-module-2` 28.6%, `on-tap-module-3` 16.7%, `use-case-lakeflow-connect-postgresql` 25.0%) because the needed articles are not reachable within BFS ≤3 steps (`:119-122`).
- `tasks.md:123-125`: article-level SC-001 changed the picture — `default` 76.2/78.4, `global` 85.9/85.8, `traverse` 59.0/50.3, `rerank` 58.2/64.5; after cleanup, 83.6/89.1 on 33 pages.
- `specs/005-structure-aware-retrieval/checks/us2-parent.md:29-36`: US2 `parent` metadata left all four numbers exactly at baseline (global 82.5/89.7, default 79.8/87.8).
- `specs/005-structure-aware-retrieval/checks/us2-parent.md:38-54`: a token-coverage proxy found parent context improved 0/17 questions; US2 is "metadata trung tính".

**Corpus caveat.** The 2026-12-09 `global` numbers (85.9/85.8) are on 32 pages; the 2026-12-11 baseline/global numbers (82.5/89.7, 82.4/89.7) are on 34 pages after adding two TreeSearch articles and one serving page (`checks/us1-structure.md:9-12`). They are not directly comparable.

### Inferences
- The miss taxonomy is stable across runs: `beyond_depth` is always the largest cause, `ranked_below_limit` second, `seed_cap` third, `no_entry_point` tiny. This supports the design conclusion that the graph is connected enough and the ranking/cut is the limiting factor (`research.md:131-132`; `checks/us2-eval-baseline.md:34-36`).
- `global` trades a little heading recall for ~2–8 points of article recall (56.1/55.5 vs 56.0/57.1 heading; 82.5/89.7 vs 79.8/87.8 article), i.e. it is an article-coverage strategy, not a heading-precision strategy.

### Gaps
- No published per-stage latency for the current pipeline, and no recall split by `kind`, by question length, or by topic.
- The reports do not record `strategy` in the markdown output (`evaluate.format_markdown` prints model/params/limit only, `evaluate.py:170-200`), so strategy attribution for a given report has to be inferred from matching numbers.

---

## KQ4 — Gap vs the 5-component GraphRAG framework

### Takeaway
Mapped against query processor / retriever / organizer / generator / data source (`serving/graphrag-retrievers-khi-nao-dung.md:39-61`), `kblib` implements a single **retriever**; the query processor and generator are delegated to the calling Claude session, the organizer is folded into the PPR+RRF blend, and the data source is an article/section link graph with no entities or communities.

### Cited Findings

| Component | What exists in `kblib` | What is missing |
| --- | --- | --- | 
| ① Query processor | `textindex.normalize` + `fts_query` (diacritic folding, OR-tokenise) (`textindex.py:15-42`); `kind` supplied by caller (`retrieve.py:19-26`, `skills/answering-from-gold/SKILL.md:21-23`) | entity/relation extraction from the question; entity-to-node matching; question rewrite/expansion; HyDE; automatic `kind`/`strategy` classification |
| ② Retriever | hybrid FTS+vector seeds → RRF → BFS → PPR (`retrieve.py:389-503`); `global` supplement (`318-367`) | hypothetical-question retrieval; true community-summary retrieval; parent-child chunk expansion; dedicated reranking |
| ③ Organizer | PPR+RRF blend is the only reordering (`retrieve.py:477-484`) | a separate organizer stage: no diversity, no dedup, no subgraph packaging, no cross-encoder/graph reranker (the `rerank` strategy was removed, `tasks.md:125`) |
| ④ Generator | none in `kblib` (by design; Claude writes the answer) | context assembly / prompt template; the serving page is written by the session (`skills/answering-from-gold/SKILL.md:36-44`) |
| ⑤ Data source | one SQLite file `tools/_cache/kbgraph/kbgraph.db` (`store.py:19`) + gold files + silver descriptions + vectors | a GraphRAG knowledge graph: no entity nodes, no community hierarchy, no community summaries, no ontology |

- The framework and the retriever-family table are stated in `serving/graphrag-retrievers-khi-nao-dung.md:20-37` and `39-61`; the survey frame (query processor/retriever/organizer/generator/data source) is `:41`.
- `spec.md:205-211` explicitly puts "Community detection và tóm tắt cộng đồng kiểu Microsoft GraphRAG" and "Trích thực thể từ văn bản gold bằng LLM" out of scope.
- `plan.md:22-24` states the tool receives `kind` from Claude and does not guess.

### Inferences
- The architecture is deliberately "retriever-only": the LLM session is the query processor and generator, and `kblib` is deterministic and offline (FR-007/FR-009). This is a reasonable split for a small vault, but it means the GraphRAG components that need an LLM (hypothetical questions, community summaries, query entity extraction) cannot be added inside `kblib` without changing the no-LLM constraint.
- Because the graph has only article/section nodes and 13 relation types (`graph.py:23-26`), there is nothing for a query-side entity extractor to match against; a query processor would require either an entity layer in the graph or a different matching surface (e.g. silver `doc_id`/headings).

### Gaps
- No design doc in `specs/002` or `specs/005` evaluates a query processor or generator inside `kblib`; the only related note is T046, which flags that the `kind`-selection rule needs fixing (`reports/kbgraph-tuning-2026-12-09.md:56-57`).

---

## KQ5 — Gap vs the retriever families

### Takeaway
`kblib` is closest to **graph-enhanced vector search** (HippoRAG-style seed + traversal + PPR) and has a rudimentary **basic hybrid** retrieval. It has **no hypothetical-question** retrieval, **no parent-child retrieval** (only parent metadata), **no true global community summary** (only article-summary supplement), and **no reranking stage** (tried, then removed).

### Cited Findings

**Basic / parent-child.**
- Basic hybrid retrieval exists: FTS5 + cosine + RRF (`retrieve.py:389-416`).
- Parent-child is metadata-only: `SectionNode.parent_id` + heading-level stack in `build` (`graph.py:233-242`, `252-253`), `Hit.parent` via `_parent_of` (`retrieve.py:309-315`), acceptance in `specs/005-structure-aware-retrieval/spec.md:28-40`. The parent's **content** is not returned; `spec.md:49-51` explicitly defers that.
- Measured value is neutral: 0/17 questions improved on two token-coverage proxies (`checks/us2-parent.md:38-54`).

**Hypothetical question.**
- Absent. No code generates per-chunk questions (grep for `hypothetical|HyDE` in `tools/*.py`: no matches). The family requires an LLM to author questions at build time and a chunk↔question relation (`serving/graphrag-retrievers-khi-nao-dung.md:27`, `34`); `spec.md:209-210` puts LLM entity/question extraction out of scope.

**Graph-enhanced vector search.**
- Present in outline: vector+keyword seeds, traversal over entities/relations, PPR propagation (`retrieve.py:389-475`); the design cites HippoRAG (`research.md:120-123`).
- Missing the four variants listed in `serving/graphrag-retrievers-khi-nao-dung.md:35`: entity disambiguation, question-guided/schema-defined extraction, entity embeddings, ontology-driven traversal. `kind` filters relation types (`retrieve.py:19-26`) but is caller-supplied and does not drive extraction.

**Global community summary.**
- `global` is an article-summary supplement, not a community summary (details in KQ6). No Louvain/Leiden, no hierarchy, no LLM summaries, no DRIFT (`serving/graphrag-retrievers-khi-nao-dung.md:29`, `36`).

**Reranking.**
- No organizer/rerank stage remains. `strategy="rerank"` (pool from `traverse`, re-rank by graph distance + cosine + seed) was implemented and measured (tune 55.3 / holdout 38.0 at limit 25) but removed on 2026-12-10 along with `traverse` (`reports/kbgraph-tuning-2026-12-09.md:60-78`, `122`; `tasks.md:125`). No G-RAG/G-Retriever/Steiner-tree approach exists (`serving/graphrag-retrievers-khi-nao-dung.md:30`, `37`).

### Inferences
- The two families that would most directly attack the measured bottleneck (`beyond_depth` + `ranked_below_limit` = 266 of 334 misses) are reranking and parent-child/context expansion; both have been tried in rudimentary form and set aside, the former because it lost at article-level recall, the latter because it was measured neutral.
- Hypothetical questions and community summaries are the two families with no code path at all; both need build-time LLM work, which the current constitution/spec places out of scope.

### Gaps
- No experiment in the reports isolates "graph traversal" from "vector recall": the seed pool is always the same FTS+cosine fusion, so the value of PPR over pure vector ranking is not separately measured.
- No published ablation of `kind` (with vs without) on the current 34-page corpus; the only note is the level-table case where omitting `kind` beat `how_it_works`/`definition` (`reports/kbgraph-tuning-2026-12-09.md:56-57`).

---

## KQ6 — What `global` actually does, and how far it is from a real community-summary retriever

### Takeaway
`global` = `default` with `depth=max(depth,3)` plus up to `global_top=10` **whole articles** chosen by cosine between the question and each article's lead summary (title + text before the first `## `), returning one best section per added article. It mimics the *shape* of GraphRAG global search (broad question → whole-document summaries) but has no communities, no hierarchy, and no LLM summaries.

### Cited Findings
- Implementation `_retrieve_global` (`retrieve.py:318-367`):
  - Base call: `retrieve(..., strategy="default", depth=max(depth,3), limit=limit)` (`325-327`).
  - If base status is not `ok` or `global_top<=0`, return base unchanged (`329-331`).
  - `_article_summaries` builds `{article: "title. lead paragraph"}` from every `gold/*/*.md` except `_index.md`: strip front matter, cut at the first `## ` (fallback 400 chars), remove `^[...]` citation markers, collapse whitespace (`278-306`). Comment records that before 2026-12-11 it was a hard 400-char cut that truncated 123 articles and glued an H2 onto 147 (`282-283`).
  - Summary vectors are embedded as `"passage"` and cached on `Index` keyed by embedder name (`336-341`); the question is embedded as `"query"` and cosine-ranked against summaries (`342-343`).
  - Take the top `global_top` articles not already covered by a base hit (`344-346`); for each, pick the section with the highest cosine to the question (`349-351`); build a `Hit` with path kind `ARTICLE_SUMMARY` and reason `"tóm tắt bài"` (`352-355`); read its text (`356-359`).
  - Final list is `base.hits[:limit - len(added)] + added`, so added articles can **displace** base hits (`362-364`).
- Parameter: `global_top = 10` (`retrieve.py:45`), range 0–50 (`52`).
- Intent and trigger: `strategy="global"` is for "câu hỏi rộng gom nhiều bài" (`kb_mcp.py:252-254`; `retrieve.py:58`; `spec.md:173-178`).
- Measured effect: article recall 82.5/89.7 vs default 79.8/87.8 at `limit` 50 on 34 pages (`checks/us1-structure.md:14-19`), at a small heading-recall cost (56.1/55.5 vs 56.0/57.1). On 32 pages it was 85.9/85.8 (`reports/kbgraph-tuning-2026-12-09.md:105-122`).
- Residual failures are connectivity, not ranking: the three wide pages that stay <30% need articles unreachable within BFS ≤3 steps (`reports/kbgraph-tuning-2026-12-09.md:119-122`).

**Distance from a real community-summary retriever** (`serving/graphrag-retrievers-khi-nao-dung.md:29`, `36`):
- No community detection (Louvain/Leiden) and no hierarchical levels; the unit is a single article, not a community of entities/sections.
- No LLM-generated community summary; the "summary" is a extractive lead paragraph (`retrieve.py:278-306`).
- No per-level retrieval of all communities; it is a top-`global_top` vector pick of articles, and it returns one section per article rather than a synthesized community answer.
- No DRIFT-style global→local follow-up (`serving/graphrag-retrievers-khi-nao-dung.md:36`).
- `spec.md:209` explicitly lists community detection/summarisation as out of scope, and `research.md:136-137` says `_master-index`/`_index` already play the "global summary" role.

### Inferences
- `global` is best described as "article-level recall fallback": it buys article coverage for broad questions by adding documents whose lead paragraph matches, not by reasoning over communities. Its gains (~+2 to +8 article points) are consistent with that.
- Because `_article_summaries` reads gold with its own regex rather than `kblib.gold` (`retrieve.py:289-304`), it is a second, extractive reader of gold; the graph build itself still goes through `kblib.gold` per FR-002 (`graph.py:124-133`, `217-220`).

### Gaps
- No measurement of how often `global` displaces a relevant base hit (the `base.hits[:limit - len(added)]` truncation at `retrieve.py:364`), nor of the overlap between summary-picked articles and the base seed articles.
- No community-detection experiment exists in the reports, so the size of the gap to a real community-summary retriever is not quantified.

---

## KQ7 — Explicit per-question strategy selection

### Takeaway
There is none. `strategy` and `kind` are caller-supplied parameters; `kblib` contains no classifier or router that chooses `default` vs `global` (or a `kind`) from the question.

### Cited Findings
- `STRATEGIES = ("default", "global")` (`retrieve.py:58`); `retrieve` dispatches on the argument (`384-387`); the CLI exposes `--strategy` default `default` (`kb_graph.py:317-318`, `330`, `339`); MCP exposes `strategy` default `"default"` (`kb_mcp.py:248`, `252-254`).
- `kind` is validated against `KINDS` and defaults to `None` (`retrieve.py:146-147`, `19`); the only guidance is prose in the MCP docstring ("dùng `global` cho câu hỏi rộng…") and the answering skill's hand-written mapping (`kb_mcp.py:252-254`; `skills/answering-from-gold/SKILL.md:21-23`).
- The tuning report flags that the `kind` rule itself needs fixing: for the "logic bảng level" question, omitting `kind` gave 7/15 vs 2/15 with `how_it_works`/`definition` (`reports/kbgraph-tuning-2026-12-09.md:56-57`).
- `plan.md:22-24` states the tool receives `kind` from Claude and does not guess; `spec.md:205-211` keeps LLM extraction out of scope.

### Inferences
- Strategy selection is a manual, session-level decision, so the measured `default` vs `global` numbers are "best-case if the caller guesses right", not an automatic router's result. A per-question selector would need a deterministic question classifier (or an LLM call), neither of which exists in `kblib`.
- The `global` design already assumes the caller knows the question is broad; the eval's persistent wide-page failures (`on-tap-module-2/3`, `use-case-lakeflow-connect`) are exactly the pages where a router would matter.

### Gaps
- No data on how often the calling session picks `global`, and no eval of an automatic `default`/`global` selector.
- No `kind` classifier, and no measurement of `kind`-selection accuracy on the current corpus.

---

## Cross-cutting observations (code facts and doc drift)

- **Doc drift:** `research.md:117` says the final score is `0,7 × PPR + 0,3 × RRF`, but `blend_ppr=0.3` multiplies PPR (`retrieve.py:44`, `482`), i.e. `0,3 × PPR + 0,7 × RRF`.
- **Doc drift:** `data-model.md:102` lists `limit` default 15, but `retrieve.py:371`, `kb_graph.py:314`, and `kb_mcp.py:248` all default to 25; `contracts/cli.md:18-19` omits `global_top` from the valid `--param` names even though `DEFAULTS` includes it (`retrieve.py:45`).
- **Second gold reader:** `section_text` reads gold files directly (`retrieve.py:205`, `218`), and `_article_summaries` parses gold with regex (`retrieve.py:289-304`); graph building itself uses `kblib.gold.read` (`graph.py:220`). This is worth noting against the "one gold reader" principle (FR-002, `plan.md:57`), though the text reader is deliberate (verbatim text, C13).
- **Single-model DB:** `vectors.section_id` is the primary key, so only one embedding model's vectors exist at a time (`store.py:37`; noted in `reports/kbgraph-tuning-2026-12-09.md:147-149`).
- **Removed code paths:** `traverse`, `rerank`, `_ancestors`, `rerank_*`, `fts_code`, `w_code`/`w_front`/`code_rrf_k` are gone from the current code (`tasks.md:122-125`; `specs/005-structure-aware-retrieval/spec.md:14-26`); grep confirms only `default`/`global` remain in `STRATEGIES`.
