# Tasks: kb-graph-retrieval — truy xuất gold bằng graph dựng từ mục liên kết

**Input**: Design documents from `specs/002-kb-graph-retrieval/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md),
[contracts/](contracts/), [quickstart.md](quickstart.md); constitution `.specify/memory/constitution.md` 1.2.0

**Tests**: Bắt buộc. Blueprint yêu cầu mỗi task kết thúc bằng một phép kiểm, và constitution yêu cầu kiểm chứng test
bằng cách gỡ bản sửa (T037). Test dùng `unittest`, chạy `python -I -m unittest discover -s tools/test -v`. Tầng 3 là
`kb_graph.py eval` chạy với model thật.

**Organization**: Task chia theo user story. US1 (graph) là MVP. Mỗi task test viết **trước** task implement.
Bằng chứng đo lường ghi vào `specs/002-kb-graph-retrieval/checks/` (cùng kiểu `001-kb-compile/checks/`).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: chạy song song được (khác file, không chờ task chưa xong)
- **[Story]**: US1–US4 theo spec
- **🛑 DỪNG**: điểm người dùng review; không làm task kế tiếp khi chưa được duyệt
- **👤**: cần người dùng làm hoặc cho phép (cài đặt, tải về, sửa cấu hình của người dùng)

## Quy tắc chung cho mọi task

- Python 3.11, `python -I`. Lõi chỉ stdlib; `fastembed` chỉ import lười trong `kblib/embed.py`.
- Không ghi vào `bronze/ silver/ gold/ serving/ raw/ *_bk/` (FR-006). Chỉ ghi `tools/_cache/kbgraph/kbgraph.db`,
  `reports/kbgraph-*.md` và `specs/002-kb-graph-retrieval/checks/`.
- Test tầng 1 dùng fixture trong `tools/test/fixtures/kbgraph/` và `FakeEmbedder`, không đọc vault thật, không cần
  model. Chỉ các task có chữ "vault thật" mới đọc vault thật.
- Đọc gold chỉ qua `kblib.gold`, đọc silver chỉ qua `kblib.silver` (FR-002, C5).
- Ghi số đo bằng số đo thật, không ước lượng. Chưa đo được thì ghi "chưa đo" và lý do.

---

## Phase 1: Setup

**Purpose**: thư mục, kiểm môi trường, chốt nơi cài `fastembed`

- [x] T001 Tạo thư mục `tools/_cache/kbgraph/`, `tools/test/fixtures/kbgraph/` và `specs/002-kb-graph-retrieval/checks/` (kiểm: ba thư mục tồn tại; `tools/_cache/` không nằm trong `bronze/ silver/ gold/ serving/`)
- [x] T002 Kiểm môi trường Python sẽ chạy `kb_graph.py` (WSL): phiên bản, `sqlite3.sqlite_version`, và `CREATE VIRTUAL TABLE t USING fts5(x)` chạy được; ghi vào `checks/env.md` (kiểm: `checks/env.md` có ba dòng kết quả. Nếu FTS5 thiếu thì **dừng và báo người dùng**, không đổi thiết kế)
- [x] T003 (2026-12-08: cài qua uv, `fastembed==0.9.1`; xem `checks/env.md`. Phần `mcp.json` người dùng tự sửa) 👤 Người dùng chọn nơi cài `fastembed`: Python của WSL chạy CLI, và môi trường `uv` của MCP (`kb-tools`). Sau khi người dùng đồng ý, cài và ghim phiên bản vào `tools/requirements-kbgraph.txt`; ghi phiên bản, dung lượng cài vào `checks/env.md` (kiểm: `python -I -c "import fastembed"` chạy được ở môi trường CLI; `requirements-kbgraph.txt` có đúng một dòng `fastembed==<phiên bản>`)

---

## Phase 2: Foundational (dùng chung cho mọi story)

**Purpose**: chuẩn hoá chữ, embedder giả, fixture, và lưu trữ SQLite; mọi story phụ thuộc

**⚠️ CRITICAL**: chưa xong phase này thì chưa làm story nào

- [x] T004 [P] Viết test `tools/test/test_textindex.py`: `normalize` đổi `"Vòng lặp 4 pha"` thành `"vong lap 4 pha"`, xử lý `đ`/`Đ`, chữ hoa, ký tự đặc biệt (`lc_dw.dim_warehouse` → các token `lc dw dim warehouse`); `tokens`; `fts_query` không để lọt `" * ( ) : ^ - AND OR NEAR` của cú pháp FTS5 (thử từng ký tự), trả `""` khi không có token; hàm thuần, cùng đầu vào cùng đầu ra — theo contracts/kblib-api.md `kblib.textindex`
- [x] T005 [P] Implement `tools/kblib/textindex.py`: `normalize`, `tokens`, `fts_query` (kiểm: T004 pass)
- [x] T006 [P] Thêm `FakeEmbedder` vào `tools/test/helpers.py`: vector `dim=64` (thay 16 để ít va chạm băm) sinh bằng băm từng token của `normalize(text)` (túi từ, chuẩn hoá độ dài 1) nên hai văn bản chung token có cosine cao hơn hai văn bản không chung; `name = "fake"`; đếm số lần gọi `embed` và số văn bản đã nhúng (để test FR-021) (kiểm: test nhỏ trong `test_textindex.py` hoặc `test_embed.py`: `cosine(v("a b c"), v("a b d")) > cosine(v("a b c"), v("x y z"))`; hai lần gọi cùng văn bản cùng vector)
- [x] T007 [P] Tạo fixture vault mini `tools/test/fixtures/kbgraph/` gồm `gold/`, `silver/`, `serving/` và `expected.json`, phủ các trường hợp: 2 topic, 7 bài; một bài có hai heading trùng tên; một dòng `## Liên kết` có đầu mút không phải heading (`endpoint_not_heading`); một tên quan hệ ngoài từ vựng (`bad_relation_name`); một `## Liên quan` trỏ bài không tồn tại (`article_not_found`); một slug trùng ở hai topic (`article_ambiguous`); một link tự trỏ (`self_link`); một bài có bậc cao hơn ngưỡng test (hub, đặt `hub_degree=3`); một bài không có cạnh bài ↔ bài; một bài không có `## Liên kết`; heading có hai trích dẫn `^[...]`; silver cho các bài có mô tả; hai trang `serving/` (một có `based_on` hợp lệ, một có dòng `based_on` trỏ heading không tồn tại) (kiểm: `expected.json` ghi số node, số cạnh theo `rel`, và danh sách `dropped` đúng như thiết kế; mở từng file thấy đủ các trường hợp)
- [x] T008 Viết test `tools/test/test_store.py` theo contracts/kblib-api.md `kblib.store` và data-model.md: tạo DB mới có đủ bảng; `save_graph` rồi `load_graph` cho `Graph` bằng nhau; `save_graph` hai lần cùng `structure_hash`; `structure_hash` không đổi khi chỉ `meta.built` hoặc `vectors` đổi; `save_graph` không xoá `vectors` của section còn tồn tại và xoá vector của section đã mất; `upsert_vectors` ghi đè khi `sha1` đổi; ngắt giữa `save_graph` (ném lỗi trong giao dịch) thì DB giữ nguyên nội dung cũ; DB không có FTS5 ném `StoreError` (giả lập bằng cách patch kiểm tra); `journal_mode = DELETE` và không để lại file `-wal`/`-shm`
- [x] T009 Implement `tools/kblib/store.py`: `open_db`, `save_graph`, `load_graph`, `upsert_vectors`, `load_vectors`, `structure_hash`, `StoreError`; bảng đúng như data-model.md (kiểm: T008 pass)

