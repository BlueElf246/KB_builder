---
doc_id: robert-mcdermott-ai-knowledge-graph
title: "robert-mcdermott/ai-knowledge-graph: AI Powered Knowledge Graph Generator"
bronze: "bronze/robert-mcdermottai-knowledge-graph AI Powered Knowledge Graph Generator.md"
bronze_sha1: c5e99fd65fbc
source_url: https://github.com/robert-mcdermott/ai-knowledge-graph
doc_type: repo
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-11-20
---

# robert-mcdermott/ai-knowledge-graph: AI Powered Knowledge Graph Generator

README of a Python tool that uses any OpenAI-compatible LLM to extract typed Subject-Predicate-Object triples from unstructured text, standardize entities, infer extra edges, and render an interactive self-contained HTML knowledge graph. Optional `graph-chat` answers questions from the graph with cited facts and `graph-serve` provides a local web UI.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | AI Powered Knowledge Graph Generator | L11-24 | prose, table | Text → LLM → SPO triplets → interactive graph; companion commands `graph-chat` and `graph-serve`; links to 5 live examples (Industrial Revolutions, Marie Curie, Apollo Program, Coffee supply chain, La Alhambra in Spanish). | [[ai-knowledge-graph-generator#Tổng quan]] |
| s2 | Features | L25-37 | prose | 10 features: any text input (.txt/.md/.rst/.pdf/.docx, any language, sentence-boundary chunking), typed extraction with 9 entity types and source sentence, entity standardization, capped traceable inference, exports JSON/CSV/GraphML/Cypher, chat, web UI, HTML explorer, robust LLM client, any OpenAI-compatible endpoint. | [[ai-knowledge-graph-generator#Tính năng]] |
| s3 | Requirements | L38-44 | prose | Python 3.11+; core deps `networkx`, `jinja2`, `requests`; extras `[web]`, `[pdf]`, `[docx]`, `[all]`; an OpenAI-compatible endpoint (local Ollama works) except for exploring samples. | [[ai-knowledge-graph-generator#Yêu cầu]] |
| s4 | Quick Start | L45-46 | (sub-sections only) | Groups steps 1-4 and Development. | [[ai-knowledge-graph-setup-config#Quick start]] |
| s5 | Quick Start › 1. Install | L47-56 | code:shell, prose | `git clone` + `uv sync --extra web` (or `pip install -e ".[web]"`), which creates `generate-graph`, `graph-chat`, `graph-serve`; use `uv run` prefix or activate env. | [[ai-knowledge-graph-setup-config#Quick start]] |
| s6 | Quick Start › 2. Explore the sample graphs | L57-68 | code:shell, prose | `graph-serve --graphs data/samples --open` browses 5 samples without a model (Ask panel and New graph need one); `generate-graph --from-json` renders a sample statically. | [[ai-knowledge-graph-setup-config#Quick start]] |
| s7 | Quick Start › 3. Generate a graph from your own text | L69-78 | code:shell, prose | Edit `config.toml`, run `generate-graph --input ... --output knowledge_graph.html`; writes `.html`, `.json`, `.meta.json`; keep personal config in git-ignored `config-working.toml`; `python generate-graph.py` works without install. | [[ai-knowledge-graph-setup-config#Quick start]] |
| s8 | Quick Start › 4. Ask the graph questions | L79-84 | code:shell | `graph-chat knowledge_graph.json "How did the steam engine change cities?"`. | [[ai-knowledge-graph-setup-config#Quick start]] |
| s9 | Quick Start › Development | L85-93 | code:shell | `uv sync --extra dev --extra web`, `pytest -q` (170 tests, no LLM), `ruff check`, `scripts/build_docs.py` rebuilds GitHub Pages. | [[ai-knowledge-graph-setup-config#Quick start]] |
| s10 | Configuration | L94-163 | code:toml, prose | Full default `config.toml` with sections `[llm]`, `[extraction]`, `[chunking]` (500/50), `[standardization]`, `[inference]`, `[query]`, `[visualization]`; only `model` and `base_url` required; rule-based inference off by default because it produced ~70 % of edges. | [[ai-knowledge-graph-setup-config#Cấu hình config.toml]] |
| s11 | Configuration › Provider examples | L164-185 | code:toml | `[llm]` blocks for OpenAI (`gpt-4.1-mini`), Google Gemini OpenAI-compatible endpoint (`gemini-2.5-flash`), and LM Studio/vLLM/LiteLLM on localhost:1234. | [[ai-knowledge-graph-setup-config#Ví dụ provider]] |
| s12 | Configuration › A note on reasoning models | L186-189 | prose | DeepSeek, Qwen3, gpt-5, o-series spend `max_tokens` on hidden reasoning; generator detects `finish_reason = "length"` and aborts; fix with 16k–32k tokens, lower `reasoning_effort`, smaller chunks, or `--continue-on-error`. | [[ai-knowledge-graph-setup-config#Reasoning model]] |
| s13 | Command Line Options | L190-205 | prose | 14 `generate-graph` flags: `--input`, `--output`, `--config`, `--debug/--verbose`, `--quiet`, `--no-standardize`, `--no-inference`, `--continue-on-error`, `--from-json`, `--no-cache`, `--library-path`, `--export`, `--test`. | [[ai-knowledge-graph-setup-config#Tham số dòng lệnh]] |
| s14 | Command Line Options › Usage messages (--help) | L206-267 | code:text | Full `--help` of `generate-graph`, `graph-chat` (`graph`, `question`, `--json`, `--no-facts`) and `graph-serve` (`--graphs`, `--host` default 127.0.0.1 no auth, `--port` 8008, `--open`). | [[ai-knowledge-graph-setup-config#Tham số dòng lệnh]] |
| s15 | Command Line Options › Example Run | L268-349 | code:shell, code:text | Industrial-revolution run with gemma4 via Ollama (~20 s): 3 chunks → 152 triples → standardization to 145 triples/133 entities → 48 inferred edges by method → 189 triples, 133 nodes, 13 Louvain communities. | [[ai-knowledge-graph-setup-config#Ví dụ chạy]] |
| s16 | Chat with your graph (optional) | L350-361 | code:shell, prose | `graph-chat` finds mentioned entities, retrieves subgraph + shortest paths, answers only from those facts, lists facts marked extracted (with sentence) or inferred (with method); `[query]` tuning; `--json`. | [[ai-knowledge-graph-generator#Hỏi đáp trên graph (graph-chat)]] |
| s17 | Local web interface (optional) | L362-381 | code:shell, prose | `graph-serve` lists graphs, opens explorer, Ask panel with cited facts, New graph form (paste/upload, same pipeline, one job at a time); binds 127.0.0.1:8008, no auth, only touches graphs dir. | [[ai-knowledge-graph-generator#Giao diện web (graph-serve)]] |
| s18 | Sample corpus | L382-401 | table, code:shell, prose | 5 samples in `data/samples/` with domain and what each exercises; generated with `deepseek-v4.1-flash` (`use_llm_for_entities = false`); used as regression fixtures in `tests/test_samples.py`; `build_docs.py` writes ~100 KB pages. | [[ai-knowledge-graph-generator#Bộ mẫu]] |
| s19 | Output files | L402-421 | code:json, prose | JSON triple format (subject, predicate, object, types, source sentence, chunk); `.meta.json` community names; GraphML/Cypher (`:Entity` + type labels)/CSV exports; inferred triples have `inferred`, `method`, `via`; re-render via `--from-json` or `json_to_html.py`. | [[ai-knowledge-graph-generator#File đầu ra]] |
| s20 | How It Works | L422-445 | prose | Pipeline: chunking → SPO extraction in parallel → entity standardization (rule + optional LLM, predicate tense, self-loops) → inference (llm_bridge, llm_hub, llm_within, taxonomy, optional transitive/lexical, priority order, cap `max_inferred_ratio`) → visualization (centrality, Louvain, LLM naming) → output; disk cache. | [[ai-knowledge-graph-generator#Pipeline hoạt động]] |
| s21 | Visualization Features | L446-464 | prose | Self-contained offline HTML: click-to-explore details panel, entity type shapes/filter, provenance, named communities, path finder, search `/` + `#node=` links, communities panel, collapsed parallel edges, title case, edge label modes, centrality node size, solid vs dashed edges, PNG/JSON/CSV export, physics freeze >300 nodes, themes. | [[ai-knowledge-graph-generator#Trình xem trực quan]] |
| s22 | Project Layout | L465-501 | code:text | Repo tree: `config.toml`, `generate-graph.py`, `json_to_html.py`, `data/samples`, `docs/`, `tests/`, `src/knowledge_graph/` modules (config, entity_standardization, exports, query, server, llm, main, text_utils, visualization, prompts, templates). | [[ai-knowledge-graph-generator#Cấu trúc repo]] |
| s23 | Troubleshooting | L502-508 | prose | 5 issues: `finish_reason='length'`, gpt-5/o-series rejecting `max_tokens`/`temperature`, missing `pypdf` (scanned PDFs need OCR), cache misses after any config change (delete `.kg-cache/`), fragmented graph (enable inference, lower temperature). | [[ai-knowledge-graph-setup-config#Xử lý sự cố]] |
