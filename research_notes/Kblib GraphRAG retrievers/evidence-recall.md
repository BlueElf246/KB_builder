# Evidence for recall levers and GraphRAG retriever cost/feasibility (kblib)

Scope: measured evidence in the `research_space` vault on what moves retrieval recall, the current
baseline and miss-cause distribution, and the cost/feasibility of candidate GraphRAG retriever
additions. Sources are tagged **measured** (a vault report/check) or **web, outside gold** (general
cost/feasibility only). No file in the vault was modified.

Current implementation snapshot (for feasibility): `tools/kblib/retrieve.py` has
`STRATEGIES = ("default", "global")`, `DEFAULTS` with `blend_ppr=0.3`, `max_seeds_per_article=3`,
`neighbor_sections=3`, `min_cos=0.30`, `global_top=10`, `limit=25`; `tools/kblib/graph.py` has
`BODY_CHARS=500` / `BODY_STORE=500`; `Hit.parent` metadata exists (spec 005 US2). There is **no**
entity extraction, **no** community detection, **no** LLM at build or query time, and the graph is
built only from gold `## Liên kết` / `## Liên quan` links (spec 002 FR-001, FR-007).

---

## Key Question 1 — Which parameter changes improved recall, and by how much?

### Takeaway
Only two ranking constants survived the 2026-12-08 tuning loop (`max_seeds_per_article` 2→3 and
`blend_ppr` 0.7→0.3, tune 39.4%→41.8% at limit 15). The two changes that moved recall afterwards
were content/limit changes, not ranking constants: adding a 500-char body lead to the embedded
string (tune 31.6%→34.5%, holdout 38.3%→41.2%) and raising `limit` 15→25. Every attempt to widen
traversal or re-weight PPR/FTS only shifted misses between `beyond_depth` and `ranked_below_limit`.

### Cited Findings

**Measured — 2026-12-08 tuning loop** (limit 15, tune half = 14 pages, baseline 39.4% normalized
recall; keep rule: tune +≥0.5 pt and no page −>10 pt) — [reports/kbgraph-tuning-2026-12-08.md](reports/kbgraph-tuning-2026-12-08.md), [specs/002-kb-graph-retrieval/checks/us2-tuning.md](specs/002-kb-graph-retrieval/checks/us2-tuning.md):

| Lever | Change | Tune before → after | Result |
| --- | --- | --- | --- |
| `max_seeds_per_article` | 2 → 3 | 39.4% → 40.9% | **kept** |
| `blend_ppr` | 0.7 → 0.3 | 40.9% → 41.8% | **kept** |
| `blend_ppr` | 0.7 → 0.85 | 40.9% → 41.8% | tied, not kept |
| `seeds` | 5 → 3 | 39.4% → 40.8% | rejected (< +0.5 after round-1 keep) |
| `neighbor_sections` | 3 → 10 | 41.8% → 42.2% (round 2) | rejected (< +0.5) |
| `neighbor_sections` | 3 → 5 / 8 / 1 | 39.4% → 38.5 / 38.8 / 37.4% | rejected |
| `depth` | 2 → 3 / 1 | 39.4% → 39.0 / 36.6% | rejected |
| `seeds` | 5 → 8 / 10 | 39.4% → 35.8 / 33.0% | rejected |
| `min_cos` | 0.3 → 0.4 / 0.5 | 41.8% → 40.6 / 35.5% | rejected |
| `rrf_k` | 60 → 20 / 120 | 41.8% → 41.3% | rejected |
| `fts_w_desc` | 1.5 → 0.75 / 3.0 | 41.8% → 41.3 / 40.4% | rejected |
| `ppr_restart`, `w_article_edge`, `w_has_section`, `w_section_edge`, `min_fts`, `fts_w_heading` | various | 41.8% (no change) | rejected (0 effect) |
| `include_hubs` | False → True | 41.8% (no change) | rejected |