**Checkpoint**: `textindex`, `store`, `FakeEmbedder` và fixture dùng được

---

## Phase 3: User Story 1 — Dựng graph tất định từ gold (P1) 🎯 MVP

**Goal**: đọc toàn bộ gold, tạo graph đúng như gold ghi, không đoán thêm cạnh nào

**Independent Test**: quickstart.md §1 phần cấu trúc. `kb_graph.py stats --from-gold` trên vault thật cho số khớp
bảng "Bối cảnh" của spec; trên fixture cho đúng `expected.json`; sha1 mọi file nguồn không đổi

### Test và implementation cho US1

- [x] T010 [US1] Viết test `tools/test/test_graph.py` trên fixture (data-model.md, contracts/kblib-api.md `kblib.graph`): số node bài, section, cạnh theo `rel` khớp `expected.json` (FR-001); `rel` giữ tên như gold ghi và tên ngoài từ vựng bị bỏ với lý do `bad_relation_name` (FR-003); cạnh bài ↔ bài giữ câu lý do gốc (FR-004); đủ 6 lý do trong `dropped`; hub đánh dấu theo bậc và theo danh sách tường minh, và cạnh của hub có `hub=True` (FR-005); id section trùng tên thêm `~2`; heading có hai trích dẫn giữ đủ `cites`; bài không có cạnh bài ↔ bài nằm trong `report.no_article_edge`; bài không đọc được ghi vào `report.unreadable` và không làm hỏng cả lần dựng; `embed_text` đúng dạng `"<tên bài> — <heading>. <mô tả silver>"`; `stale` phát hiện bài đổi `updated`, bài mới và bài mất (FR-014); dựng hai lần cùng `structure_hash`; sha1 toàn thư mục fixture trước/sau bằng nhau (FR-006, SC-006); `desc` rỗng khi silver không có hàng cho section
- [x] T011 [US1] Implement `tools/kblib/graph.py`: `RELATIONS`, `HUB_DEGREE_DEFAULT`, `build`, `embed_text`, `stale`, `neighbors`, các dataclass `ArticleNode`, `SectionNode`, `Edge`, `DroppedEdge`, `Graph` đúng data-model.md; chỉ đọc gold qua `kblib.gold.read`, silver qua `kblib.silver.read`; không ghi file (kiểm: T010 pass)
- [x] T012 [US1] Implement `tools/kb_graph.py` với lệnh `stats --from-gold [--hash]`: dựng trong bộ nhớ, in số node, cạnh theo `rel`, hub, từng cạnh bị bỏ kèm lý do, bài không có cạnh, và mã băm cấu trúc khi có `--hash`; hàm vào `main(argv, *, embedder_factory=...)` theo contracts/cli.md; mã thoát đúng bảng (kiểm: `tools/test/test_kb_graph_cli.py` phần `stats`: chạy trên fixture cho đúng số trong `expected.json`, hai lần cùng `--hash`, không ghi file)
- [x] T013 [US1] Chạy trên **vault thật** (chỉ đọc): `python -I tools/kb_graph.py stats --from-gold --hash`. Ghi vào `checks/us1-vault.md`: số bài, số section, số cạnh section theo `rel`, số cạnh bài ↔ bài, hub tìm thấy, số cạnh bị bỏ kèm lý do, số bài không có cạnh; **thời gian dựng và thời gian `gold.read`/`silver.read`**; phân bố độ dài heading (trung vị, p90, p99, lớn nhất, số heading > 4.000 ký tự); sha1 của `bronze/ silver/ gold/ serving/` trước và sau (kiểm: số khớp bảng "Bối cảnh" của spec (251 / 3.208 / 1.523 / 950) hoặc **mọi chỗ lệch được giải thích**; sha1 không đổi (SC-006); thời gian < 10 giây (SC-002), nếu không thì ghi rõ)
- [x] T014 (2026-12-08: giữ hub 40, `max_chars` 4.000; chỉnh khi tuning) 🛑 **DỪNG — người dùng review US1**: xem `checks/us1-vault.md`, số cạnh bị bỏ, hub tìm thấy, và quyết có đổi ngưỡng hub (40) hay giới hạn nội dung (4.000 ký tự) theo phân bố đo được không

