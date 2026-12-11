# GraphRAG retriever framework (gold layer)

Research note distilled from `serving/graphrag-retrievers-khi-nao-dung.md` and the gold articles it cites
(`gold/rag-retrieval/*`, `gold/knowledge-graphs/*`). Every claim carries a citation to the gold heading it comes
from. Where gold is silent, the note says so explicitly and names the source that would cover it.

Vault files cited (all under `C:\Users\DatLM11\Documents\research_space\`):

- `gold/rag-retrieval/graphrag-surveys.md` — cited as `graphrag-surveys#<heading>`
- `gold/rag-retrieval/graphrag-retrievers.md` — `graphrag-retrievers#<heading>`
- `gold/rag-retrieval/graphrag-reranking.md` — `graphrag-reranking#<heading>`
- `gold/rag-retrieval/graphrag-global-questions.md` — `graphrag-global-questions#<heading>`
- `gold/knowledge-graphs/graphrag-tong-quan.md` — `graphrag-tong-quan#<heading>`
- `gold/knowledge-graphs/lexical-graph-patterns.md` — `lexical-graph-patterns#<heading>`
- `gold/rag-retrieval/advanced-retriever-techniques.md` — `advanced-retriever-techniques#<heading>`
- `serving/graphrag-retrievers-khi-nao-dung.md` — `serving#<heading>`
- `specs/002-kb-graph-retrieval/{spec,data-model,plan,research}.md` — vault's own retrieval tool (not gold; used
  only in KQ5 "applicability", flagged as such)

---

## KQ1. The common 5-component framework

### Takeaway

Gold states two equivalent views of the same pipeline: the 2025 survey's component framework — **query
processor, retriever, organizer, generator, data source** — and the 2024 survey's three phases — **Graph-Based
Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation**. Reranking is placed at the **organizer**
component, i.e. between retrieval and generation.

### Cited Findings