Net after tuning: tune 39.4%→41.8%; holdout normalized 29.6% (measured after round 1); raw
`recall@15` holdout 26.4%→25.1% (a ≤2 pt move, within 14-page noise) —
[reports/kbgraph-eval-2026-12-08.md](reports/kbgraph-eval-2026-12-08.md),
[specs/002-kb-graph-retrieval/checks/us2-tuning.md](specs/002-kb-graph-retrieval/checks/us2-tuning.md).
Main finding recorded there: widening expansion only moves misses from `beyond_depth` to
`ranked_below_limit`; the bottleneck is ranking inside the candidate pool, not graph reach.

**Measured — 2026-12-09 content/model/limit changes** — [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md):

| Lever | Change | Tune | Holdout | Result |
| --- | --- | --- | --- | --- |
| body lead (`BODY_CHARS`) | none → 200 | 31.6% → 34.0% | 38.3% → 41.5% | kept (200) |
| body lead (`BODY_CHARS`) | none → 500 | 31.6% → 34.5% | 38.3% → 41.2% | **kept (500)**, current `BODY_CHARS=500` |
| embedding model | MiniLM → mpnet-base | 51.0% → 45.8% (limit 25) | 34.2% → 31.8% | rejected (worse, 8× slower build) |
| `limit` | 15 → 25 | level q. 7/15→11/15; PO 9/16→10/16 | — | **kept** (user decision) |
| strategy `traverse` | default → traverse (limit 25) | 51.0% → 53.8% | 34.2% → 36.5% | later removed (article level worse) |
| strategy `rerank` | traverse → rerank (limit 25) | 53.8% → 55.3% | 36.5% → 38.0% | later removed (article level worse) |
| strategy `rerank` at limit 50 | default / traverse / rerank | 62.4 / 61.2 / 61.4% | 48.6 / 53.6 / 47.3% | not better than default on holdout |
| strategy `global` (limit 50, 32 pages) | default → global | 62.4 → 59.3% (heading) | 48.6 → 46.7% (heading) | heading down; **article recall up** 84.2/83.7 → 85.9/85.8 |

Model build cost (measured, limit 25): MiniLM cache 240.5 MB, dim 384, 3,281 vectors in **5.21 min**;
mpnet cache 1,074.9 MB, dim 768, **42.88 min** (download 80.4 s) —
[reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md).

Body-lead side effect (measured): both body rounds had **3 pages drop exactly 12.5 pts**
(`thap-niem-tin-tung-tang` 50→37.5, `wms-audit-root-doc-no` 37.5→25, `wms-audit-ydc-ycdc` 50→37.5),
violating the "no page −>10 pts" keep rule; the report asks the user to choose keep-500 vs revert —
[reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md).

**Measured — spec 005 structure-aware attempts** — [specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md), [specs/005-structure-aware-retrieval/checks/us2-parent.md](specs/005-structure-aware-retrieval/checks/us2-parent.md):

| Lever | Attempt | Global tune (baseline 82.5) | Result |
| --- | --- | --- | --- |
| `fts_code` (code/front in same FTS) | 1 | 82.1 | rejected (FTS5 doc-length over all columns) |
| `fts_code` separate table + equal-rank RRF | 2 | 79.7 | rejected (code hit pushes seeds; 9 pages change) |
| `fts_code` separate + fallback | 3 | 82.5 | baseline equal but code barely participates; **reverted 2026-12-11** |
| `Hit.parent` metadata (US2) | — | 82.5 / 89.7 (global), 79.8 / 87.8 (default) | **neutral**; kept as metadata |

### Inferences
- The recall lever with the best measured return per unit of risk is **content added to the embedded
  string** (body lead), then **limit**; ranking-constant tuning is exhausted (all PPR/FTS weights 0
  effect at `blend_ppr=0.3` because RRF dominates the final score).
- `traverse`/`rerank` improve heading-level recall at limit 25 but **hurt article-level recall**,
  which is why they were removed; any future reranker/traversal story must be gated on the
  article-level metric, not heading recall.
- The vault's own keep-gate (no page −>10 pts) is the reason body lead is still flagged as a user
  decision rather than a clean win.

### Gaps
- No head-to-head measured number for `body200` vs `body500` on the same holdout at the same limit
  beyond the 30-page table above; the 500 choice rests on tune (+0.5 pt) and the target questions.