**Checkpoint**: US1 chạy độc lập

---

## Phase 4: User Story 2 — Truy xuất heading liên quan tới câu hỏi (P2)

**Goal**: câu hỏi → danh sách heading xếp hạng, có đường đi và nội dung nguyên văn

**Independent Test**: quickstart.md §2–§3. Trên fixture với `FakeEmbedder`, mỗi hành vi (FR-008 … FR-014) có test;
trên vault thật, `eval` cho số recall nền

### Embedding

- [x] T015 [P] [US2] Viết test `tools/test/test_embed.py` (contracts/kblib-api.md `kblib.embed`): `pack`/`unpack` khứ hồi ra cùng giá trị `float32`; `cosine` đúng với vector đã biết và trả 0 cho vector không; `embed.py` **không import `fastembed` khi import module** (kiểm bằng `sys.modules` trước/sau); `get_embedder` ném `EmbedderUnavailable` có chuỗi lệnh sửa trong thông báo khi không có `fastembed` (giả lập bằng patch import) và khi model chưa tải; model họ `e5` thêm tiền tố `query: ` / `passage: ` còn model khác thì không (dùng lớp giả thay `fastembed`)
- [x] T016 [US2] Implement `tools/kblib/embed.py`: `Embedder`, `EmbedderUnavailable`, `get_embedder`, `download_model`, `pack`, `unpack`, `cosine`, `DEFAULT_MODEL`; `fastembed` nạp lười (kiểm: T015 pass)
- [x] T017 [US2] Thêm lệnh `model [--download] [--status] [--model NAME]` vào `tools/kb_graph.py` (kiểm: test trong `test_kb_graph_cli.py`: `--status` không cần mạng, in tên model và đã tải hay chưa; thiếu `fastembed` thì mã thoát 3 kèm lệnh cài)
- [x] T018 [US2] 👤 Chạy `python -I tools/kb_graph.py model --download` (cần mạng; **xin người dùng cho phép trước**). Ghi vào `checks/env.md`: tên model, dung lượng tải, nơi lưu, thời gian tải (kiểm: `model --status` báo đã tải; `checks/env.md` có số đo)

### Truy xuất

