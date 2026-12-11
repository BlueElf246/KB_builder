---
topic: knowledge-graphs
sources: [robert-mcdermott-ai-knowledge-graph#s4-s15, robert-mcdermott-ai-knowledge-graph#s23]
updated: 2026-12-02
---

# AI Knowledge Graph Generator — cài đặt, cấu hình và CLI

Hướng dẫn vận hành công cụ `ai-knowledge-graph`: cài bằng `uv`/`pip`, file `config.toml` đầy đủ với giá trị mặc định, cấu hình theo provider, lưu ý cho reasoning model, toàn bộ tham số dòng lệnh của `generate-graph`, `graph-chat`, `graph-serve`, một lần chạy mẫu và các lỗi thường gặp. Kiến trúc và tính năng xem [[ai-knowledge-graph-generator]].

## Quick start   ^[robert-mcdermott-ai-knowledge-graph#s4-s9]

**1. Cài đặt**

```shell
git clone https://github.com/robert-mcdermott/ai-knowledge-graph.git
cd ai-knowledge-graph
uv sync --extra web            # or: pip install -e ".[web]"
```

`uv sync` tạo môi trường và các lệnh `generate-graph`, `graph-chat`, `graph-serve`; thêm tiền tố `uv run` hoặc activate môi trường. Dùng pip thì bỏ `uv run`.

**2. Xem graph mẫu (không cần LLM)**

```shell
uv run graph-serve --config config.toml --graphs data/samples --open
```

Mở library với 5 graph mẫu trong `data/samples/`. Duyệt không cần model; panel **Ask** và form **New graph** dùng model trong `config.toml`. Render một mẫu thành trang tĩnh:

```shell
uv run generate-graph --from-json data/samples/marie-curie.json --output marie-curie.html
```

**3. Sinh graph từ văn bản của bạn** — sửa `config.toml` (tên model, endpoint, API key), rồi:

```shell
uv run generate-graph --input your_text_file.txt --output knowledge_graph.html
```

Ghi ra `knowledge_graph.html` (trang tương tác tự chứa), `knowledge_graph.json` (triplet) và `knowledge_graph.meta.json` (tên community). Để cấu hình cá nhân trong file git bỏ qua, ví dụ `config-working.toml`, và truyền qua `--config`. Từ checkout chưa cài: `python generate-graph.py` chạy y hệt.

**4. Hỏi graph**

```shell
uv run graph-chat knowledge_graph.json "How did the steam engine change cities?"
```

**Development**

```shell
uv sync --extra dev --extra web   # or: pip install -e ".[dev,web]"
uv run pytest -q                  # 170 tests, no LLM needed
uv run ruff check .
python scripts/build_docs.py      # rebuild the GitHub Pages site from data/samples
```

## Cấu hình config.toml   ^[robert-mcdermott-ai-knowledge-graph#s10]

File TOML (`config.toml` mặc định, hoặc `--config other.toml`). Mọi key trừ `model` và `base_url` đều tuỳ chọn; giá trị bên dưới là mặc định.

```toml
[llm]
model = "gemma3"                 # any model name your endpoint accepts
api_key = "sk-1234"              # or "env:OPENAI_API_KEY" to read it from the environment
base_url = "http://localhost:11434/v1/chat/completions"  # any OpenAI-compatible chat completions URL
max_tokens = 32768               # reasoning models need a large budget, see note below
temperature = 0.2                # omit for models that only accept the default (e.g. gpt-5)
#reasoning_effort = "low"        # passed through to servers/models that support it
#timeout = 300                   # seconds per request
#max_retries = 3                 # retries on 429/5xx/connection errors
#token_param = "auto"            # auto-switches to max_completion_tokens for newer OpenAI models
#json_mode = false               # request response_format = json_object
#concurrency = 4                 # chunks extracted in parallel
#cache_dir = ".kg-cache"         # cache LLM replies; re-running the same input is free ("" disables, or --no-cache)
#[llm.extra_body]                # arbitrary extra request fields, e.g. Ollama's think switch (keep last in [llm])
#think = false
#[llm.extra_headers]             # extra HTTP headers, e.g. OpenRouter attribution

[extraction]
language = "auto"                # e.g. "Chinese" to get entity names and predicates in Chinese

[chunking]
chunk_size = 500                 # target words per chunk; chunks end on sentence boundaries
overlap = 50                     # words of trailing sentences repeated in the next chunk

[standardization]
enabled = true                   # merge case / stop-word / plural variants of the same entity
use_llm_for_entities = true      # extra LLM pass that groups remaining variants (one call)
#merge_word_subsets = false      # aggressive merging by shared words ("steam engine factories" -> "steam engine")

[inference]
enabled = true                   # master switch
use_llm_for_inference = true     # master switch for the LLM methods below
#llm_bridge = true               # link every isolated component to the main graph
#max_bridge_components = 20      # ...for up to this many components, batched
#bridge_groups_per_call = 5
#llm_hub = true                  # well-known relationships among the most central entities
#hub_entities = 25
#hub_max_new = 25
#taxonomy = true                 # rule: "quantum computing" is a "computing" (deterministic)
apply_transitive = false         # rule: A->B->C => A->C for transitive predicate families only
#transitive_predicate_groups = ["is a", "part of", "located in", "led to"]
#transitive_max_hub_degree = 10  # never chain through nodes with more connections than this
#transitive_max_per_subject = 5
#lexical = false                 # rule: "related to" edges for names sharing a word (noisy)
#lexical_min_word_length = 5
#max_inferred_ratio = 0.5        # cap inferred edges at this fraction of extracted edges

[query]                          # used by the optional graph-chat command
hops = 2                         # neighbourhood radius around the entities a question mentions
max_triples = 150                # facts sent to the model per question
max_seed_entities = 8
history_turns = 3                # previous Q&A pairs kept for follow-up questions

[visualization]
edge_smooth = false              # or "dynamic", "continuous", "curvedCW", ... (true = "continuous")
name_communities = true          # ask the LLM for a short name per community (one call)
show_inferred = true             # whether inferred (dashed) relationships are visible when the page opens
theme = "light"                  # initial theme: "light" or "dark"
edge_labels = "all"              # initial edge label mode: "all", "selection" or "none"
title_case = true                # show "Steam Engine" for the entity "steam engine" (ids are unchanged)
collapse_parallel_edges = true   # draw one edge per node pair with a "+N" badge; all predicates stay in the tooltip
```

- Suy luận theo rule (`apply_transitive`, `lexical`) mặc định tắt vì khi thử nghiệm nó sinh khoảng **70 %** tổng số cạnh và che mất quan hệ thực sự có trong văn bản.
- File override cục bộ `config-*.toml` và `config.local.toml` được git bỏ qua.

## Ví dụ provider   ^[robert-mcdermott-ai-knowledge-graph#s11]

```toml
# OpenAI
[llm]
model = "gpt-4.1-mini"
api_key = "env:OPENAI_API_KEY"
base_url = "https://api.openai.com/v1/chat/completions"

# Google Gemini (OpenAI-compatible endpoint)
[llm]
model = "gemini-2.5-flash"
api_key = "env:GEMINI_API_KEY"
base_url = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"

# LM Studio / vLLM / LiteLLM proxy (any OpenAI-compatible server)
[llm]
model = "your-model-name"
api_key = "not-needed"
base_url = "http://localhost:1234/v1/chat/completions"
```

## Reasoning model   ^[robert-mcdermott-ai-knowledge-graph#s12]

DeepSeek, Qwen3, gpt-5 và o-series "nghĩ" trước khi trả lời, và phần reasoning ẩn đó bị tính vào `max_tokens`. Ngân sách nhỏ thì model có thể tiêu hết vào reasoning và **không trả lời gì**. Generator phát hiện trường hợp này (`finish_reason = "length"`) và dừng kèm giải thích thay vì âm thầm sinh graph rỗng. Cách xử lý: đặt `max_tokens` 16k–32k, hạ `reasoning_effort`, dùng chunk nhỏ hơn, hoặc `--continue-on-error` để bỏ qua chunk lỗi và chấp nhận graph không đầy đủ.

## Tham số dòng lệnh   ^[robert-mcdermott-ai-knowledge-graph#s13-s14]

| Flag | Ý nghĩa |
| --- | --- |
| `--input PATH [PATH ...]` | File/thư mục đầu vào: text (`.txt`, `.md`, `.rst`), `.pdf` (extra `[pdf]`), `.docx` (extra `[docx]`). Nhiều input thì mỗi triplet gắn `document` |
| `--output FILE` | File HTML đầu ra (mặc định `knowledge_graph.html`) |
| `--config FILE` | File cấu hình (mặc định `config.toml`) |
| `--debug` / `--verbose` | In debug, gồm phản hồi LLM thô và các lần merge chuẩn hoá |
| `--quiet` | Chỉ cảnh báo và lỗi (vẫn in tóm tắt cuối) |
| `--no-standardize` | Tắt chuẩn hoá thực thể |
| `--no-inference` | Tắt suy luận quan hệ |
| `--continue-on-error` | Bỏ qua chunk gọi LLM lỗi hoặc bị cắt thay vì dừng |
| `--from-json FILE` | Render lại từ file `.json` triplet đã lưu (không gọi LLM) |
| `--no-cache` | Bỏ qua cache phản hồi LLM cho lần chạy này |
| `--library-path DIR` | Tham chiếu vis-network từ `DIR` (copy vào nếu thiếu) thay vì nhúng, để nhiều trang dùng chung, ví dụ GitHub Pages |
| `--export FORMATS` | Output thêm cạnh HTML, phân cách phẩy: `json` (luôn có), `csv`, `graphml`, `cypher` (script `MERGE` Neo4j) |
| `--test` | Sinh visualization mẫu từ dữ liệu test |

Usage đầy đủ (`--help`):

```text
usage: generate-graph [-h] [--test] [--config CONFIG] [--output OUTPUT]
                      [--input PATH [PATH ...]] [--from-json FILE] [--debug]
                      [--quiet] [--no-standardize] [--no-inference]
                      [--continue-on-error] [--no-cache] [--export FORMATS]
                      [--library-path DIR]

Knowledge Graph Generator and Visualizer

options:
  -h, --help            show this help message and exit
  --test                Generate a test visualization with sample data
  --config CONFIG       Path to configuration file
  --output OUTPUT       Output HTML file path
  --input PATH [PATH ...]
                        Input file(s) or directories: .txt/.md/.rst, .pdf
                        (needs [pdf] extra), .docx (needs [docx] extra).
                        Required unless --test or --from-json is used
  --from-json FILE      Render a visualization from a previously saved triples
                        JSON file (no LLM calls)
  --debug, --verbose    Enable debug output (raw LLM responses and extracted
                        JSON)
  --quiet               Only show warnings and errors
  --no-standardize      Disable entity standardization
  --no-inference        Disable relationship inference
  --continue-on-error   Skip chunks whose LLM call fails or is truncated
                        instead of aborting
  --no-cache            Do not read or write the LLM response cache
                        (llm.cache_dir)
  --export FORMATS      Comma-separated extra outputs written next to the
                        HTML: json (always), csv, graphml, cypher
  --library-path DIR    Reference the vis-network library from DIR (copied
                        there if missing) instead of embedding it; useful when
                        publishing many pages, e.g. on GitHub Pages
```

```text
usage: graph-chat [-h] [--config CONFIG] [--json] [--no-facts] graph [question]

positional arguments:
  graph            Triples JSON written by generate-graph (e.g. knowledge_graph.json)
  question         Question to answer; omit for an interactive session

options:
  --config CONFIG  Path to configuration file (uses its [llm] section)
  --json           Print the result as JSON (single-question mode)
  --no-facts       Do not list the cited facts after the answer
```

```text
usage: graph-serve [-h] [--config CONFIG] [--graphs DIR] [--host HOST] [--port PORT] [--open]

options:
  --config CONFIG  Path to configuration file (uses [llm], [query], [visualization])
  --graphs DIR     Directory containing the .json graphs written by generate-graph
  --host HOST      Bind address (default 127.0.0.1; the server has no authentication)
  --port PORT      Port (default 8008)
  --open           Open the library in your browser
```

## Ví dụ chạy   ^[robert-mcdermott-ai-knowledge-graph#s15]

```shell
generate-graph --input data/industrial-revolution.txt --output industrial-revolution-kg.html
```

Console (gemma4 qua Ollama, khoảng 20 giây; `--quiet` rút gọn còn phần tóm tắt):

```text
Using input text from file: data/industrial-revolution.txt
==================================================
PHASE 1: INITIAL TRIPLE EXTRACTION
==================================================
Processing text in 3 chunks (size: 500 words, overlap: 50 words)
Extracting with 3 parallel requests
Processing chunk 1/3 (490 words)
Processing chunk 2/3 (495 words)
Processing chunk 3/3 (76 words)
Chunk 1: 58 triples
Chunk 2: 79 triples
Chunk 3: 15 triples

Extracted a total of 152 triples from all chunks

==================================================
PHASE 2: ENTITY STANDARDIZATION
==================================================
Starting with 152 triples and 154 unique entities
Standardizing entity names across all triples...
Applied LLM-based entity standardization for 12 entity groups
Removed 7 self-referencing triples
Standardized 154 entities into 152 standard forms
After standardization: 145 triples and 133 unique entities

==================================================
PHASE 3: RELATIONSHIP INFERENCE
==================================================
Starting with 145 triples
Top 5 relationship types before inference:
  - enabled: 11 occurrences
  - used in: 8 occurrences
  - altered: 8 occurrences
  - invented: 7 occurrences
  - involved: 7 occurrences
Inferring additional relationships between entities...
Identified 11 disconnected components in the graph
LLM bridging proposed 11 relationships for 10 isolated components
LLM hub enrichment proposed 25 relationships among the 25 most central entities
Within-community LLM inference proposed 10 relationships
Taxonomy rule proposed 3 relationships
Transitive inference proposed 2 relationships (skipped 3 paths through hub nodes)
Accepted 48 inferred relationships (llm_bridge: 11, llm_hub: 23, llm_within: 10, taxonomy: 2, transitive: 2); dropped 3 already-connected pairs

Top 5 relationship types after inference:
  - enabled: 18 occurrences
  - is a: 15 occurrences
  - used in: 8 occurrences
  - altered: 8 occurrences
  - invented: 7 occurrences

Added 48 inferred relationships
Final knowledge graph: 189 triples
Saved raw knowledge graph data to industrial-revolution-kg.json
Processing 189 triples for visualization
Found 133 unique nodes
Found 48 inferred relationships
Detected 13 communities using Louvain method
Named 13 communities
Knowledge graph visualization saved to industrial-revolution-kg.html
Saved community names to industrial-revolution-kg.meta.json

Knowledge Graph Statistics:
Nodes: 133
Edges: 189
Communities: 13

To view the visualization, open the following file in your browser:
file:///path/to/industrial-revolution-kg.html
```

Tóm tắt số: 3 chunk → 152 triplet → sau chuẩn hoá 145 triplet / 133 thực thể → +48 cạnh suy luận (dưới trần `max_inferred_ratio = 0.5`) → 189 triplet, 133 node, 13 community.

## Xử lý sự cố   ^[robert-mcdermott-ai-knowledge-graph#s23]

| Triệu chứng | Nguyên nhân / cách xử lý |
| --- | --- |
| "Response... was cut off (finish_reason='length')" | Model tiêu hết token cho reasoning ẩn. Tăng `max_tokens` lên 32k, `reasoning_effort = "low"`, chunk nhỏ hơn, hoặc đổi sang model không reasoning; `--continue-on-error` bỏ qua chunk lỗi |
| gpt-5 / o-series từ chối `max_tokens` hoặc `temperature` | Client tự chuyển sang `max_completion_tokens`; xoá dòng `temperature` với model chỉ nhận giá trị mặc định |
| "Reading PDFs needs the optional 'pypdf' package" | `pip install "ai-knowledge-graph[pdf]"` (hoặc `[docx]`, `[all]`). PDF scan không có lớp text, cần OCR trước. Encoding text tự nhận diện |
| Chạy lại y hệt mà vẫn gọi API | Cache key gồm model và mọi tham số request nên mọi thay đổi config đều miss. Xoá `.kg-cache/` để làm mới |
| Graph bị phân mảnh | Kiểm tra `inference.enabled` và `use_llm_for_inference` đang bật; model nhỏ hay đặt tên cùng khái niệm khác nhau giữa các chunk, hạ `temperature` giúp ích |

## Liên kết
- [[#Quick start]] **PREREQUISITE_OF** → [[#Ví dụ chạy]] — cần cài và sửa `config.toml` trước khi sinh graph
- [[#Ví dụ provider]] **DETAILS** → [[#Cấu hình config.toml]] — các khối `[llm]` thay thế cho provider khác
- [[#Reasoning model]] **EXPLAINS** → [[#Xử lý sự cố]] — giải thích lỗi `finish_reason='length'`
- [[#Tham số dòng lệnh]] **USES** → [[#Cấu hình config.toml]] — `--config` chọn file, `--no-cache` bỏ qua `llm.cache_dir`
- [[#Ví dụ chạy]] **EXAMPLE_OF** → [[#Cấu hình config.toml]] — chạy với chunk 500/50 và suy luận mặc định

## Key Takeaways
- Chỉ bắt buộc `model` và `base_url`; mọi provider tương thích OpenAI đều dùng được, API key nên để dạng `env:`.
- Reasoning model cần `max_tokens` 16k–32k; công cụ dừng hẳn thay vì sinh graph rỗng khi bị cắt.
- Rule transitive/lexical mặc định tắt (từng chiếm ~70 % cạnh); cạnh suy luận bị chặn bởi `max_inferred_ratio = 0.5`.
- Cache LLM theo model + mọi tham số; `--from-json` render lại không tốn call.

## Liên quan
- [[ai-knowledge-graph-generator]] — kiến trúc pipeline, file đầu ra, trình xem và `graph-chat`/`graph-serve` của cùng công cụ

## Nguồn
- [[robert-mcdermott-ai-knowledge-graph]] (silver) — https://github.com/robert-mcdermott/ai-knowledge-graph