- No measured recall for a query-processor/question-rewrite variant (see Key Question 4/5).

---

## Key Question 2 — Which ideas were tried and rejected?

### Takeaway
Rejected after measurement: `traverse` and `rerank` strategies (helped heading recall, hurt article
recall), `fts_code` code/front FTS columns (3 attempts, reverted), the larger `mpnet` embedding
model (worse and 8× slower), `include_hubs=True`, and all wide-traversal / PPR-weight / FTS-weight
changes. `body0` (no body lead) was the pre-T034 status quo and lost to body 200/500. Community
detection and LLM entity extraction were rejected at research time as out of scope.

### Cited Findings

**Measured rejections (vault):**
- `traverse` (T052): tune 51.0→53.8, holdout 34.2→36.5 at limit 25; removed 2026-12-10 because at
  article level it scored 59.0/50.3 vs `default` 76.2/78.4 —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md),
  [specs/002-kb-graph-retrieval/spec.md](specs/002-kb-graph-retrieval/spec.md) (FR-010 note),
  [specs/002-kb-graph-retrieval/tasks.md](specs/002-kb-graph-retrieval/tasks.md) (T056).
- `rerank` (T053): tune 53.8→55.3, holdout 36.5→38.0 at limit 25; at limit 50 not better than
  `default` on holdout; article level 58.2/64.5 vs `default` 76.2/78.4 → removed —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md),
  [specs/002-kb-graph-retrieval/tasks.md](specs/002-kb-graph-retrieval/tasks.md) (T053, T056).
- `fts_code` / `w_code` / `w_front` / `code_rrf_k` (spec 005 US1): 3 measured attempts (82.1, 79.7,
  82.5 fallback); **"trên bộ eval 34 câu không có câu nào khớp code"** → feature could not show value;
  code deleted, schema 4→3 — [specs/005-structure-aware-retrieval/spec.md](specs/005-structure-aware-retrieval/spec.md),
  [specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md).
- `mpnet-base-v2` embedding model: 45.8/31.8 vs MiniLM 51.0/34.2, build 42.88 min vs 5.21 min → keep
  MiniLM; `multilingual-e5-large` (~2.2 GB) not downloaded —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md).
- `include_hubs=True`: 30.4% vs 31.4% baseline (28 pages), only 1 page changed → keep hub blocking —
  [specs/002-kb-graph-retrieval/checks/us2-eval-baseline.md](specs/002-kb-graph-retrieval/checks/us2-eval-baseline.md).
- `body0` (no body lead): baseline 31.6/38.3 vs body200 34.0/41.5 and body500 34.5/41.2 → body lead
  won; `body0` is the rejected alternative —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md).
- Wide traversal (`neighbor_sections` 3→10, `depth` 2→3, `seeds` 5→8) and PPR/edge-weight changes:
  0 effect or miss-shifting only —
  [reports/kbgraph-tuning-2026-12-08.md](reports/kbgraph-tuning-2026-12-08.md),
  [specs/002-kb-graph-retrieval/checks/us2-tuning.md](specs/002-kb-graph-retrieval/checks/us2-tuning.md).

**Rejected at research/design time (not measured on vault):**
- Microsoft-GraphRAG-style community detection + global search: "Ngoài phạm vi spec; `_master-index`
  và `_index` đã đóng vai tóm tắt toàn cục" —
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md) (R4),
  [specs/002-kb-graph-retrieval/spec.md](specs/002-kb-graph-retrieval/spec.md) (Out of Scope).
- LLM entity extraction from gold: Out of Scope —
  [specs/002-kb-graph-retrieval/spec.md](specs/002-kb-graph-retrieval/spec.md).
- Embedding via API (OpenAI/Azure): rejected, violates FR-007 and sends vault content outside —
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md) (R3).
- Keyword-only, vector-only, weighted-sum instead of RRF, `sqlite-vec`, `networkx`, FalkorDB/Neo4j:
  rejected with reasons —
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md) (R2, R3).