- [x] T019 [P] [US2] Viết test `tools/test/test_retrieve.py` trên fixture với `FakeEmbedder` (data-model.md, contracts/kblib-api.md `kblib.retrieve`): `seeds_rrf` tính đúng `1/(k+rank)` cộng cho hai danh sách, hoà điểm xếp theo id, section chỉ có trong một danh sách vẫn được tính; `ppr` có tổng khối lượng ≈ 1, tất định, node không cạnh ra giữ khối lượng; `retrieve` trả `status: no_entry_point` khi không có điểm FTS và cosine dưới `min_cos` (FR-012); câu hỏi không dấu khớp heading có dấu (FR-011); `depth=0` chỉ trả điểm vào, `depth=1` thêm láng giềng trực tiếp, `depth=2` thêm bước nữa, và đi giữa bài và section của nó không tốn bước (FR-010); `kind` giới hạn đúng tập `rel` theo bảng trong data-model.md và không có `kind` thì theo mọi `rel` (FR-013); cạnh hub bị bỏ trừ khi `include_hubs` và `notes` ghi điều đó (FR-005); bài láng giềng chỉ đóng góp tối đa `neighbor_sections` section; mỗi `Hit` có `path` đủ cạnh, `kind`, `rel`, `reason`, `direction` (FR-008); `section_text` lấy tới trước heading cùng cấp hoặc cao hơn và gồm heading con, bỏ `\r`, cắt theo `max_chars` với `truncated=True` và `text_chars` đầy đủ, và phần trả về là tiền tố nguyên văn của file gold (SC-004, FR-018); cùng câu hỏi hai lần cho cùng `Result` (FR-009); tham số ngoài giới hạn ném `ValueError` (FR-010); `Result.stale` nêu bài đổi (FR-014); DB thiếu vector của model đang dùng ném `StoreError` nêu `build --apply` (FR-020); không ghi file nào (sha1 thư mục trước/sau)
- [x] T020 [US2] Implement `tools/kblib/retrieve.py`: `DEFAULTS` (mọi hằng số xếp hạng: `fts_w_heading`, `fts_w_desc`, `fts_w_title`, `rrf_k`, `min_cos`, `max_seeds_per_article`, `neighbor_sections`, `ppr_restart`, `ppr_iters`, `w_section_edge`, `w_article_edge`, `w_has_section`, `blend_ppr`), `retrieve`, `seeds_rrf`, `ppr`, `section_text`, `validate_params`, `Result`, `Hit`; chỉ đọc DB và file gold (kiểm: T019 pass)
- [x] T021 [P] [US2] Viết test `tools/test/test_kb_graph_cli.py` phần `build` và `query` với `FakeEmbedder` tiêm qua `main(..., embedder_factory=...)`: `build` không `--apply` không ghi file và không gọi `embed`; `build --apply` ghi DB và gọi `embed` đúng số section; chạy lần hai cùng `structure_hash` và **0 lần gọi `embed`** (FR-021); sửa mô tả silver của một section thì lần sau chỉ nhúng lại đúng section đó; đổi tên model thì nhúng lại toàn bộ; thiếu `fastembed`/model thì `build` thoát mã 3 và **không tạo file `.db`** (FR-020); `query` thiếu file `.db` thoát mã 3; `--json` ra JSON hợp lệ có đủ trường của `Result`; `--param` ghi đè đúng hằng số và tên lạ thoát mã 2; `--kind` lạ thoát mã 2; không có điểm vào thì thoát mã 0 và in `no_entry_point`
- [x] T022 [US2] Thêm `build [--apply] [--hub-degree] [--hub] [--model]`, `query [...] [--param] [--json]` vào `tools/kb_graph.py`; `build --apply` ghi trong một giao dịch, tính vector theo `embed_sha1` + `model`, in báo cáo dựng gồm số vector đã tính và số dùng lại (kiểm: T021 pass)
- [x] T023 [P] [US2] **Tầng 2** — viết `tools/test/test_kbgraph_static.py`: quét AST các file `kblib/{textindex,embed,store,graph,retrieve}.py` và `kb_graph.py`: import chỉ thuộc stdlib, `kblib`, hoặc `fastembed` **bên trong hàm** của `embed.py`; không import `socket`, `urllib`, `http`, `requests`, `ssl` ở đâu cả (mạng chỉ qua `fastembed` trong `download_model`, FR-007); mọi lời gọi ghi file (`open` với mode ghi, `write_text`, `write_bytes`, `os.replace`, `sqlite3.connect` tới đường dẫn ghi) chỉ nằm trong `store.py` hoặc trong hàm báo cáo của `kb_graph.py` và đường dẫn đích thuộc `tools/_cache/kbgraph/`, `reports/kbgraph-` hoặc `specs/002-kb-graph-retrieval/checks/` (FR-006); `gold` chỉ được đọc qua `kblib.gold` (không có `re` tách heading gold riêng trong module mới)
- [x] T024 [US2] Chạy `python -I tools/kb_audit.py --baseline tools/kb_baseline.json` và toàn bộ `unittest discover` (kiểm: 0 vi phạm mới; mọi test qua; ghi kết quả vào `checks/us2-tier2.md`)

### Chạy trên vault thật

- [x] T025 [US2] `python -I tools/kb_graph.py build` (kế hoạch) rồi `build --apply` trên vault thật; chạy lần hai. Ghi vào `checks/us2-build.md`: thời gian dựng cấu trúc, **thời gian tải model**, **thời gian tính toàn bộ vector**, kích thước file `.db`, `structure_hash` hai lần, số vector tính ở lần hai (phải 0), sha1 của `bronze/ silver/ gold/ serving/` trước/sau (kiểm: hai `structure_hash` bằng nhau; lần hai 0 vector; sha1 không đổi (SC-003, SC-006); số đo thật được ghi)
- [x] T026 [US2] Chạy các câu truy vấn trong quickstart.md §2 (câu có dấu, câu không dấu kèm `--kind comparison`, câu không có trong vault) và đo thời gian lần đầu và lần hai trong cùng tiến trình nếu đo được; ghi kết quả và thời gian vào `checks/us2-query.md` (kiểm: câu 3 trả `no_entry_point` mã 0; câu 1 chạy hai lần cho cùng kết quả; thời gian được ghi, đối chiếu SC-002)
- [x] T027 (2026-12-08: người dùng xem `checks/us2-query.md`, cho đi tiếp sang đo bằng dữ liệu thật) 🛑 **DỪNG — người dùng xem trước kết quả truy vấn thật**: đọc `checks/us2-query.md`, thử vài câu hỏi tự chọn, nhận xét kết quả có hợp lý không trước khi đi tiếp sang đo bằng `eval`

### Tầng 3: đo và tuning

