---
topic: knowledge-graphs
sources: [robert-mcdermott-ai-knowledge-graph#s1-s3, robert-mcdermott-ai-knowledge-graph#s16-s22]
updated: 2026-11-19
---

# AI Knowledge Graph Generator (robert-mcdermott) — kiến trúc và tính năng

Công cụ Python mã nguồn mở nhận văn bản phi cấu trúc, dùng một LLM tương thích OpenAI bất kỳ để trích xuất bộ ba Subject-Predicate-Object (SPO) có kiểu thực thể, chuẩn hoá thực thể, suy luận thêm cạnh một cách có kiểm soát và vẽ thành knowledge graph tương tác trong một file HTML tự chứa. Hai lệnh phụ: `graph-chat` hỏi đáp có trích dẫn trên graph, `graph-serve` chạy giao diện web cục bộ. Cài đặt, cấu hình và CLI nằm ở [[ai-knowledge-graph-setup-config]].

![[raw/attachments/be7ea3f03d0b3e7c6f75c03e15cabc4f_MD5.png]]

## Tổng quan   ^[robert-mcdermott-ai-knowledge-graph#s1]

- Đầu vào: một tài liệu văn bản phi cấu trúc; LLM do người dùng chọn trích xuất tri thức dạng SPO triplet; kết quả được hiển thị thành knowledge graph tương tác.
- Lệnh phụ tuỳ chọn: `graph-chat` (đặt câu hỏi cho graph) và `graph-serve` (chạy mọi thứ qua web cục bộ).
- Ví dụ trực tuyến (không cần cài): https://robert-mcdermott.github.io/ai-knowledge-graph/ — The Industrial Revolutions, Marie Curie, The Apollo Program, Coffee from farm to cup, La Alhambra (tiếng Tây Ban Nha).

## Tính năng   ^[robert-mcdermott-ai-knowledge-graph#s2]

| Tính năng | Chi tiết |
| --- | --- |
| Đầu vào văn bản bất kỳ | `.txt`, `.md`, `.rst`, `.pdf`, `.docx` hoặc cả thư mục, mọi ngôn ngữ (`extraction.language`); tài liệu lớn được chia theo ranh giới câu có overlap và trích xuất song song |
| Trích xuất có kiểu | LLM trả SPO kèm kiểu thực thể (person, organization, place, event, technology, product, work, date, concept); mỗi quan hệ giữ câu nguồn |
| Chuẩn hoá thực thể | Gộp biến thể hoa/thường, stop-word, số nhiều; tuỳ chọn thêm một lượt LLM cho phần còn lại |
| Suy luận thận trọng, truy vết được | Lượt LLM nối các phần graph bị cô lập và thêm quan hệ phổ biến giữa thực thể trung tâm; rule taxonomy tất định nối thuật ngữ cụ thể với thuật ngữ chung; mọi cạnh suy luận ghi method và bị giới hạn theo tỷ lệ so với cạnh trích xuất |
| Export | JSON, CSV, GraphML (Gephi/yEd/Cytoscape), script Cypher cho Neo4j |
| Chat với graph | `graph-chat`: câu trả lời grounded, có trích dẫn |
| Web cục bộ | `graph-serve`: ingest, duyệt, khám phá, hỏi trên trình duyệt |
| Explorer tương tác | Một file HTML tự chứa: search, click-to-highlight, panel quan hệ kèm nguồn, community có tên, lọc theo kiểu, tìm đường ngắn nhất, export, theme sáng/tối |
| LLM client bền | Phát hiện bị cắt (reasoning model), retry back-off, tự fallback `max_completion_tokens`, API key từ biến môi trường, cache phản hồi trên đĩa |
| Mọi endpoint tương thích OpenAI | Ollama, LM Studio, vLLM, OpenAI, Gemini, OpenRouter, LiteLLM (đứng trước AWS Bedrock, Azure OpenAI, Anthropic…) |

## Yêu cầu   ^[robert-mcdermott-ai-knowledge-graph#s3]

- Python 3.11+.
- Phụ thuộc lõi: `networkx`, `jinja2`, `requests` (tự cài).
- Extra tuỳ chọn: `[web]` cho `graph-serve` (FastAPI, uvicorn), `[pdf]`, `[docx]` cho định dạng tương ứng, `[all]` cho tất cả.
- Cần một endpoint LLM tương thích OpenAI để tạo graph mới (Ollama cục bộ chạy tốt); graph mẫu trong repo xem được mà không cần.

## Pipeline hoạt động   ^[robert-mcdermott-ai-knowledge-graph#s20]

`generate-graph` nạp và validate cấu hình (áp default, resolve API key dạng `env:`), đọc file đầu vào (tự nhận encoding; PDF/DOCX qua reader tuỳ chọn) rồi chạy pipeline. `--from-json` nhảy thẳng tới bước visualization; `--test` render một graph nhỏ có sẵn.

1. **Chunking**: chia tài liệu thành các chunk chồng lấn theo ranh giới câu cho vừa context window.
2. **Lượt 1 — trích xuất SPO**: các chunk được LLM xử lý song song (`llm.concurrency`) để lấy triplet có kiểu, mỗi triplet gắn câu nguồn; gom kết quả mọi chunk (và mọi tài liệu) thành graph ban đầu.
3. **Lượt 2 — chuẩn hoá thực thể**:
   - Gộp biến thể chỉ khác hoa/thường, stop-word, số nhiều ("The Steam Engines" / "steam engine").
   - Tuỳ chọn căn chỉnh thực thể bằng LLM (`standardization.use_llm_for_entities`, một call): LLM xem các thực thể xuất hiện nhiều nhất và nhóm những cái cùng khái niệm ("AI", "artificial intelligence", "AI system").
   - Chuẩn hoá thì của predicate ("involve" / "involves"), bỏ triplet tự tham chiếu.
4. **Lượt 3 — suy luận quan hệ** (`inference.enabled`):
   - LLM *bridging*: nối mọi thành phần cô lập vào thành phần chính, gọi theo batch.
   - LLM *hub enrichment*: thêm quan hệ phổ biến giữa các thực thể trung tâm nhất ("internet enabled e-commerce").
   - LLM *within-component*: nối các cặp liên quan về từ ngữ nhưng chưa có cạnh.
   - Rule *taxonomy* tất định: nối thuật ngữ cụ thể với thuật ngữ chung ("quantum computing" is a "computing").
   - Rule tuỳ chọn (mặc định tắt): chuỗi bắc cầu qua họ predicate có tính bắc cầu, và tương đồng từ vựng.
   - Ứng viên được chấp nhận theo đúng thứ tự ưu tiên trên; một cặp node không bao giờ được nối hai lần; tổng số bị chặn ở `max_inferred_ratio` × số triplet trích xuất. Mỗi triplet suy luận ghi method.
5. **Visualization**: tính centrality và community Louvain bằng NetworkX, LLM đặt tên community (một call), render trang từ template riêng với vis-network nhúng sẵn.
6. **Output**: trang HTML, JSON triplet, `.meta.json` tên community và các định dạng `--export`.

Lượt 2, lượt 3 và đặt tên community đều tắt được để giảm số call LLM. Phản hồi LLM được cache trên đĩa nên chạy lại cùng tài liệu, cùng cấu hình không gọi API.

## File đầu ra   ^[robert-mcdermott-ai-knowledge-graph#s19]

Cạnh trang HTML, generator ghi một file JSON cùng tên chứa mọi triplet, và sidecar `.meta.json` chứa tên community để `--from-json` và `graph-serve` hiển thị mà không cần LLM. Một triplet:

```json
{
  "subject": "james watt",
  "predicate": "refined",
  "object": "steam engine",
  "subject_type": "person",
  "object_type": "technology",
  "source": "A key catalyst of the First Industrial Revolution was the refinement of the steam engine by Scottish engineer James Watt, ...",
  "chunk": 1
}
```

- `--export graphml,cypher,csv`: GraphML (node có kiểu, community, degree; cạnh có provenance), script Cypher Neo4j idempotent (`:Entity` + một label theo kiểu thực thể, một relationship type theo predicate; chạy bằng `cypher-shell -f graph.cypher`) và CSV phẳng.
- Triplet suy luận có `"inferred": true` và `"method"` (`llm_bridge`, `llm_hub`, `llm_within`, `taxonomy`, `transitive`, `lexical`); triplet bắc cầu ghi thêm node trung gian ở `"via"`.
- Render lại bất cứ lúc nào: `generate-graph --from-json graph.json --output graph.html` (hoặc `python json_to_html.py graph.json graph.html`); trang cũng export được triplet đang hiện ra JSON/CSV.

## Trình xem trực quan   ^[robert-mcdermott-ai-knowledge-graph#s21]

HTML sinh ra là một file tự chứa (nhúng vis-network), chạy offline; `--library-path` chuyển sang dùng chung một bản thư viện khi publish nhiều trang.

- **Click để khám phá**: click node để highlight lân cận và mở panel liệt kê mọi quan hệ vào/ra, gắn nhãn *extracted* hoặc method suy luận; click một dòng để nhảy tới node đó; double-click để zoom.
- **Kiểu thực thể**: 9 kiểu; hình dạng node theo kiểu, panel Communities lọc được theo kiểu.
- **Provenance**: quan hệ trích xuất mang câu nguồn trong tooltip và panel chi tiết, dễ phân biệt với cạnh suy luận.
- **Community có tên**: LLM đặt tên ngắn cho mỗi community (một call; tắt bằng `visualization.name_communities = false`).
- **Path finder**: từ node đang chọn, gõ tên node khác để highlight chuỗi quan hệ ngắn nhất, tuỳ chọn chỉ qua quan hệ trích xuất.
- **Search** có autocomplete (`/`); link chia sẻ được — node đang chọn nằm trong URL (`#node=...`).
- **Panel Communities**: community Louvain tô màu kèm thực thể hàng đầu, bật/tắt từng community, slider số kết nối tối thiểu, công tắc hiện quan hệ suy luận.
- **Gộp cạnh song song**: hai thực thể có nhiều quan hệ thì vẽ một cạnh với badge "+N"; tooltip và panel vẫn liệt kê mọi predicate (`visualization.collapse_parallel_edges`).
- **Tên hiển thị**: tên chữ thường hiện dạng Title Case ("Steam Engine"); tên gốc, search và export không đổi (`visualization.title_case`).
- **Nhãn cạnh**: mặc định hiện cho mọi cạnh (`visualization.edge_labels`); xoay vòng sang *none* hoặc *selection only*; quanh node đang chọn chỉ nhãn các cạnh của nó.
- **Kích thước node** theo mức quan trọng (degree, betweenness, eigenvector centrality).
- **Extracted vs inferred**: nét liền = trích từ văn bản, nét đứt = suy luận; tooltip hiện method và node trung gian (cạnh bắc cầu).
- **Export** view hiện tại ra PNG, hoặc triplet đang hiện ra JSON/CSV.
- Điều khiển physics, thanh tiến trình layout, tự đóng băng physics khi graph > 300 node, theme sáng/tối (`visualization.theme`), phím tắt (`?`), layout responsive.

## Hỏi đáp trên graph (graph-chat)   ^[robert-mcdermott-ai-knowledge-graph#s16]

`generate-graph` không đổi (text vào, HTML + JSON ra). `graph-chat` đọc JSON đó và trả lời câu hỏi, dùng cùng thiết lập `[llm]`:

```shell
uv run graph-chat knowledge_graph.json "How did the steam engine change cities?"
uv run graph-chat knowledge_graph.json            # interactive session; Ctrl-D or an empty line quits
uv run graph-chat data/samples/apollo-program.json "Who flew on Apollo 13?"
```

Với mỗi câu hỏi: tìm các thực thể được nhắc tới → lấy subgraph xung quanh (và đường ngắn nhất giữa các thực thể đó) → yêu cầu model trả lời **chỉ từ các fact đó**. Câu trả lời liệt kê fact đã dùng, mỗi fact đánh dấu *extracted* (kèm câu nguồn) hoặc *inferred* (kèm method), nên truy vết được về tài liệu; nếu graph không chứa câu trả lời thì nói rõ. Tinh chỉnh ở `[query]` (`hops`, `max_triples`, `max_seed_entities`, `history_turns`); `--json` in kết quả dạng JSON để script hoá.

## Giao diện web (graph-serve)   ^[robert-mcdermott-ai-knowledge-graph#s17]

`graph-serve` là server cục bộ nhỏ trên cùng code: liệt kê graph trong một thư mục, mở từng cái trong explorer và thêm panel **Ask** trả lời từ graph kèm fact trích dẫn (click fact để nhảy tới vị trí trong graph). Cần extra `[web]` (`uv sync --extra web` hoặc `pip install -e ".[web]"`).

```shell
uv run graph-serve --config config.toml --graphs data/samples --open      # với graph mẫu
uv run graph-serve --config config-working.toml --graphs ./out --open     # thư mục graph của bạn
```

- Trang library có form **New graph**: dán text hoặc upload file (`.txt`, `.md`, `.rst`, `.pdf`, `.docx`, nhiều file một lúc), xem các phase chạy và vào explorer khi xong. Chạy cùng pipeline với `generate-graph`, ghi cùng `.json` và `.html` vào thư mục graph, nên dùng tiếp được từ CLI và `graph-chat`. Mỗi lúc chỉ chạy một lần generate.
- Mặc định bind `127.0.0.1:8008`, không có tài khoản/xác thực, chỉ đọc-ghi thư mục graph → dành cho máy cá nhân. HTML tĩnh không đổi: panel chat chỉ có trong trang được serve. `--host 0.0.0.0` mở ra mạng nếu tự đặt kiểm soát truy cập phía trước.

## Bộ mẫu   ^[robert-mcdermott-ai-knowledge-graph#s18]

`data/samples/` chứa 5 văn bản ngắn và graph sinh từ chúng (`.json` triplet + sidecar `.meta.json` tên community), dùng thử được không cần LLM hay API key; cũng là các ví dụ live trên GitHub Pages.

| Mẫu | Lĩnh vực | Kiểm tra điều gì |
| --- | --- | --- |
| `industrial-revolution.txt` | lịch sử công nghệ | text demo gốc: công nghệ, người, thời kỳ |
| `marie-curie.txt` | tiểu sử | người, nơi, ngày, tổ chức, tác phẩm |
| `apollo-program.txt` | lịch sử chương trình | sự kiện, sứ mệnh, tổ chức, nhiều người |
| `coffee-supply-chain.txt` | mô tả quy trình | khái niệm, công nghệ, sản phẩm, nơi |
| `la-alhambra.txt` | văn bản tiếng Tây Ban Nha | `extraction.language = "Spanish"`: tên thực thể và predicate bằng tiếng Tây Ban Nha |

```shell
uv run generate-graph --from-json data/samples/marie-curie.json --output marie-curie.html   # renders instantly
uv run graph-serve --config config.toml --graphs data/samples --open                        # browse all five
uv run graph-chat data/samples/apollo-program.json "Who flew on Apollo 13?"                  # needs your LLM
```

- Sinh bằng `deepseek-v4.1-flash` (`reasoning_effort = "low"`, `temperature = 0.2`, `use_llm_for_entities = false` vì model này suy luận không dứt trên danh sách thực thể dài) và cấu hình suy luận mặc định.
- Đồng thời là regression fixture: `tests/test_samples.py` kiểm tra chúng vẫn well-formed, có kiểu, có nguồn và liên thông. Sinh lại khi đổi prompt trích xuất, rồi chạy `python scripts/build_docs.py` (ghi `docs/index.html`, `docs/samples/*.html` và bản dùng chung `docs/vendor/` của vis-network theo kiểu `--library-path`, mỗi trang ~100 KB).

## Cấu trúc repo   ^[robert-mcdermott-ai-knowledge-graph#s22]

```text
.
├── config.toml                     # Main configuration file for the system
├── generate-graph.py               # Run from a checkout without installing
├── json_to_html.py                 # Re-render a saved .json graph (same as --from-json)
├── pyproject.toml                  # Project metadata, dependencies, tool config
├── requirements.txt                # Pinned dependencies for 'pip' users
├── uv.lock                         # Lock file for 'uv' users
├── IMPROVEMENT_PLAN.md             # Roadmap / task list
├── .github/workflows/ci.yml        # Lint + tests on Python 3.11-3.13
├── data/                           # Sample input text and screenshot
│   └── samples/                    # Sample corpus: texts + generated graphs (no LLM needed to explore)
├── docs/                           # GitHub Pages site: landing page + sample graphs (built by scripts/build_docs.py)
├── scripts/build_docs.py           # Rebuilds docs/ from data/samples
├── tests/                          # pytest suite (runs without an LLM)
└── src/knowledge_graph/            # Core package (installed as `knowledge_graph`)
    ├── __init__.py                 # Package initialization and version
    ├── config.py                   # Configuration loading, defaults and validation
    ├── entity_standardization.py   # Entity standardization and relationship inference
    ├── exports.py                  # CSV, GraphML and Cypher exports
    ├── query.py                    # Optional graph-chat command (question answering over the JSON)
    ├── server.py                   # Optional graph-serve command (local web interface)
    ├── llm.py                      # LLM client (retries, truncation detection, cache) and JSON extraction
    ├── main.py                     # CLI, input handling and pipeline orchestration
    ├── text_utils.py               # Sentence splitting, chunking and provenance lookup
    ├── visualization.py            # Graph metrics, communities and page rendering
    ├── prompts/                    # LLM prompts (extraction, entity resolution, inference, community naming)
    └── templates/
        ├── graph.html.j2           # The interactive explorer page (Jinja2)
        ├── library.html.j2         # Graph library + new-graph form for graph-serve
        ├── job.html.j2             # Generation progress page for graph-serve
        ├── landing.html.j2         # GitHub Pages landing page (scripts/build_docs.py)
        └── vendor/                 # Embedded vis-network library
```

## Liên kết
- [[#Pipeline hoạt động]] **DEFINES_SCHEMA_OF** → [[#File đầu ra]] — pipeline ghi JSON triplet, `.meta.json` và các export
- [[#Trình xem trực quan]] **CONSUMES** → [[#File đầu ra]] — explorer render từ JSON triplet (kể cả qua `--from-json`)
- [[#Hỏi đáp trên graph (graph-chat)]] **CONSUMES** → [[#File đầu ra]] — `graph-chat` đọc JSON do `generate-graph` ghi
- [[#Giao diện web (graph-serve)]] **USES** → [[#Pipeline hoạt động]] — form New graph chạy cùng pipeline
- [[#Giao diện web (graph-serve)]] **USES** → [[#Hỏi đáp trên graph (graph-chat)]] — panel Ask trả lời từ graph với fact trích dẫn
- [[#Bộ mẫu]] **EXAMPLE_OF** → [[#File đầu ra]] — sample là `.json` + `.meta.json` sinh sẵn
- [[#Cấu trúc repo]] **DETAILS** → [[#Pipeline hoạt động]] — module nào hiện thực bước nào

## Key Takeaways
- Pipeline 3 lượt LLM: trích SPO có kiểu + câu nguồn → chuẩn hoá thực thể → suy luận cạnh có giới hạn (`max_inferred_ratio`), mọi cạnh suy luận ghi `method`.
- Provenance là trục chính: cạnh trích xuất giữ câu nguồn, cạnh suy luận nét đứt; `graph-chat` chỉ trả lời từ fact có trích dẫn.
- Output là JSON triplet có thể render lại không cần LLM, export GraphML/Cypher sang Neo4j/Gephi.
- Rule suy luận (transitive, lexical) mặc định tắt; chỉ dùng taxonomy tất định + LLM.

## Liên quan
- [[ai-knowledge-graph-setup-config]] — cài đặt, `config.toml`, CLI, ví dụ chạy và xử lý sự cố của cùng công cụ

## Nguồn
- [[robert-mcdermott-ai-knowledge-graph]] (silver) — https://github.com/robert-mcdermott/ai-knowledge-graph