### Inferences
- The vault has already paid the "graph traversal" and "reranking" tuition: both directions were
  implemented, measured, and rolled back. A new user story in those families needs a different
  signal (e.g. article-level recall, or a query set where ranking is the proven bottleneck) to be
  worth rebuilding.
- `fts_code` is the canonical cautionary case: a feature can be technically sound and still be
  reverted because **the eval set has no question that exercises it**.

### Gaps
- No measured attempt of hypothetical-question retrieval, HyDE, true community summaries, or an LLM
  query rewrite on this vault (confirmed by search of `specs/` and `reports/`). Their cost below is
  web-only.

---

## Key Question 3 — Current baseline recall numbers and miss-cause distribution

### Takeaway
On the 34-page eval set at `limit=50` (MiniLM + 500-char body lead, current `DEFAULTS`), the 2026-12-11
report gives mean recall **55.8%**, mean normalized recall **56.0%**, mean article recall **86.0%**;
misses are dominated by `beyond_depth` (172) and `ranked_below_limit` (94), with `seed_cap` 64 and
`no_entry_point` only 4. Strategy-labeled baselines (spec 005) are global 82.5/89.7 and default
79.8/87.8 article recall.

### Cited Findings

**Measured — [reports/kbgraph-eval-2026-12-11.md](reports/kbgraph-eval-2026-12-11.md)** (MiniLM,
limit 50, 34 pages; report header does not print `strategy`, but its all-page values match the
`global` row in spec 005):

| Group | Pages | Mean recall | Mean recall_norm | Mean recall bài | Lowest (recall / bài) | Pages <30% (norm / bài) |
| --- | --- | --- | --- | --- | --- | --- |
| all | 34 | 55.8% | 56.0% | 86.0% | 0.0% / 16.7% | 9 / 3 |
| tune | 17 | 56.2% | 56.5% | 82.4% | 6.5% / 16.7% | 5 / 1 |
| holdout | 17 | 55.5% | 55.5% | 89.7% | 0.0% / 25.0% | 4 / 2 |

Miss-cause distribution (34 pages, limit 50):

| Cause | Headings |
| --- | --- |
| `no_entry_point` | 4 |
| `seed_cap` | 64 |
| `beyond_depth` | 172 |
| `ranked_below_limit` | 94 |
| **Total** | **334** |

Also: 5 missed headings have no path from any entry point at any depth; 6 `based_on` refs are not in
gold (excluded from the denominator). Parameters recorded: `blend_ppr=0.3`, `max_seeds_per_article=3`,
`neighbor_sections=3`, `min_cos=0.3`, `min_fts=0.01`, `rrf_k=60`, `ppr_restart=0.5`, `global_top=10`,
`limit=50` — [reports/kbgraph-eval-2026-12-11.md](reports/kbgraph-eval-2026-12-11.md).

**Measured — strategy-labeled baseline, 34 pages** —
[specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md):

| Strategy @50 | Half | Mean recall (heading) | Mean recall bài | Pages <30% (bài) |
| --- | --- | --- | --- | --- |
| global | tune | 56.1% | 82.5% | 1 |
| global | holdout | 55.5% | 89.7% | 2 |
| default | tune | 56.0% | 79.8% | 2 |
| default | holdout | 57.1% | 87.8% | 1 |

**Measured — earlier baselines for context:**
- 2026-12-08 baseline (limit 15, 28 pages): all 31.4% raw / 35.7% normalized; tune 36.4/41.8; holdout
  26.4/29.6; misses 5/62/214/124 —
  [reports/kbgraph-eval-2026-12-08.md](reports/kbgraph-eval-2026-12-08.md),
  [specs/002-kb-graph-retrieval/checks/us2-eval-baseline.md](specs/002-kb-graph-retrieval/checks/us2-eval-baseline.md).
- 2026-12-10 (default, limit 50, 34 pages): all 56.4% recall / 56.6% norm / 83.8% bài; misses
  4/75/209/44 — [reports/kbgraph-eval-2026-12-10.md](reports/kbgraph-eval-2026-12-10.md).