- The 2025 survey (arXiv 2501.00309) gives the framework as five components: query processor, retriever,
  organizer, generator, data source, then reviews techniques by domain —
  [graphrag-surveys#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)](gold/rag-retrieval/graphrag-surveys.md).
- The 2024 survey (arXiv 2408.08921) defines the process as Graph-Based Indexing, Graph-Guided Retrieval,
  Graph-Enhanced Generation, and presents core techniques and training per step —
  [graphrag-surveys#Graph Retrieval-Augmented Generation: A Survey (2408.08921)](gold/rag-retrieval/graphrag-surveys.md).
- GraphRAG differs from ordinary RAG: in ordinary RAG the retriever, generator and data live in **one
  embedding space**, whereas graph data has its own shape and domain, so GraphRAG must be **designed per
  domain** — [graphrag-surveys#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)](gold/rag-retrieval/graphrag-surveys.md).
- The serving page draws the same pipeline and labels the roles: ① query processor = LLM extracts entities and
  relations from the question and matches them to graph nodes; ② retriever = graph traversal returning a
  **subgraph** with edge context; ③ organizer = re-orders the retrieved context — **reranking sits here**;
  ④ generator = context goes into the prompt, then the LLM answers; ⑤ data source = the pre-built knowledge
  graph — [serving#Khung chung](serving/graphrag-retrievers-khi-nao-dung.md).
- Gold's own end-to-end description has four query-time steps: **query processing → graph retrieval (lấy
  subgraph) → context augmentation (đưa vào prompt) → response generation** —
  [graphrag-tong-quan#Cách GraphRAG hoạt động](gold/knowledge-graphs/graphrag-tong-quan.md).
- The graph itself is nodes (entities), edges (relations) and properties (defining characteristics of a node
  or edge); at query time the relevant subgraph is put into the LLM prompt —
  [graphrag-tong-quan#GraphRAG là gì](gold/knowledge-graphs/graphrag-tong-quan.md).
- Information inside a property graph is found by **pattern matching** —
  [graphrag-tong-quan#Pattern matching trên property graph](gold/knowledge-graphs/graphrag-tong-quan.md).
- The general retrieval baseline contrast: baseline RAG retrieves text chunks by ANN vector similarity;
  GraphRAG retrieves by **symbolic graph traversal or a query language such as Cypher** —
  [graphrag-tong-quan#GraphRAG so với baseline RAG](gold/knowledge-graphs/graphrag-tong-quan.md).

### Inferences

- The two gold descriptions are consistent, not competing: the 2024 three-phase view is the temporal order
  (index → retrieve → generate); the 2025 five-component view names the moving parts, adding the organizer
  (reranking) as an explicit stage. Any user story built on gold should carry both: the phase order as the
  pipeline, the component list as the module boundaries.
- Because gold explicitly warns that graph data is not in the same embedding space as the generator, a user
  story cannot assume "embed the question and cosine-search the graph"; the retrieval contract has to name the
  graph access mechanism (traversal / pattern matching) separately from the LLM.

### Gaps

- Gold does not give an exact definition or input/output schema for the **organizer** component beyond the
  serving page's one line ("sắp xếp lại kết quả truy xuất — reranking nằm ở đây") and the G-RAG "giữa retriever
  và reader" placement. Gold does not enumerate what else an organizer may do.
- Gold does not state which component owns entity extraction in the general framework; only
  `graphrag-tong-quan#Cách GraphRAG hoạt động` says the LLM extracts entities/relations in the **query
  processing** step. Gold does not describe a query-processor design space.
- Gold gives no diagrams of the framework other than the serving page's Mermaid flowchart
  ([serving#Khung chung](serving/graphrag-retrievers-khi-nao-dung.md)); the underlying bronze survey pages are
  not summarised at component level beyond the two sentences cited above.

---

## KQ2. Retriever families: mechanism, graph requirement, when to use, cost

### Takeaway

Gold documents **three extended retriever families** built on top of plain vector search — hypothetical
question (fix the **input** to the comparison), graph-enhanced vector search (expand the **output** context),
global community summary (answer **global** questions) — plus a separate **reranking** step. A basic
vector/lexical retriever and a parent-child retriever are the baselines these extend; they are described in
gold only as baselines and as a lexical-graph pattern, not as full retriever pages.

### Cited Findings

#### Basic / Parent-Child (baseline)

- Baseline RAG = unstructured or semi-structured data, **vector embeddings**, ANN similarity search; GraphRAG =
  structured data with defined entities and relations, **knowledge graph** —
  [graphrag-tong-quan#GraphRAG so với baseline RAG](gold/knowledge-graphs/graphrag-tong-quan.md).
- Parent-child pattern shape: `Document –PART_OF– Parent Chunk –HAS_CHILD– Child Chunk`; Document node holds
  name + source, Chunk node holds text + vector embedding —
  [lexical-graph-patterns#Pattern parent-child](gold/knowledge-graphs/lexical-graph-patterns.md).
- Parent-child rule: split into large Parent Chunks then small Child Chunks; **embed the Child Chunks only** —
  Parent Chunks are not embedded because they are used to generate the answer, not for similarity search; the
  pattern is used in the **Parent-Child Retriever** —
  [lexical-graph-patterns#Pattern parent-child](gold/knowledge-graphs/lexical-graph-patterns.md).
- LangChain's Parent Document Retriever embeds only child chunks in the vector store and keeps parent chunks in
  memory; it finds top-K children and returns the corresponding parents —
  [advanced-retriever-techniques#Parent Document Retriever](gold/rag-retrieval/advanced-retriever-techniques.md).
- The same tension motivating parent-child: small chunks give precise vector meaning, but an LLM given only a
  too-small piece lacks context —
  [lexical-graph-patterns#Context chung](gold/knowledge-graphs/lexical-graph-patterns.md).

#### Hypothetical Question Retriever

- Required graph shape: **Lexical Graph with Hypothetical Questions** —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Mechanism: vector similarity between the question embedding and the chunk embedding is usually low; if
  question–chunk pairs exist, searching over the **question embeddings** gives much better results; embed the
  user question with the **same embedder** used for the hypothetical questions, take the `k` most similar
  questions and return their chunks —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Preprocessing/build: an LLM generates hypothetical questions the chunk can answer; the questions are embedded;
  the relation between each question and the chunk containing its answer is stored —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Returns: the Cypher pattern `MATCH (node)<-[:HAS_QUESTION]-(chunk) WITH chunk, max(score) AS score RETURN
  chunk.text …` deduplicates chunks by `max(score)` —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- When to use / cost: better vector-search results than question-to-chunk search (as in Basic Retriever,
  Parent-Child Retriever) **but** it needs preprocessing and **LLM call cost** to generate the questions —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Contrast with HyDE: both move question and text into the same vector region; hypothetical question generates
  **questions** to match the user question, HyDE generates a **hypothetical answer** (without using the
  grounding data) and matches it against real chunks; HyDE is a preprocessing-phase method and needs no
  particular graph shape —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).

#### Graph-Enhanced Vector Search

- Required graph shape: **Lexical Graph with Extracted Entities**; alternative names Graph + Vector, Augmented
  Vector Search — [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Mechanism: embed the question with the same embedder used at index time; vector similarity search over chunks
  takes the `k` most similar chunks; from those chunks a **traversal** fetches more context —
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Why: the biggest problem of basic GraphRAG is failing to find enough context, because context is scattered
  across many chunks the search never finds; linking the real entities across chunks and retrieving those
  relations together with vector search adds context and connects chunks through the entity network —
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Preprocessing/build: an LLM extracts entities and relations from the chunks; the triples are loaded into the
  graph — [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Four variants: (a) **entity disambiguation** (merge entities that mean the same real-world thing via entity
  linking); (b) **question-guided / schema-defined extraction** (guide the LLM with a schema or question set to
  reduce volume); (c) **entity embeddings** (embed entity/relation descriptions to drive vector search and
  traversal); (d) **ontology-driven traversal** (traverse by an ontology instead of hard-coding) —
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Cost/trade-off: richer context than plain vector search (Basic Retriever, Parent-Child Retriever) because
  traversal retrieves entity interactions; **preprocessing is expensive**; the returned context **can be much
  larger**, and the LLM must be able to process it —
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Related graph patterns also documented in gold: hierarchical (Document –PART_OF– Chunk plus
  HAS_CHAPTER/HAS_SECTION/HAS_SUBSECTION), sibling (`FIRST_CHUNK`/`NEXT_CHUNK`), extracted entities
  (`Chunk –HAS_ENTITY– Entity`, entities linked by extraction relations) —
  [lexical-graph-patterns#Sơ đồ graph pattern](gold/knowledge-graphs/lexical-graph-patterns.md).

#### Global Community Summary Retriever

- Required graph shape: **Lexical Graph with Extracted Entities and Community Summaries**; alternative names
  Microsoft GraphRAG, Global Retriever, Query Focused Summarization —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Mechanism: for a given community level, retrieve the **Community Summaries** and give them to the LLM; the
  default implementation **does not use vector search** to pick communities — it fetches the whole level
  (possibly in batches) —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Build: besides entity/relation extraction, build **hierarchical communities with Louvain or Leiden**; an LLM
  summarises the entities and relations of each community into a Community Summary —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- When to use: questions about the whole dataset that look for an overarching message rather than content in a
  few chunks — local patterns are not suited —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Cost/trade-off: the pattern is expensive to set up (entity & relationship extraction, community detection,
  community summarization); one must decide which tasks to hand to an LLM to keep preprocessing cost acceptable
  — [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Three variants: (a) **local retriever** starts with vector search over entity embeddings and traverses to
  chunks/communities; (b) vector search over **community summaries** first to pick a subgraph, then traverse down
  to entities/chunks; (c) **DRIFT** — multi-stage, first a generic/vector community search, then generate extra
  local questions, re-rank everything and use the results together —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Global questions as a class: RAG fails on questions like "what are the main topics in the dataset" because
  that is **query-focused summarization (QFS)**, not retrieval of specific data, and earlier QFS methods do not
  scale to RAG-sized text; GraphRAG builds a two-step graph index (entity knowledge graph, then pregenerated
  community summaries), each summary produces a **partial response**, and the partial responses are aggregated —
  [graphrag-global-questions#From Local to Global (Microsoft GraphRAG)](gold/rag-retrieval/graphrag-global-questions.md).
- Global-question evidence: on "sensemaking" global questions over about **1 million tokens**, GraphRAG was
  significantly better than ordinary RAG on **comprehensiveness** and **diversity** of the answer —
  [graphrag-global-questions#From Local to Global (Microsoft GraphRAG)](gold/rag-retrieval/graphrag-global-questions.md).
- Scattered-information alternatives: **StructRAG** picks the optimal structure for the task and restructures
  the source documents before reasoning (claims SOTA, strongest on hard cases); **LightRAG** embeds graph
  structure into indexing and retrieval with **two-level retrieval** (low-level + high-level), combines graph
  with vector, and adds an **incremental update** algorithm for fast-changing data —
  [graphrag-global-questions#StructRAG](gold/rag-retrieval/graphrag-global-questions.md),
  [graphrag-global-questions#LightRAG](gold/rag-retrieval/graphrag-global-questions.md).

#### Reranking (G-RAG, G-Retriever)

- **G-RAG**: a reranker based on graph neural networks placed **between the retriever and the reader**; it
  combines **connections between documents** with **semantics** via Abstract Meaning Representation (AMR)
  graphs to rank by context; it outperforms existing approaches with a **smaller computational footprint** —
  [graphrag-reranking#G-RAG: reranker GNN giữa retriever và reader](gold/rag-retrieval/graphrag-reranking.md).
- G-RAG evidence: using **PaLM 2 as the reranker performs significantly worse**, showing reranking still
  matters even when the reader is a large LLM —
  [graphrag-reranking#G-RAG: reranker GNN giữa retriever và reader](gold/rag-retrieval/graphrag-reranking.md).
- **G-Retriever**: treats retrieval on a textual graph as a **Prize-Collecting Steiner Tree** problem,
  introduces the **GraphQA** benchmark and **soft prompting** fine-tuning; reports better-than-baseline results
  on many tasks, scaling to large graphs and reducing hallucination —
  [graphrag-reranking#G-Retriever: truy xuất trên đồ thị chữ là Steiner Tree](gold/rag-retrieval/graphrag-reranking.md).
- Both address the same failure: retrieval returns candidates but not the right one —
  [graphrag-reranking#Key Takeaways](gold/rag-retrieval/graphrag-reranking.md).
- Non-graph reranking baseline in gold: Contextual Compression uses a Bi-Encoder for top-K and a **cross-encoder
  (Cohere)** to re-score, keeping the best chunks; the reranking model is applied only to the top K because
  scoring all chunks would be expensive —
  [advanced-retriever-techniques#Contextual Compression Retriever (Reranking)](gold/rag-retrieval/advanced-retriever-techniques.md).

### Inferences

- The three extended families are complementary, not interchangeable: gold's own takeaway is that
  hypothetical question fixes the **input** side of the match, graph-enhanced vector search fixes the
  **output** context, and community summary fixes **global** questions
  ([graphrag-retrievers#Key Takeaways](gold/rag-retrieval/graphrag-retrievers.md)). A user story should treat
  them as three independent switches keyed on (match failure / scattered context / global question), not as a
  single ranked list.
- All three extended families, plus G-RAG, assume an LLM in the build or ranking path. A user story for a
  no-LLM-build vault must treat that assumption as an explicit constraint to satisfy or waive (see KQ5).
- Reranking in gold is a **post-retrieval** step, and the vault already has a non-LLM ranking stage (RRF + PPR,
  see KQ3); gold's rerankers are graph/semantic re-scorers, a different layer.

### Gaps

- Gold has **no retriever page for "Basic Retriever"**: it is only named as the baseline in
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md),
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md) and
  [lexical-graph-patterns#Context chung](gold/knowledge-graphs/lexical-graph-patterns.md). The bronze source
  `bronze/graphrag-retrieval-strategies/` does **not** contain a "Basic Retriever" file, so gold's silence here
  cannot be filled from the vault's own bronze layer for that page.
- Gold does not give numeric values for `k` (number of chunks/questions), the number of hypothetical questions
  per chunk, the community `level` to use, or traversal depth/hop count. The only numbers in gold are the
  AWS accuracy pair and the 1-million-token global-question scale (see KQ4).
- Gold does not give cost figures (token counts, dollar cost, latency) for any retriever; it says only
  "preprocessing is expensive", "LLM call cost", "smaller computational footprint", "expensive to set up".
- Gold does not state which retriever is best on which benchmark; the only comparative numbers are the global
  QFS result (comprehensiveness/diversity) and the AWS accuracy pair.

---

## KQ3. Decision rule "when to use which", and where reranking/organizer sits

### Takeaway

Gold states the decision rule as a **question-shape × graph-cost** table: pick the cheapest retriever whose
assumption matches the question (clear in-chunk content → basic/parent-child; poor question–chunk vector match
→ hypothetical question; scattered multi-chunk context → graph-enhanced vector; whole-dataset synthesis →
global community summary; candidates retrieved but wrong → rerank). Reranking is not a retriever; it is the
**organizer** stage between retrieval and generation.

### Cited Findings

- The serving table is gold's explicit "when to use" rule —
  [serving#Bảng chọn](serving/graphrag-retrievers-khi-nao-dung.md):

  | Retriever | Yêu cầu graph | Dùng khi | Đánh đổi |
  | --- | --- | --- | --- |
  | Basic / Parent-Child | Lexical Graph (parent-child) | câu hỏi trỏ tới nội dung rõ ràng trong chunk | đơn giản nhất; ngữ cảnh có thể thiếu |
  | Hypothetical Question | Lexical Graph with Hypothetical Questions | vector similarity giữa câu hỏi và chunk thấp | cần LLM sinh câu hỏi cho từng chunk |
  | Graph-Enhanced Vector Search | Lexical Graph with Extracted Entities | cần ngữ cảnh rải rác nhiều chunk, nối qua entity | preprocessing đắt; ngữ cảnh trả về có thể rất lớn |
  | Global Community Summary | Lexical Graph + community summaries | câu hỏi **toàn cục** (tổng hợp chủ đề cả tập dữ liệu) | dựng tốn công nhất (entity + Louvain/Leiden + LLM tóm tắt) |
  | Reranking (G-RAG / G-Retriever) | graph + AMR / Steiner Tree | truy xuất được nhưng kết quả chưa phải cái cần | thêm một bước tính toán giữa retriever và reader |

- Gold's per-retriever "when" statements that the table condenses: hypothetical question is for when
  question-to-chunk similarity is low
  ([graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md));
  graph-enhanced vector search is for scattered context that plain vector search misses
  ([graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md)); global
  community summary is for whole-dataset questions where local patterns are not suited
  ([graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md)).
- Gold's own plain-language decision order (1→5): plain question with content in one passage → ordinary vector
  search (or parent-child for enough context); question that does not match the passage directly → pre-generate
  the questions each passage answers and compare question to question; question needing scattered context →
  vector-search the passage then **walk the graph**; question about the **whole** vault → community summaries,
  each contributing a part; results retrieved but messy → **rerank** with graph or LLM before answering —
  [serving#Từng bước bằng lời thường](serving/graphrag-retrievers-khi-nao-dung.md).
- Reranking placement: the survey framework's **organizer** sits between retriever and generator
  ([graphrag-surveys#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)](gold/rag-retrieval/graphrag-surveys.md);
  [serving#Khung chung](serving/graphrag-retrievers-khi-nao-dung.md)); G-RAG is described as "giữa retriever
  và reader" ([graphrag-reranking#G-RAG: reranker GNN giữa retriever và reader](gold/rag-retrieval/graphrag-reranking.md)).
- Gold's contrast between the two rerankers: G-RAG re-ranks an existing candidate set; G-Retriever **selects**
  the candidate set by optimisation on the graph —
  [graphrag-reranking#Liên kết](gold/rag-retrieval/graphrag-reranking.md).

### Inferences

- The decision rule is a **cascade with cost as the tiebreaker**: start from the cheapest assumption
  (content is in one chunk), and only pay for LLM preprocessing or community building when the question shape
  forces it. Gold's table lists the trade-off column explicitly, so a user story can encode it as
  "question-shape classifier → retriever choice → budget check".
- Reranking/organizer is a **separate stage with its own failure mode** ("retrieved but not the one needed"),
  so it should be a distinct module in a user story, not a flag on the retriever.

### Gaps

- Gold does not give a **quantified threshold** for "vector similarity is low" (the trigger for hypothetical
  question), nor a decision procedure for choosing the community `level`, nor a rule for when reranking pays
  for its extra compute. The bronze reference pages for the three retrievers carry the same qualitative
  "Usage" text and also no thresholds
  (`bronze/graphrag-retrieval-strategies/Hypothetical Question Retriever.md`,
  `Graph-Enhanced Vector Search.md`, `Global Community Summary Retriever.md`).
- Gold does not state how the retriever choice interacts with the query-processor stage (e.g. whether entity
  extraction at query time can substitute for hypothetical questions). It only says the query processor matches
  the question to graph nodes
  ([serving#Khung chung](serving/graphrag-retrievers-khi-nao-dung.md)).
- Gold does not define the organizer's contract (input candidate list, output order, budget) beyond the one
  placement sentence.

---

## KQ4. Costs and trade-offs stated in gold

### Takeaway

Gold states costs **qualitatively, per retriever**, never as numbers: hypothetical question costs LLM calls to
generate questions; graph-enhanced vector search costs LLM entity/relation extraction and can return much more
context than the LLM can handle; global community summary costs entity extraction + Louvain/Leiden + LLM
summarisation and is the most expensive to build; reranking adds one compute step between retriever and reader
but G-RAG claims a smaller footprint than existing methods. The only hard numbers in gold are an AWS accuracy
pair (90% vs 67.5%) and a ~1M-token global-question scale.

### Cited Findings

- Hypothetical question: "requires more pre-processing effort and **cost in LLM calls** for the question
  generation" —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Graph-enhanced vector search: "**preprocessing is expensive**; the context returned by the traversal can be
  much larger, which the LLM needs to be able to process" —
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md).
- Global community summary: setup effort "quite high" because of the number of steps (entity & relationship
  extraction, community detection, community summarisation); one must decide which tasks go to an LLM "to keep
  the **pre-processing cost** acceptable" —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Global retriever is the heaviest of the three: "dựng pattern tốn công (entity & relationship extraction,
  community detection, community summarization)" —
  [graphrag-retrievers#Key Takeaways](gold/rag-retrieval/graphrag-retrievers.md).
- Reranking cost: G-RAG "outperforms state-of-the-art approaches while having **smaller computational
  footprint**"; G-Retriever scales to large graphs and reduces hallucination —
  [graphrag-reranking#G-RAG: reranker GNN giữa retriever và reader](gold/rag-retrieval/graphrag-reranking.md),
  [graphrag-reranking#G-Retriever: truy xuất trên đồ thị chữ là Steiner Tree](gold/rag-retrieval/graphrag-reranking.md).
- Non-graph reranking cost: reranking with a cross-encoder is applied only to the top-K chunks because scoring
  all chunks would be "terribly expensive in time and money/computation" —
  [advanced-retriever-techniques#Contextual Compression Retriever (Reranking)](gold/rag-retrieval/advanced-retriever-techniques.md).
- GraphRAG-side cost/scale caveats: GraphRAG is only as good as the knowledge graph's quality; scaling is
  harder as data and graph size grow, and more nodes/links make multi-hop traversal and retrieval slower;
  building and maintaining it needs NLP, entity recognition, graph database and schema design expertise plus
  data modelling and ETL effort —
  [graphrag-tong-quan#Hạn chế](gold/knowledge-graphs/graphrag-tong-quan.md).
- Benchmark numbers that gold does contain: AWS study quoted in gold reports **GraphRAG 90 percent** vs
  traditional RAG **67.5 percent** accuracy (counting "correct" and "acceptable" answers) on complex real
  questions — [graphrag-tong-quan#Lợi ích](gold/knowledge-graphs/graphrag-tong-quan.md); Microsoft's
  global-sensemaking test used about **1 million tokens** —
  [graphrag-global-questions#From Local to Global (Microsoft GraphRAG)](gold/rag-retrieval/graphrag-global-questions.md).
- Cost-adjacent gold fact for keyword vs vector: a separate TreeSearch gold page reports FTS5 (BM25) query
  **0.9 ms** vs embedding **199.7 ms** and index **0.1 s** vs **22.8 s**, with Recall@5 **0.5514 vs 0.4259** —
  but that is a third-party benchmark about TreeSearch, not about the GraphRAG retrievers in this note —
  [treesearch-fts5-vs-embeddings](gold/rag-retrieval/treesearch-fts5-vs-embeddings.md).

### Inferences

- Gold's cost model is **build-time vs per-query**: hypothetical question and global community summary push
  cost into preprocessing (one-time but LLM-heavy), graph-enhanced vector search pushes cost into both
  preprocessing and per-query context size, and reranking pushes cost into per-query compute. A user story can
  use that split to place budget checks at the right stage.
- The "context returned can be much larger" trade-off of graph traversal is the natural pairing with a
  reranking/organizer stage; gold presents them as separate decisions, not as one.

### Gaps

- **Gold không ghi** any monetary cost, token count, latency, or throughput for any GraphRAG retriever. All
  cost statements are qualitative adjectives.
- **Gold không ghi** the AWS study's sample size, dataset, or date beyond the blog citation; the 90/67.5 pair
  is reported as a single headline number
  ([graphrag-tong-quan#Lợi ích](gold/knowledge-graphs/graphrag-tong-quan.md)).
- **Gold không ghi** how the 1-million-token figure was measured (token accounting method, model) —
  [graphrag-global-questions#From Local to Global (Microsoft GraphRAG)](gold/rag-retrieval/graphrag-global-questions.md).
- **Gold không ghi** any cost comparison between G-RAG and G-Retriever, or between reranking and not reranking.

---

## KQ5. Applicability to the Markdown vault (graph from gold `## Liên kết` / `## Liên quan`, content = gold articles)

### Takeaway

Of gold's families, the vault's existing retrieval tool already implements the **graph-enhanced vector search
shape** (vector entry points + traversal over typed edges + ranking), and its `global` strategy is an
**approximation of the global community summary** using article summaries instead of Louvain/Leiden communities.
The hypothetical-question family is the natural fit for the vault's "question wording ≠ heading wording"
problem but needs LLM-generated questions per section, which the vault's current spec puts **out of scope**.
Parent-child maps onto gold articles/sections but is not currently built; basic vector-only retrieval is not
applicable because the vault's tool is graph-first. Gold does **not** state any of this mapping explicitly —
the mapping below is inference from gold's graph-shape requirements plus the vault's own spec, and the
explicitly-flagged spec facts are not gold.

### Cited Findings (gold)

- What the vault's graph is, from the vault's own spec (not gold): nodes are **articles** (`topic/slug`) and
  **sections** (`topic/slug#heading`); section edges come only from `## Liên kết` and keep the relation name
  from a 13-name vocabulary; article edges come only from `## Liên quan` as untyped `RELATED`; article ↔ section
  membership comes from headings; meta headings (`Liên kết`, `Key Takeaways`, `Liên quan`, `Nguồn`) are not
  nodes — `specs/002-kb-graph-retrieval/data-model.md`.
- The vault's graph contains no extracted entities: the spec's Out of Scope lists "Trích thực thể từ văn bản
  gold bằng LLM" and "Community detection và tóm tắt cộng đồng kiểu Microsoft GraphRAG (global search)" —
  `specs/002-kb-graph-retrieval/spec.md`.
- Graph-enhanced vector search's requirement is a **Lexical Graph with Extracted Entities** and it works by
  vector search on chunks then traversal to add entity context —
  [graphrag-retrievers#Graph-Enhanced Vector Search](gold/rag-retrieval/graphrag-retrievers.md). Gold's
  extracted-entities pattern is `Document –PART_OF– Chunk –HAS_ENTITY– Entity`, entities linked by extraction
  relations —
  [lexical-graph-patterns#Pattern extracted entities](gold/knowledge-graphs/lexical-graph-patterns.md).
- Hypothetical question's requirement is a **Lexical Graph with Hypothetical Questions** plus LLM-generated
  questions per chunk —
  [graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Global community summary's requirement is entity extraction **plus** hierarchical communities (Louvain/Leiden)
  **plus** LLM community summaries —
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md).
- Parent-child's requirement is a parent/child chunk split with only child chunks embedded —
  [lexical-graph-patterns#Pattern parent-child](gold/knowledge-graphs/lexical-graph-patterns.md).
- The vault's articles are the retrieval **content** (text is read verbatim from gold, never rewritten or
  summarised) — `specs/002-kb-graph-retrieval/research.md` (R6) and `data-model.md`.

### Inferences

- **Graph-enhanced vector search — applicable, and already the vault's core.** The vault has vector entry
  points over sections plus typed section edges (`## Liên kết`) and article edges (`## Liên quan`) and a
  traversal+reranking stage, which is structurally the same shape gold requires; the difference is that the
  vault's "entities" are its sections/articles, not LLM-extracted entities. Gold does not state that a
  section-link graph is a valid substitute for extracted entities, so this equivalence is inference, not gold.
- **Hypothetical question — applicable in principle, blocked by an explicit scope decision.** The vault's
  known weakness is that a question paraphrased differently from the heading is missed (gold's trigger for
  hypothetical question: "vector similarity giữa câu hỏi và chunk thấp" —
  [serving#Bảng chọn](serving/graphrag-retrievers-khi-nao-dung.md)); but the spec puts LLM entity extraction
  from gold text out of scope and the tool is required not to call an LLM at all
  (`specs/002-kb-graph-retrieval/plan.md` Constraints: "không gọi LLM"). A user story would have to add an
  LLM preprocessing step or waive the family.
- **Global community summary — partially present as a cheap substitute.** The vault's `global` strategy adds
  the articles whose **article summary** best matches the question to the default results, and the spec says
  this "nhại lớp community summary của GraphRAG global"; the same spec says `_master-index` and `_index`
  already play the global-summary role and that real community detection is out of scope
  (`specs/002-kb-graph-retrieval/spec.md`, FR-010; `research.md` R4 "Đã bỏ"). Gold's mechanism (Louvain/Leiden
  + LLM summaries, partial responses aggregated) is therefore **not** implemented.
- **Parent-child — applicable as a chunking/policy change, not currently built.** Gold articles have natural
  parent/child structure (article → sections), and gold's rule "embed the small unit, return the large unit"
  would map to embedding sections and returning article context; the vault's tool currently embeds sections and
  returns section text only (`specs/002-kb-graph-retrieval/data-model.md`, Hit.text).
- **Basic vector-only — not applicable to this vault as a standalone answer.** Gold presents it as the
  baseline that GraphRAG improves on
  ([graphrag-tong-quan#GraphRAG so với baseline RAG](gold/knowledge-graphs/graphrag-tong-quan.md)); the vault's
  tool is required to use the graph and its entry points are keyword+vector seeds, not a pure vector search.
- **Reranking (G-RAG / G-Retriever) — not applicable as specified.** Both need either AMR graphs or a
  Prize-Collecting Steiner Tree formulation over a textual graph
  ([graphrag-reranking](gold/rag-retrieval/graphrag-reranking.md)); the vault's graph is article/section links
  and its spec removed a `rerank` strategy after measurement (FR-010 note in `spec.md`). Gold does not state
  how either method would be adapted to an article/section link graph.

### Gaps

- **Gold không ghi** any mapping from GraphRAG retriever families onto a Markdown vault, onto `## Liên kết` /
  `## Liên quan` headings, or onto gold articles/sections. Every applicability statement in this section is
  inference from gold's graph-shape requirements plus the vault's own spec; the spec is not gold.
- **Gold không ghi** whether typed section links can stand in for `HAS_ENTITY` edges, or whether an
  article/section membership edge can stand in for `PART_OF`/`HAS_CHILD`.
- **Gold không ghi** any implementation of hypothetical-question or community-summary retrieval for a vault of
  Markdown articles; the existing implementations gold names are LangChain MultiVector, Microsoft GraphRAG and
  Neo4j LLM Knowledge Graph Builder with GDS
  ([graphrag-retrievers#Hypothetical Question Retriever](gold/rag-retrieval/graphrag-retrievers.md),
  [graphrag-retrievers#Global Community Summary Retriever](gold/rag-retrieval/graphrag-retrievers.md)).
- The vault's own measurements (recall by strategy, timings, model choice) live in
  `specs/002-kb-graph-retrieval/` and `reports/kbgraph-*.md`; they are **not** gold and are not used as gold
  facts in this note.

---

## Story-ready summary (for the report writer)

1. **Pipeline (gold):** query processor → retriever → organizer (reranking) → generator, over a data source
   that is a knowledge graph; equivalently Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced
   Generation. Cite: `graphrag-surveys`, `graphrag-tong-quan#Cách GraphRAG hoạt động`, `serving#Khung chung`.
2. **Three extended retrievers (gold):** hypothetical question (fix the input match; needs LLM-generated
   questions per chunk), graph-enhanced vector search (vector search then graph traversal for scattered context;
   needs LLM-extracted entities), global community summary (Louvain/Leiden communities + LLM summaries; for
   whole-dataset questions). Cite: `graphrag-retrievers`, `graphrag-global-questions`.
3. **Decision rule (gold):** question shape first, graph-build cost second; reranking is the organizer stage
   for "retrieved but wrong". Cite: `serving#Bảng chọn`, `serving#Từng bước bằng lời thường`,
   `graphrag-reranking`.
4. **Costs (gold):** qualitative only — LLM preprocessing (hypothetical questions, entity extraction, community
   summarisation), larger returned context (traversal), extra compute (reranking); no numbers except AWS
   90/67.5 and the ~1M-token global test. Cite: `graphrag-retrievers`, `graphrag-reranking`,
   `graphrag-tong-quan#Lợi ích`, `graphrag-tong-quan#Hạn chế`.
5. **Vault fit:** graph-enhanced vector search is the implemented shape; global is approximated by article
   summaries; hypothetical question is the right family for the paraphrase problem but conflicts with the
   no-LLM-build constraint; parent-child is a viable chunking policy; G-RAG/G-Retriever are not adapted by
   gold to this graph. Gold is silent on the mapping — flagged as inference, with the vault spec cited
   separately as non-gold.