- [x] T028 [P] [US2] Viết test `tools/test/test_eval.py` trên fixture serving: tách `question` và `based_on` (bỏ phần ngày); dòng `based_on` không có trong gold vào `invalid_refs` và không tính vào mẫu số; `recall` = số heading chuẩn có trong `hits` / mẫu số; phân loại đúng nguyên nhân `no_entry_point`, `ranked_below_limit`, `unreachable` trên ba trường hợp dựng sẵn; nửa `tune`/`holdout` chia theo thứ tự tên file (chỉ số chẵn là `tune`); `--half tune` chỉ chạy nửa `tune`; `--json` không ghi báo cáo; không bao giờ ghi vào `serving/`; `check-serving` báo heading thiếu trong kết quả và báo "mơ hồ" khi slug trùng ở hai topic (FR-017, FR-022)
- [x] T029 [US2] Implement `eval [--page] [--limit] [--half] [--param] [--json]` và `check-serving` trong `tools/kb_graph.py`; báo cáo `reports/kbgraph-eval-<ngày>.md` đúng contracts/files.md (kiểm: T028 pass)
- [x] T030 [US2] Chạy `eval` với **tham số mặc định** trên vault thật; lưu `reports/kbgraph-eval-<ngày>.md` và chép số vào `checks/us2-eval-baseline.md`: recall từng trang, trung bình `tune` và `holdout`, trang thấp nhất, số bỏ sót theo từng nguyên nhân, số `invalid_refs` (kiểm: báo cáo có đủ 28 trang; số khớp báo cáo)
- [x] T031 [P] [US2] Chạy `check-serving` trên cả 28 trang; ghi số trang có heading `## Dựa trên` ngoài kết quả vào `checks/us2-check-serving.md`. Số này là dẫn chứng cho C19 (kiểm: bảng một dòng mỗi trang)
- [x] T032 (2026-12-08: recall chuẩn hoá, ngưỡng 60% / 30% giữ nguyên, cho dùng numpy cho cosine, C19 ghi rõ `limit`) 🛑 **DỪNG — người dùng xác nhận ngưỡng**: xem `checks/us2-eval-baseline.md`; quyết ngưỡng SC-001 (đề xuất 60% / 30%) và SC-002 (truy vấn dưới 2 giây). Nếu `tune` đã đạt thì bỏ qua T033–T036 và đi tới T037
- [x] T033 [US2] (2026-12-08: nấc 1, 2, 5, 6 chạy chung một script; 45 lần thử; xem `reports/kbgraph-tuning-2026-12-08.md`) **Tuning, nấc 1–2** (chỉ khi `tune` chưa đạt; theo research.md R7): đọc phân bố nguyên nhân bỏ sót, chọn nấc theo nguyên nhân nhiều nhất; mỗi lần đổi **một** nấc bằng `--param` hoặc `--seeds`/`--depth`; đo lại bằng `eval --half tune`; ghi từng lần vào `reports/kbgraph-tuning-<ngày>.md` (nấc, giá trị cũ → mới, recall `tune` trước/sau, nguyên nhân bỏ sót trước/sau, giữ hay hoàn lại). Giữ khi recall `tune` tăng và không trang nào giảm quá 10 điểm phần trăm (kiểm: mỗi lần thử có một dòng trong báo cáo tuning; không có thay đổi nào được giữ mà không có số đo)
- [x] T034 [US2] (2026-12-09: đã chạy — thêm phần đầu thân bài vào `embed_text` (`BODY_CHARS` 200 rồi 500, `BODY_STORE` 500); chi tiết + số liệu: `reports/kbgraph-tuning-2026-12-09.md`; tune 31,6% → 34,5%, holdout 38,3% → 41,2%; 3 trang giảm đúng 12,5 điểm nên cần người dùng quyết giữ hay hoàn; case "logic bảng level" 4/15 → 7/15 heading trong kết quả MCP)
- [x] T035 [US2] (2026-12-09: chạy, **không giữ** — thử paraphrase-multilingual-mpnet-base-v2 (1.074,9 MB, 768 chiều, dựng vector 42,88 phút) so với MiniLM (5,21 phút) ở limit 25: tune 45,8% vs 51,0%, holdout 31,8% vs 34,2% → giữ MiniLM; chưa tải multilingual-e5-large; phát hiện `vectors.section_id` là PK nên DB chỉ giữ 1 model mỗi lúc. Chi tiết: `reports/kbgraph-tuning-2026-12-09.md`)
- [x] T036 [US2] (2026-12-08: dừng sau lần thử 54, chưa đạt; kết luận trong `checks/us2-tuning.md`) **Tuning, nấc 6 và dừng** (chỉ khi cần): chỉnh chính sách hub, `neighbor_sections`, tập kiểu cạnh; **đo `holdout` lần 2 (cuối)**; nếu chưa đạt ngưỡng thì viết `checks/us2-tuning-stop.md` nêu nguyên nhân còn lại; nếu phần lớn là `unreachable` thì nói rõ vấn đề nằm ở dữ liệu liên kết (research.md R1) và đề xuất quay lại câu hỏi cạnh xuyên topic, **không tự đổi luật C15** (kiểm: có số `holdout` lần 2; có kết luận đạt hoặc báo cáo dừng)
- [x] T037 [US2] Chép các tham số cuối cùng vào `DEFAULTS` trong `tools/kblib/retrieve.py` và `research.md` R3, R4 (thay các hằng "điểm xuất phát" bằng giá trị đã chọn kèm tham chiếu báo cáo tuning); chạy lại `eval` một lần để xác nhận số cuối (kiểm: `DEFAULTS` khớp báo cáo tuning; `unittest` vẫn pass; `reports/kbgraph-eval-<ngày>.md` mới có số cuối)
- [x] T052 [US2] (2026-12-09: thêm `strategy` vào `retrieve` (`default` | `traverse`) theo đề xuất "điểm vào hẹp → duyệt cạnh": `traverse` lấy điểm vào bằng vector hẹp, duyệt **toàn bộ** section của bài kề, kéo heading cha, xếp hạng theo PPR; CLI `--strategy`, MCP `kb_retrieve(strategy=...)`; 5 test mới. Đo (limit 25, MiniLM + thân bài 500): tune 51,0% → **53,8%**, holdout 34,2% → **36,5%**; 2 trang PO/level giữ nguyên 6/4 heading thiếu. Chi tiết: `reports/kbgraph-tuning-2026-12-09.md`)
- [x] T053 [US2] (2026-12-09: thêm `strategy="rerank"` — pool của `traverse` rồi xếp hạng lại theo graph (khoảng cách có trọng số kiểu cạnh) + cosine + điểm vào; param `rerank_w_graph`/`rerank_w_cos`/`rerank_w_seed`/`rerank_k`. Đo (limit 25): tune 53,8% → **55,3%**, holdout 36,5% → **38,0%**; PO page 12/16. Các biến thể "global" (chọn bài theo tóm tắt, tách mệnh đề, hợp nhất) đã thử và **không** cải thiện → không đưa vào code. Chi tiết: `reports/kbgraph-tuning-2026-12-09.md`)
- [x] T054 [US2] (2026-12-09: **đổi SC-001 sang đo ở mức bài** theo người dùng — chỉ cần lấy được trang/bài mà câu hỏi cần, không cần khớp từng heading; `evaluate` tính `recall_article` (số bài cần có trong kết quả / số bài cần) và ghi song song; `spec.md` SC-001 cập nhật. Đo (`default`): limit 25 → tune **76,2%** / holdout **78,4%**, limit 50 → **84,2%** / **83,7%**; vẫn còn vài trang "rộng" dưới 30% ở mức bài)
- [x] T055 [US2] (2026-12-10: thêm `strategy="global"` (mục 2) — kết quả của `default` (duyệt tối thiểu 3 bước) + bổ sung tối đa `global_top` (10) bài có **tóm tắt bài** giống câu hỏi nhất mà chưa có hit, mỗi bài trả về section giống nhất kèm đường đi `ARTICLE_SUMMARY`. Đo (limit 50, MiniLM + thân bài 500): recall bài tune **85,9%** / holdout **85,8%**, trang <30% còn **2 / 1** (3 trang rộng vẫn kém: on-tap-module-2 28,6%, on-tap-module-3 16,7%, use-case-lakeflow-postgres 25%). Chi tiết: `reports/kbgraph-eval-2026-12-10.md`)
- [x] T056 (2026-12-10: **dọn dẹp** — gỡ `strategy="traverse"` và `"rerank"` vì bị lấn át ở SC-001 mới (đo mức bài): `default` 76,2/78,4%, `global` 85,9/85,8% so với `traverse` 59,0/50,3%, `rerank` 58,2/64,5%; gỡ `_retrieve_traverse`, `_retrieve_rerank`, `_weighted_dist`, `_EDGE_STRONG`, `_ancestors`, param `rerank_*`; giữ `default` + `global`; tests gỡ 2 class, CLI test đổi sang `global`; docs: spec FR-010, contracts, mcp. Đo lại sau dọn: recall bài tune 83,6% / holdout 89,1% (33 trang), 3 trang <30%)
- [x] T038 (2026-12-10: người dùng yêu cầu review — đã đọc `reports/kbgraph-eval-2026-12-10.md`, `reports/kbgraph-tuning-2026-12-09.md`, `checks/us2-*.md` và báo cáo lại trong hội thoại; kết luận: SC-002 đạt, SC-001 mức bài 85,9/85,8% với `global` @ limit 50, còn 3 trang <30% — người dùng chọn ghi nhận) 🛑 **DỪNG — người dùng review US2**: xem báo cáo eval cuối, báo cáo tuning, `checks/us2-*.md`