- SC-001 status: **not met** at article level — 3 pages <30% bài: `on-tap-module-2-lakeflow-jobs`
  28.6% (needs 14 articles), `on-tap-module-3-spark-declarative-pipelines` 16.7% (needs 12),
  `use-case-lakeflow-connect-postgresql-free-edition` 25.0% (needs 12); cause is gold link
  connectivity (BFS ≤3 steps), out of scope —
  [specs/002-kb-graph-retrieval/checks/final.md](specs/002-kb-graph-retrieval/checks/final.md).

### Inferences
- Misses are now mostly **depth/ranking**, not connectivity: `beyond_depth` + `ranked_below_limit`
  = 266 of 334 (80%), while `no_entry_point` is 4 and true no-path is 5. This is the same conclusion
  as the 2026-12-08 tuning report.
- `global` buys ~+2 to +3 points of article recall over `default` (82.5/89.7 vs 79.8/87.8) at a small
  heading-recall cost; it is the current best article-level configuration.

### Gaps
- The 2026-12-11 report does not label which `strategy` produced its numbers; the global attribution is
  inferred from matching spec 005's global row (82.5/89.7 → 82.4/89.7 after the 2026-12-11 summary
  cleanup). Treat the strategy label as inferred, not printed.
- No human-authored gold answer set; all recall numbers use Claude-written `based_on` refs, which the
  spec itself flags as biased —
  [specs/002-kb-graph-retrieval/spec.md](specs/002-kb-graph-retrieval/spec.md) (Assumptions),
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md) (R5).

---

## Key Question 4 — Cost/feasibility of each candidate GraphRAG retriever addition

### Takeaway
Under the vault's standing constraints (deterministic, offline at build/query, one SQLite file, no LLM
at runtime — spec 002 FR-007/FR-009, research R2), only **deterministic query processing** and
**cheap article/topic-level summaries** are feasible without a new LLM dependency. Hypothetical
questions, true community summaries, and entity-based graph traversal all require an LLM pass over
thousands of sections/entities and are the expensive families in the web literature; the vault has
neither the entity graph nor per-section questions nor community structure to feed them.

### Cited Findings

**Family descriptions (gold, in-vault):**
- Hypothetical Question Retriever: LLM generates hypothetical questions per chunk, embed them, store
  a chunk↔question relation; at query time match the user question against question embeddings;
  trade-off = better vector match but more preprocessing and LLM-call cost. HyDE differs: it
  generates a hypothetical **answer** at query time, no graph shape needed —
  [gold/rag-retrieval/graphrag-retrievers.md](gold/rag-retrieval/graphrag-retrievers.md),
  [serving/graphrag-retrievers-khi-nao-dung.md](serving/graphrag-retrievers-khi-nao-dung.md).
- Graph-Enhanced Vector Search: vector search on chunks, then traversal over **extracted entities**;
  4 variants (entity disambiguation, question-guided/schema extraction, entity embeddings,
  ontology-driven traversal); trade-off = expensive preprocessing, returned context can be much
  larger — [gold/rag-retrieval/graphrag-retrievers.md](gold/rag-retrieval/graphrag-retrievers.md).
- Global Community Summary: Louvain/Leiden hierarchical communities + LLM summaries; by default no
  vector search (whole level to the LLM); variants local retriever, vector search on summaries,
  DRIFT — [gold/rag-retrieval/graphrag-retrievers.md](gold/rag-retrieval/graphrag-retrievers.md),
  [gold/rag-retrieval/graphrag-global-questions.md](gold/rag-retrieval/graphrag-global-questions.md).
- Reranking/organizer: G-RAG = GNN reranker between retriever and reader using AMR; G-Retriever =
  Prize-Collecting Steiner Tree + soft prompting; non-graph cross-encoder reranking (Contextual
  Compression) applies a cross-encoder to top-K because applying it to all chunks is expensive —
  [gold/rag-retrieval/graphrag-reranking.md](gold/rag-retrieval/graphrag-reranking.md),
  [gold/rag-retrieval/advanced-retriever-techniques.md](gold/rag-retrieval/advanced-retriever-techniques.md).
- Framework: query processor → retriever → organizer (reranking lives here) → generator → data
  source — [serving/graphrag-retrievers-khi-nao-dung.md](serving/graphrag-retrievers-khi-nao-dung.md).

