# Tasks: kblib theo khung GraphRAG retrievers

**Input**: Design documents from `specs/006-graphrag-retrievers/` (plan.md, spec.md, research.md,
data-model.md, contracts/, quickstart.md).

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/.

**Tests**: Vault dùng `unittest` (stdlib). Theo blueprint `dev-tinh-nang-moi`, mỗi US có test tầng 1
trước khi implement; mỗi bug quay lại thành fixture + test.

**Organization**: Task nhóm theo user story; mỗi story độc lập kiểm được.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: chạy song song được (khác file, không phụ thuộc).
- **[Story]**: US1/US2/US3 theo spec.
- Mỗi task ghi đúng đường dẫn file.

## Path Conventions

- Thư viện: `tools/kblib/`
- CLI: `tools/kb_graph.py`; MCP: `tools/kb_mcp.py`
- Test: `tools/test/`; fixture: `tools/test/fixtures/eval_query/`
- Bằng chứng: `specs/006-graphrag-retrievers/checks/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Chuẩn bị baseline và fixture trước khi động vào code.

- [x] T001 Đo baseline trước khi sửa: chạy `python -I -X utf8 tools/kb_graph.py eval --strategy global --limit 50 --json` và `--strategy default --limit 50 --json`, ghi recall bài tune/holdout, recall TB, miss vào `specs/006-graphrag-retrievers/checks/us0-baseline.md` (kỳ vọng global 82,5/89,7; default 79,8/87,8).
- [x] T002 [P] Tạo thư mục `tools/test/fixtures/eval_query/` (trống, kèm một file `.md` mẫu nếu cần).
- [x] T003 [P] Viết fixture `tools/test/fixtures/eval_query/*.md` (FR-013): ≥ 6 câu hỏi cô lập query processor (rộng/toàn cục, cụ thể, paraphrase, thiếu dấu, không khớp), mỗi file có `question` + `based_on` trỏ đúng heading gold và nhãn `expect_scope` (`specific`|`broad`), `expect_kind` (`definition`|`comparison`|`example`|`how_it_works`|null) dùng cho SC-002. Kiểm bằng `kb_graph.py eval --set fixture`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Nền dùng chung cho mọi story — đọc eval mở rộng và mở rộng `Result`.

**⚠️ CRITICAL**: Hoàn thành Phase 2 trước khi vào US nào.

- [x] T004 [P] Mở rộng `tools/kblib/evaluate.py`: `load_pages`/`run_eval` nhận `--set` (`serving`|`fixture`|`all`, mặc định `all`); đọc thêm `tools/test/fixtures/eval_query/*.md` (cùng khuôn `question`/`based_on`). Cập nhật `tools/kb_graph.py` `cmd_eval` và `tools/kb_mcp.py` `kb_graph_eval` theo `contracts/cli.md`. Test `tools/test/test_eval_set.py`.
- [x] T005 [P] Mở rộng `retrieve.Result` trong `tools/kblib/retrieve.py`: thêm `plan: dict | None` và `organized: bool`, cập nhật `to_dict()` (data-model.md `Result.plan`, `Result.organized`). Test `tools/test/test_retrieve.py`.

**Checkpoint**: Nền sẵn sàng — eval đọc được fixture, `Result` ghi được plan/organized.

---

## Phase 3: User Story 1 - Query processor tất định + quy tắc chọn retriever (Priority: P1) 🎯 MVP

**Goal**: Công cụ tự phân loại câu hỏi và chọn `strategy`/`kind` khi người gọi không truyền.

**Independent Test**: Trên eval 34 trang, chạy không truyền `kind`/`strategy`, recall bài không dưới baseline.

### Tests for User Story 1

- [x] T006 [P] [US1] Viết `tools/test/test_query.py`: `classify` (broad/specific, tín hiệu `kind`, câu rỗng, tất định), `merge` (người truyền thắng, `source`), `SCOPE_MARKERS`. Chạy trước, phải **fail**.

### Implementation for User Story 1

- [x] T007 [US1] Tạo `tools/kblib/query.py`: `classify(question) -> QueryPlan`, `merge(...)`, `SCOPE_MARKERS` (data-model.md `QueryPlan.question`, `.normalized`, `.tokens`, `.scope`, `.strategy`, `.kind`, `.source`). Thuần, không I/O, không mạng.
- [x] T008 [US1] Tích hợp `auto` vào `tools/kblib/retrieve.py`: `retrieve(..., auto=True)`; gọi `query.classify`/`merge`, gán `Result.plan`; người truyền `kind`/`strategy` thắng; `auto=False` giữ hành vi cũ (contracts/kblib-api.md).
- [x] T009 [P] [US1] CLI `tools/kb_graph.py`: thêm `--no-auto`, in dòng `QueryPlan` ở bảng kết quả và `--json` (contracts/cli.md).
- [x] T010 [P] [US1] MCP `tools/kb_mcp.py`: `kb_retrieve(..., auto=True)`, trả `plan` (và `organized`) trong JSON; docstring nói rõ người truyền thắng (contracts/cli.md).
- [x] T011 [US1] Kiểm chứng test: gỡ bản sửa `query.classify` hoặc `merge` ra, `test_query` phải **fail**; đặt lại **pass**. Ghi vào `specs/006-graphrag-retrievers/checks/us1-query.md`.
- [x] T012 [US1] Đo US1: (a) đo độ chính xác phân loại trên `tools/test/fixtures/eval_query` (so `expect_scope`/`expect_kind`, ghi số ra `checks/us1-query.md`); (b) `python -I -X utf8 tools/kb_graph.py eval --set all --auto --limit 50` (**không** truyền `--strategy`) trước/sau, recall bài không giảm; (c) `check-serving` các trang serving.

**Checkpoint**: US1 hoàn chỉnh, test độc lập đạt.

---

## Phase 4: User Story 2 - Mở rộng tầng tóm tắt cho `global` (Priority: P2)

**Goal**: `global` dùng tóm tắt mức topic + bài, giữ lợi ích recall bài.

**Independent Test**: `global` trên eval 34 trang giữ recall bài ≥ 82,5/89,7.

### Tests for User Story 2

- [x] T013 [P] [US2] Viết `tools/test/test_summaries.py`: `build` (topic + bài), cắt theo ranh giới heading, bỏ `^[…]`, không rỗng, dedup; `rank`; `best_article`. Chạy trước, phải **fail**.

### Implementation for User Story 2

- [x] T014 [US2] Tạo `tools/kblib/summaries.py`: `build(vault, embedder, index) -> SummaryLayer`, `rank`, `best_article` (data-model.md `SummaryLayer.entries`, `.vectors`, `.model`; `LevelSummary.level`, `.key`, `.text`, `.articles`). Vector cache theo model.
- [x] T015 [US2] Tích hợp vào `_retrieve_global` trong `tools/kblib/retrieve.py`: dùng `SummaryLayer` (topic + bài), dedup theo bài, `global_top=0` fallback về `default` (contracts/kblib-api.md).
- [x] T016 [US2] Kiểm chứng test + đo: gỡ bản sửa ra thì test fail; `eval --strategy global --limit 50` giữ recall bài ≥ 82,5/89,7. Ghi `specs/006-graphrag-retrievers/checks/us2-summaries.md`.

**Checkpoint**: US1 + US2 đều độc lập đạt.

---

## Phase 5: User Story 3 - Organizer: đóng gói ngữ cảnh (Priority: P3)

**Goal**: Tầng organizer gộp trùng/đa dạng/đóng gói cha-con; mặc định tắt.

**Independent Test**: Bật/tắt organizer trên eval; tắt = y hệt hiện tại, bật không giảm recall bài.

### Tests for User Story 3

- [x] T017 [P] [US3] Viết `tools/test/test_organizer.py`: `enable=False` trả y hệt; gộp trùng nội dung; `max_per_article`; `groups` cha/con; giữ `text`/`path`/`cites`; `rerank=False` mặc định. Chạy trước, phải **fail**.

### Implementation for User Story 3

- [x] T018 [US3] Tạo `tools/kblib/organizer.py`: `organize(result, graph, vault, *, enable=True, max_per_article=3, rerank=False) -> OrganizerOutput` (data-model.md `OrganizerOutput.hits`, `.merged`, `.groups`, `.notes`; `Merged.kept`, `.dropped`, `.reason`). Thuần, không ghi file.
- [x] T019 [US3] Tích hợp vào `tools/kblib/retrieve.py` (`organize=False` mặc định, `Result.organized`), CLI `tools/kb_graph.py` `--organize`, MCP `tools/kb_mcp.py` `organize=False` (contracts/cli.md).
- [x] T020 [US3] Kiểm chứng test + đo: gỡ bản sửa ra thì test fail; bật/tắt organizer, recall bài không giảm. Ghi `specs/006-graphrag-retrievers/checks/us3-organizer.md`.

**Checkpoint**: Cả ba US độc lập đạt.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Đóng gói, tài liệu, kiểm cuối.

- [x] T021 [P] Cập nhật `CLAUDE.md`, `AGENTS.md` và skill `answering-from-gold` **nếu** hành vi mặc định đổi (chỉ khi cần); nếu không đổi thì ghi rõ "không cần sửa".
- [x] T022 Chạy `specs/006-graphrag-retrievers/quickstart.md` toàn bộ; đo thời gian query trước/sau (mốc 0,23–0,28 s của spec 002) để ghi SC-005; ghi `specs/006-graphrag-retrievers/checks/final.md`.
- [x] T023 Chạy `python -I -X utf8 -m unittest discover -s tools/test` (toàn suite) và `python -I -X utf8 tools/kb_audit.py --baseline tools/kb_baseline.json`; 0 vi phạm mới.
- [x] T024 [P] Soát doc drift: `contracts/cli.md` (tham số mới), docstring MCP, `data-model.md` nếu đổi; đóng checklist `checklists/retrieval.md` (chỉ đánh `[x]` khi đã review).

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: không phụ thuộc — bắt đầu được ngay.
- **Foundational (Phase 2)**: cần T003 (fixture) để đo; T004/T005 song song được.
- **US1 (Phase 3)**: cần T004, T005.
- **US2 (Phase 4)**: độc lập với US1 (chỉ cần T004/T005) nhưng chạy sau để dễ so sánh.
- **US3 (Phase 5)**: độc lập; chạy sau cùng.
- **Polish (Phase 6)**: cần US mong muốn xong.

### User Story Dependencies

- **US1 (P1)**: sau Foundational; không phụ thuộc US khác.
- **US2 (P2)**: sau Foundational; tích hợp vào `retrieve` nhưng test độc lập.
- **US3 (P3)**: sau Foundational; tích hợp vào `retrieve` nhưng mặc định tắt.

### Parallel Opportunities

- T002 ∥ T003; T004 ∥ T005; T006 ∥ (T009, T010 sau T007/T008); T013 ∥ T017.
- Mỗi US: test viết trước, rồi impl.

---

## Parallel Example: User Story 1

```text
# Viết test trước:
Task T006: tools/test/test_query.py
# Sau khi T007/T008 xong, làm song song:
Task T009: tools/kb_graph.py (--no-auto)
Task T010: tools/kb_mcp.py (auto)
```

---

## Implementation Strategy

### MVP First (US1 only)

1. Phase 1 + Phase 2.
2. Phase 3 (US1).
3. **DỪNG và kiểm độc lập**: recall bài không giảm; check-serving.
4. Nếu đạt → demo; nếu chưa → sửa luật phân loại rồi đo lại (không nới gate).

### Incremental Delivery

1. Setup + Foundational → nền sẵn sàng.
2. US1 → kiểm độc lập → MVP.
3. US2 → kiểm độc lập.
4. US3 → kiểm độc lập.
5. Mỗi US thêm giá trị mà không phá US trước.

---

## Notes

- Mọi thay đổi phải giữ recall bài baseline (FR-014); trượt thì hoàn lại hoặc báo người.
- Không ghi vào `bronze/silver/gold/serving`; không gọi LLM/mạng; không đổi schema `.db`.
- Mỗi lần sửa bug: lưu fixture, viết test tái hiện, sửa ở tầng rẻ nhất, kiểm chứng bằng gỡ bản sửa.
- Đánh `[x]` cho task khi đã hoàn thành và kiểm chứng.