**Checkpoint**: US2 chạy độc lập qua CLI

---

## Phase 5: User Story 3 — Gọi qua MCP cạnh `kb-tools` (P3)

**Goal**: ba tool `kb_graph_build`, `kb_retrieve`, `kb_graph_eval` trong `kb-tools`

**Independent Test**: quickstart.md §5. Gọi tool với cùng câu hỏi, nhận kết quả khớp CLI

- [x] T039 [P] [US3] Viết test `tools/test/test_kb_mcp_graph.py` (bỏ qua nếu không import được `mcp`): `kb_graph_eval` chỉ nhận `page` dạng `serving/<slug>.md` tồn tại; `kb_retrieve` từ chối `question` rỗng hoặc dài hơn 1.000 ký tự, `kind` lạ, `seeds`/`depth`/`limit`/`max_chars` ngoài khoảng bằng `ValueError` có thông báo rõ (FR-016, contracts/mcp.md); `kb_graph_build` mặc định `apply=False`
- [x] T040 [US3] Thêm ba tool vào `tools/kb_mcp.py` theo contracts/mcp.md: `kb_graph_build` và `kb_graph_eval` qua `_run("kb_graph.py", ...)`; `kb_retrieve` gọi `kblib.retrieve.retrieve` **trong tiến trình**, giữ embedder và kết nối DB ở biến mô-đun (nạp ở lần gọi đầu); thiếu `fastembed` thì trả lỗi nêu việc cần làm; **không sửa tool cũ** (kiểm: T039 pass; `git diff`-tương đương: so sánh trước/sau cho thấy chỉ thêm, không đổi tool cũ)
- [ ] T041 [US3] 👤 Người dùng thêm `--with fastembed` (cùng phiên bản đã ghim) vào `args` của `kb-tools` trong `~/.kiro/settings/mcp.json` (và cấu hình Claude Code tương ứng), rồi kết nối lại server. Tôi không tự sửa `mcp.json`
- [x] T042 (2026-12-10: gọi `kb_graph_build` (dry), `kb_retrieve` (câu quickstart §2), `kb_graph_eval` qua MCP; khớp cấu trúc CLI, hai lần gọi cùng `Result`; lần 1 ~3 s (nạp model), lần 2 0,69 s; ghi nhận Q3 trả `ok` thay vì `no_entry_point` (min_cos 0,30 thấp so với MiniLM — đã có ở `checks/us2-query.md`) và MCP không gọi được song song. Chi tiết: `checks/us3-mcp.md`) — Gọi `kb_graph_build`, `kb_retrieve` (câu hỏi quickstart §2), `kb_graph_eval` qua MCP; so với CLI; đo thời gian lần gọi đầu và lần hai của `kb_retrieve`; ghi `checks/us3-mcp.md` (kiểm: `Result` khớp CLI cùng tham số; thời gian ghi lại; lỗi thiếu `fastembed` có thông báo đúng khi thử với môi trường không có nó, nếu thử được)