**Cost/feasibility (web, outside gold):**
- Hypothetical questions: "requires more pre-processing effort and cost in LLM calls for the question
  generation" — [graphrag.com Hypothetical Question Retriever](https://graphrag.com/reference/graphrag/hypothetical-question-retriever/) (web, outside gold).
- HyPE (hypothetical prompt embeddings) invokes the LLM **once per chunk** to return *m* hypothetical
  questions in a single call — [arXiv 2607.29402](https://arxiv.org/html/2607.29402v1) (web, outside gold).
- Community summaries: required preprocessing = entity/relationship extraction **plus** Louvain/Leiden
  clustering **plus** an LLM summary per community; "consider which tasks shall be executed by LLMs
  … to keep the pre-processing cost acceptable" —
  [graphrag.com Global Community Summary Retriever](https://graphrag.com/reference/graphrag/global-community-summary-retriever/) (web, outside gold).
- Concrete cost anchors: Neo4j's reproduction extracted ~13,000 entities / ~16,000 relationships from
  2,000 articles in ~35 min for ~$30 with GPT-4o; element summarization needed ~29,000 LLM calls
  (one per node + relationship) and was skipped as not scaling; community summarization of 8,590
  communities = 8,590 LLM calls, largest community 545 members —
  [Neo4j blog](https://neo4j.com/blog/developer/global-graphrag-neo4j-langchain/) (web, outside gold).
- Microsoft dynamic community selection: **−77% token cost** at community level 1 vs static global
  search with comparable quality; level 3 is **+34%** cost —
  [Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/) (web, outside gold).
- Graph extraction dominates GraphRAG indexing cost (one web source estimates ~75% of indexing
  spend) — [ai.plainenglish.io](https://ai.plainenglish.io/building-a-graphrag-pipeline-what-it-really-costs-pt-2-13e7e3541d9f) (web, outside gold; secondary/aggregator, treat as indicative).
- Reranking: G-RAG (GNN + AMR) sits between retriever and reader; using PaLM 2 as the reranker was
  **worse** than the GNN — [arXiv 2405.18414](https://www.alphaxiv.org/abs/2405.18414) (web, outside gold);
  G-Retriever formulates retrieval as a Prize-Collecting Steiner Tree —
  [arXiv 2402.07630](https://arxiv.org/abs/2402.07630) (web, outside gold).

**Vault inputs available today (measured/code):**
- Nodes/edges: 251 articles / 3,208 content sections / 1,523 typed section edges / 950 article↔article
  edges (spec 002 context table); current DB ~270 articles / 3,355 sections / 1,637 section edges
  (spec 005). No entity nodes, no community table, no per-section questions —
  [specs/002-kb-graph-retrieval/spec.md](specs/002-kb-graph-retrieval/spec.md),
  [specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md),
  [tools/kblib/retrieve.py](tools/kblib/retrieve.py).
- Article summaries (title + first paragraph, cut at heading boundary) are already built and cached
  for `global`; ~266 articles embedded once per process (first global call ~13 s before caching) —
  [tools/kblib/retrieve.py](tools/kblib/retrieve.py),
  [specs/005-structure-aware-retrieval/checks/us2-parent.md](specs/005-structure-aware-retrieval/checks/us2-parent.md).
- `kind` (4 question types → edge-type filter) is the only query-processor-like input; no LLM at
  query time — [tools/kblib/retrieve.py](tools/kblib/retrieve.py),
  [specs/002-kb-graph-retrieval/contracts/mcp.md](specs/002-kb-graph-retrieval/contracts/mcp.md).

**Measured proxy for query processing (vault):** on the "logic bảng level" question, dropping `kind`
beat `kind=how_it_works`/`definition`, **7/15 vs 2/15** headings in the MCP result —
[reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md) (T046). This is a single
walkthrough, not an eval-set measurement.

### Inferences
- **Query processor / question rewrite (deterministic): feasible.** No new model, no network; can be
  built from existing `kind` + metadata + accent/table-name normalization. The measured 7/15-vs-2/15
  signal says current `kind` handling is weak, so there is headroom, but the evidence is one question.
- **Query processor / question rewrite (LLM/HyDE): not feasible under current constraints.** Needs an
  LLM call per query (HyDE) or per chunk (hypothetical questions), conflicting with FR-007 (no network
  at query) and R2 (light, offline, one file). Would require a local LLM and a constitution change.
- **Hypothetical-question retrieval: low feasibility, medium-high cost.** ~3,355 sections → ~3,355
  LLM calls (one per section, or per chunk) plus a new question vector/relation store; web cost
  anchors are per-chunk LLM calls. The vault has no per-section questions today.
- **Graph-enhanced vector traversal (entity-based): low feasibility, high cost.** Requires LLM entity
  extraction over the corpus (web: ~75% of indexing spend; 13k entities/16k rels for 2k articles in
  one reproduction). The vault's existing structure traversal is already measured: widening it only
  shifts misses, and `traverse` hurt article recall.
- **True community summaries: low feasibility, high cost.** Requires entity graph + Louvain/Leiden +
  an LLM summary per community (web: 8,590 summaries = 8,590 LLM calls in one reproduction; Microsoft
  measured −77% cost only with dynamic selection). The vault's cheap proxy is article summaries
  (`global`), already measured at +2–3 article-recall points.
- **Reranking/organizer: medium feasibility, medium cost, already measured once.** A cross-encoder
  would add a second model dependency (fastembed is bi-encoder only; a CrossEncoder pulls in
  PyTorch/sentence-transformers, which research R3 rejected as heavy). The vault's graph `rerank`
  already showed heading-level gains but article-level regression.

### Gaps
- No vault-side measurement of hypothetical questions, HyDE, true community summaries, entity
  traversal, or cross-encoder reranking; all cost statements for these are web, outside gold.
- No local LLM is currently available/allowed, so an LLM-based candidate cannot be costed in vault
  terms (tokens, latency) from existing data.
- The web cost anchors are from different corpora/models (GPT-4o, news articles); they are scale
  indicators, not vault estimates.

---

## Key Question 5 — Shortlist of additions worth a user story, with risks

### Takeaway
Worth a story: (1) a **deterministic query processor** (better `kind` selection + light rewrite), and
(2) **extending the cheap article/topic-level summary idea** behind `global` (it is the only
community-summary-family lever already measured positive on article recall). Not worth a story under
current constraints: hypothetical questions, true community summaries, entity-based traversal, and a
new reranker — all need an LLM or a second model and/or were already measured as neutral-to-harmful
at article level.

### Cited Findings

**Candidate 1 — deterministic query processor / question rewrite.**
- Feasible offline; uses existing inputs (`kind`, topic/updated metadata, citations). Current `kind`
  is weak: dropping it beat `how_it_works`/`definition` 7/15 vs 2/15 on the level-table question —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md).
- Web: Self-Query-style processing uses an LLM to build query+filter; HyDE uses an LLM per query —
  both outside the offline constraint —
  [gold/rag-retrieval/advanced-retriever-techniques.md](gold/rag-retrieval/advanced-retriever-techniques.md),
  [graphrag.com Hypothetical Question Retriever](https://graphrag.com/reference/graphrag/hypothetical-question-retriever/) (web, outside gold).
- Risk: the measured evidence is a single walkthrough; the eval set has no question that isolates
  query rewriting, so a story must first add eval questions (same failure mode as `fts_code`).

**Candidate 2 — article/topic-level summaries (extend `global`).**
- Already measured: global vs default article recall 85.9/85.8 vs 84.2/83.7 (32 pages, limit 50) and
  82.5/89.7 vs 79.8/87.8 (34 pages) —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md),
  [specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md).
- Cheap: summaries are derived from gold text (no LLM); the 2026-12-11 heading-boundary cleanup was
  recall-neutral (82.4/89.7 vs 82.5/89.7) —
  [specs/005-structure-aware-retrieval/checks/us2-parent.md](specs/005-structure-aware-retrieval/checks/us2-parent.md).
- Risk: `global` trades heading recall for article recall (59.3/46.7 vs 62.4/48.6 at 32 pages); a
  topic-level summary layer would need its own eval gate. Web: true community summaries are the
  expensive version (LLM per community; −77% cost only with dynamic selection) —
  [Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/) (web, outside gold).

**Candidate 3 (not recommended now) — reranker/organizer.**
- Already measured: `rerank` 55.3/38.0 at limit 25 (best heading) but article 58.2/64.5 vs default
  76.2/78.4 → removed —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md),
  [specs/002-kb-graph-retrieval/tasks.md](specs/002-kb-graph-retrieval/tasks.md) (T056).
- A cross-encoder adds a model dependency the architecture deliberately avoided —
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md) (R3).
- Web: G-RAG/G-Retriever exist but need GNN/AMR/PCST machinery; G-RAG with PaLM 2 as reranker was
  worse than the GNN — [arXiv 2405.18414](https://www.alphaxiv.org/abs/2405.18414),
  [arXiv 2402.07630](https://arxiv.org/abs/2402.07630) (web, outside gold).

**Candidate 4 (not recommended now) — hypothetical questions / true community summaries / entity traversal.**
- All require an LLM pass over ~3,355 sections (hypothetical questions) or an extracted entity graph
  (community/entity traversal); web cost anchors: ~$30/2,000 articles for extraction, ~29,000
  element-summary calls, 8,590 community-summary calls —
  [Neo4j blog](https://neo4j.com/blog/developer/global-graphrag-neo4j-langchain/) (web, outside gold).
- Conflicts with FR-007 (no network at build/query) and R2 (light, one file, offline); community
  detection and LLM entity extraction are explicitly Out of Scope in spec 002 —
  [specs/002-kb-graph-retrieval/spec.md](specs/002-kb-graph-retrieval/spec.md),
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md).

**Cross-cutting risks (measured unless noted):**
- **Perturbing a tuned baseline.** Body lead broke the keep rule (3 pages −12.5 pts) —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md); `fts_code` took 3
  attempts and a fallback that still barely participated before revert —
  [specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md).
  Spec 005's merge gate is "no baseline row may drop".
- **Eval set too small / not exercising the feature.** 34 pages, Claude-authored `based_on`; the
  `fts_code` revert reason was literally that no eval question matched code —
  [specs/005-structure-aware-retrieval/spec.md](specs/005-structure-aware-retrieval/spec.md),
  [specs/002-kb-graph-retrieval/research.md](specs/002-kb-graph-retrieval/research.md) (R5, R7).
- **SC-001 not met at article level** (3 pages <30%) due to gold link connectivity, out of scope —
  [specs/002-kb-graph-retrieval/checks/final.md](specs/002-kb-graph-retrieval/checks/final.md).
- **Operational:** `vectors.section_id` is PRIMARY KEY → one embedding model at a time, rebuild to
  compare — [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md); MCP
  `kb_retrieve` exits early when two calls run in parallel (call sequentially) —
  [reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md); first `global` call
  embeds ~266 article summaries (~13 s before caching) —
  [tools/kblib/retrieve.py](tools/kblib/retrieve.py).
- **Web-only caveat:** the cost numbers above are general, from other corpora/models; they are not
  measured on this vault and should not be quoted as vault estimates.

### Inferences
- The highest-value, lowest-risk story is a **deterministic query processor** paired with new eval
  questions that specifically need rewriting/kind selection; without those questions it repeats the
  `fts_code` failure.
- The second story is **extending article/topic summaries** (the only measured positive in the
  community-summary family), gated on article-level recall not dropping.
- Any LLM-based retriever family should be framed as a **constitution/architecture change** (network
  or local LLM, heavier build), not a routine `kblib` increment.

### Gaps
- No measured recall delta for any query-rewrite/hypothetical-question/community-summary variant on
  this vault; the shortlist is inferred from measured adjacent results plus web cost knowledge.
- No human-annotated eval set exists to de-risk overfitting; the spec acknowledges this.
- Exact vault token/currency cost of an LLM pass cannot be computed without a chosen local model and
  a token count of gold sections (not measured here).