**Checkpoint**: US3 chạy độc lập

---

## Phase 6: User Story 4 — Quy trình trả lời dùng công cụ (P4)

**Goal**: `CLAUDE.md` mô tả bước truy xuất; có kiểm cơ học cho `## Dựa trên`; constitution có C19

**Independent Test**: trên một câu hỏi mẫu, trang serving sinh ra có `## Dựa trên` là tập con của kết quả công cụ

- [x] T043 [US4] Soạn bản vá cho `CLAUDE.md` mục "Answering questions" và bảng tool MCP, **lưu thành nháp** `specs/002-kb-graph-retrieval/checks/claude-md-patch.md` (chưa sửa `CLAUDE.md`): thêm bước sau khi kiểm `serving/_index.md`: phân loại dạng câu hỏi (`definition`, `comparison`, `example`, `how_it_works`) → gọi `kb_retrieve` → đọc heading trả về → viết câu trả lời; xử lý `no_entry_point` bằng "Gold không ghi …"; nêu `stale`; cuối cùng chạy `check-serving` trước khi lưu trang serving (FR-017). Giữ nguyên Grounding rule (kiểm: nháp chỉ thêm bước, không sửa luật grounding; mọi tên tool và tham số khớp contracts/mcp.md)
- [x] T044 (2026-12-08: người dùng duyệt nháp) 🛑 **DỪNG — người dùng duyệt nháp `CLAUDE.md`** (đây là thay đổi luật vận hành)
- [x] T045 [US4] Áp bản vá đã duyệt vào `CLAUDE.md` (kiểm: `CLAUDE.md` có bước truy xuất và bảng tool MCP có ba tool mới; không đổi đoạn Grounding rule)
- [x] T046 (2026-12-10: walkthrough trọn vòng trên câu hỏi "GraphRAG có những retriever nào và khi nào dùng cái nào" — chưa có trang serving; `kb_retrieve` trả đủ 4 bài GraphRAG mới; trang nháp `serving/graphrag-retrievers-khi-nao-dung.md` qua `check-serving` 10/10 ref (lần đầu 1 ref ngoài kết quả → bỏ ref). Ghi `checks/us4-walkthrough.md`) Thử quy trình mới trên một câu hỏi chưa có trang serving: gọi `kb_retrieve`, viết câu trả lời, chạy `check-serving` trên trang nháp; ghi `checks/us4-walkthrough.md` (kiểm: `## Dựa trên` ⊆ kết quả, hoặc heading ngoài kết quả được nêu rõ; không ghi trang serving khi chưa được người dùng đồng ý)
- [x] T047 (2026-12-10: đã sửa `.specify/memory/constitution.md` lên **1.3.0** — thêm C19 [MỤC TIÊU] với "Kiểm bởi" = `kb_graph.py check-serving`, dẫn chứng `checks/us2-check-serving.md`; thêm dòng lịch sử 1.3.0; "Quy trình phát triển" nhắc công cụ truy xuất) [US4] Sửa constitution lên **1.3.0** (người dùng đã đồng ý thêm C19 ngày 2026-12-07): thêm C19 [MỤC TIÊU] với "Kiểm bởi" là `kb_graph.py check-serving`, dẫn chứng là số từ `checks/us2-check-serving.md`; thêm dòng lịch sử 1.3.0; cập nhật phần "Quy trình phát triển" nhắc công cụ truy xuất (kiểm: constitution ghi đủ C19, dẫn chứng có số đo thật, phiên bản và ngày đổi)

---

## Phase 7: Polish và nghiệm thu

- [x] T048 (2026-12-10: kiểm chứng xong 7/7 hành vi bằng mutation — gỡ bản sửa → test FAIL → hoàn lại → PASS; bảng 7 dòng trong `checks/test-verification.md`. Ghi chú: (a) phải gỡ 2 chỗ (duyệt section + duyệt bài) vì `alpha/hubby` còn tới được qua cạnh bài↔bài; (g) test đúng là `test_operator_words_are_plain_terms` vì `normalize` đã loại ký tự đặc biệt trước FTS5) Kiểm chứng test (constitution "Kiểm chứng test"): với mỗi hành vi trọng yếu, tạm gỡ bản sửa và xác nhận test fail rồi hoàn lại: (a) bỏ qua cạnh hub, (b) cờ `truncated`, (c) bỏ dấu `đ` trong `normalize`, (d) hoà điểm RRF theo id, (e) dùng lại vector theo `embed_sha1`, (f) `save_graph` trong một giao dịch, (g) `fts_query` thoát ký tự đặc biệt; ghi `checks/test-verification.md` (kiểm: bảng 7 dòng, mỗi dòng ghi test đã fail khi gỡ và đã pass sau khi hoàn lại)
- [x] T049 (2026-12-10: đã chạy — unittest 275 test (1 lỗi môi trường có sẵn), kb_audit 0 vi phạm mới, build 2 lần cùng hash và 0 vector tính lại; `checks/final.md` ghi SC-001 CHƯA ĐẠT — recall bài 85,9%/85,8% nhưng còn 3 trang <30%, người dùng chọn ghi nhận) Chạy toàn bộ kịch bản quickstart.md §1–§5 từ đầu trên vault thật; chạy `unittest discover` và `kb_audit --baseline`; ghi `checks/final.md` với từng tiêu chí SC-001 … SC-006: đạt, không đạt, hay chưa đo, kèm số (kiểm: mỗi SC có một dòng và một số hoặc lý do "chưa đo")
- [x] T050 (2026-12-10: đã đối chiếu — `spec.md` Status → "Implemented — chờ người dùng nghiệm thu", gỡ [NEEDS CLARIFICATION] của SC-002 bằng số đo 2026-12-10; `quickstart.md` §1 cập nhật 266 bài / 3.316 section / 1.604 / 981 cạnh; `contracts/cli.md` + `--strategy`; `contracts/kblib-api.md` + `strategy` + `body_lead`; `data-model.md` + `body_lead` + cột `sections.body_lead`; `contracts/mcp.md` + `strategy`) Đồng bộ tài liệu với thực tế: sửa `contracts/`, `data-model.md`, `quickstart.md` chỗ nào code đã khác thiết kế; đổi `Status` trong `spec.md` thành "Implemented — chờ người dùng nghiệm thu" (kiểm: không còn `[NEEDS CLARIFICATION]` chưa được trả lời; mọi tham số trong contracts khớp `DEFAULTS` và CLI thật)
- [ ] T051 🛑 **DỪNG — người dùng nghiệm thu**: đọc `checks/final.md`, thử vài câu hỏi tự chọn, duyệt hay yêu cầu sửa

---

## Phụ thuộc và thứ tự

- Phase 1 → Phase 2 → US1 → (T014 duyệt) → US2 → (T038 duyệt) → US3 → US4 → Polish.
- T003 (cài `fastembed`) chặn mọi task chạy embedding thật (T016 trở đi cho phần model, T018, T025, T030). Test tầng 1 với `FakeEmbedder` (T015, T019, T021) không bị chặn.
- T033–T036 chỉ chạy khi T032 cho thấy `tune` chưa đạt; mỗi nấc chỉ làm khi nấc trước chưa đủ.
- T047 (constitution) chờ T031 có số đo.

## Song song

- Phase 2: T004, T006, T007 song song; T005 sau T004; T008 sau T007; T009 sau T008.
- US2: T015, T019, T021, T023, T028 (test và kiểm tĩnh, khác file) có thể viết song song; implement theo thứ tự T016 → T020 → T022 → T029.

## Chiến lược triển khai

1. **MVP = US1** (T001–T014): graph đúng và báo cáo; chưa cần embedding.
2. **US2** là phần có giá trị truy xuất; dừng ở T027 để xem kết quả thật trước khi đo, và ở T032 trước khi tuning.
3. **US3, US4** đóng gói và đổi quy trình; chỉ làm sau khi US2 được duyệt.

## Bảng phủ yêu cầu (kiểm tra chéo spec ↔ tasks)

| Yêu cầu | Task |
| --- | --- |
| FR-001 chỉ cạnh gold ghi | T010, T011 |
| FR-002 chỉ qua `kblib.gold` | T011, T023 |
| FR-003 giữ tên quan hệ, bỏ tên lạ | T010, T011 |
| FR-004 giữ câu lý do | T010, T011 |
| FR-005 hub | T010, T019, T020 |
| FR-006 không ghi nguồn | T010, T013, T023, T025 |
| FR-007 mạng | T018, T023 |
| FR-008 nội dung và đường đi | T019, T020 |
| FR-009 tất định | T019, T020, T026 |
| FR-010 tham số và độ sâu | T019, T020 |
| FR-011 không dấu | T004, T005, T019 |
| FR-012 không có điểm vào | T019, T020, T026 |
| FR-013 `kind` | T019, T020 |
| FR-014 graph cũ | T010, T011, T019 |
| FR-015 báo cáo dựng | T010, T012, T013 |
| FR-016 tool MCP | T039–T042 |
| FR-017 `check-serving` và `CLAUDE.md` | T028, T029, T043–T046 |
| FR-018 không viết lại gold | T019, T020 |
| FR-019 một file SQLite | T008, T009 |
| FR-020 embedding bắt buộc | T015, T016, T021, T022 |
| FR-021 vector tăng dần | T021, T022, T025 |
| FR-022 nguyên nhân bỏ sót | T028, T029, T030 |
| SC-001 recall | T030, T032–T037 |
| SC-002 thời gian | T013, T018, T025, T026, T042 |
| SC-003 dựng lặp | T010, T025 |
| SC-004 văn bản khớp | T019, T020 |
| SC-005 không bỏ cạnh âm thầm | T010, T012, T013 |
| SC-006 không đổi nguồn | T010, T013, T025 |
