# Feature Specification: kblib theo khung GraphRAG retrievers

**Feature Branch**: `006-graphrag-retrievers` (vault không dùng git; chỉ là tên thư mục spec)

**Created**: 2026-12-11

**Status**: Đóng — đã implement và đo (2026-12-11)

**Input**: User description: "Triển khai kblib hiện tại dựa trên khung chung trong bài
`serving/graphrag-retrievers-khi-nao-dung`."

Constitution áp dụng: `.specify/memory/constitution.md` 1.3.0 (C1–C19). Quy trình:
`serving/blueprint-dev-tinh-nang-moi.md`.

## Bối cảnh (đo trên vault 2026-12-11)

| Số đo | Giá trị |
| --- | --- |
| Graph | 270 bài, 3.355 section, 1.637 cạnh section, 992 cạnh bài ↔ bài, 1 hub |
| Eval 34 trang, `limit` 50 (`reports/kbgraph-eval-2026-12-11.md`) | recall TB 55,8%, recall chuẩn hoá 56,0%, **recall bài 86,0%** |
| Miss (334) | `beyond_depth` 172, `ranked_below_limit` 94, `seed_cap` 64, `no_entry_point` 4 |
| Baseline strategy (spec 005) | `global` recall bài 82,5/89,7; `default` 79,8/87,8 |
| `kind` | 1 ca walkthrough: bỏ `kind` cho 7/15 heading vs 2/15 khi đặt `kind` |

Khung GraphRAG (`serving/graphrag-retrievers-khi-nao-dung.md`): **query processor → retriever →
organizer (reranking nằm ở đây) → generator → data source**, và quy tắc "chọn retriever theo dạng câu
hỏi × chi phí dựng graph". Đối chiếu cho thấy `kblib` hiện mới là **retriever** (biến thể graph-enhanced
vector search); query processor và generator do phiên Claude làm; organizer bị gộp vào blend
`0,3·PPR + 0,7·RRF`; data source là đồ thị bài/section, không có entity/cộng đồng.

Mục tiêu spec này: hoá **query processor** và **organizer** thành tầng tất định trong `kblib`, và mở rộng
tầng tóm tắt đang nền tảng cho `global` — tất cả trong ràng buộc hiện có (deterministic, offline, không
gọi LLM lúc build/query).

## User Scenarios & Testing *(mandatory)*

Người dùng ở đây là **phiên Claude trả lời câu hỏi** (gọi `kb_retrieve` / `kb_graph.py query`, rồi viết
câu trả lời theo luật "chỉ từ gold") và **người giữ vault** (kiểm tra công cụ đã theo khung GraphRAG).

### User Story 1 - Query processor tất định + quy tắc chọn retriever (Priority: P1)

Phiên Claude đưa câu hỏi vào `kb_retrieve` / `kb_graph.py query`. Công cụ chạy một bước **query processor
tất định, không LLM**: chuẩn hoá câu hỏi, phân loại dạng câu hỏi (cụ thể ↔ rộng/toàn cục), chọn
`strategy` (`default`/`global`) theo đúng quy tắc "khi nào dùng cái nào" của khung GraphRAG, rồi đưa
vào retriever. `kind` do người gọi truyền (mặc định `None`) — không tự đặt (đo thấy tự lọc cạnh làm mất
heading). Người gọi vẫn ghi đè được.

**Why this priority**: `kind`/`strategy` hiện do người chọn tay; `kind` đang yếu (7/15 vs 2/15); câu hỏi
rộng cần `global` nhưng người gọi không biết. Đây chính là thành phần **query processor** trong khung chung.

**Independent Test**: Trên eval 34 trang, chạy **không truyền** `kind`/`strategy`, so recall bài với baseline
(`global` 82,5/89,7; `default` 79,8/87,8).

**Acceptance Scenarios**:

1. **Given** một câu hỏi, **When** gọi query, **Then** `Result` ghi rõ dạng câu hỏi, `strategy`, `kind` đã
   chọn (để người đọc kiểm).
2. **Given** câu hỏi rộng cần nhiều bài, **When** phân loại, **Then** chọn `global`.
3. **Given** câu hỏi cụ thể trong một bài, **Then** chọn `default`.
4. **Given** câu hỏi thiếu dấu / viết hoa / diễn đạt khác, **Then** vẫn phân loại đúng (không chỉ khớp
   nguyên văn).
5. **Given** người truyền `kind`/`strategy`, **Then** giá trị người truyền thắng.
6. **Given** bộ eval hiện có, **Then** recall bài **không giảm** so với baseline (gate).
7. **Given** không có nội dung khớp, **Then** vẫn trả `no_entry_point`, không đoán.

---

### User Story 2 - Mở rộng tầng tóm tắt cho `global` (Priority: P2)

Hiện `global` chỉ thêm **tóm tắt bài**. US2 mở rộng thành tầng tóm tắt **bài + topic** (tóm tắt topic lấy
từ `gold/<topic>/_index.md`) để câu hỏi rộng tìm đúng bài hơn, giữ lợi ích recall bài đã đo được.

**Why this priority**: Đây là mức rẻ nhất trong họ global community summary và là thứ **đã đo dương**
(+2–3 điểm recall bài). Ràng buộc: gate theo recall bài, vì `global` đổi recall heading lấy recall bài.

**Independent Test**: Trên eval 34 trang, chạy `global` có tầng tóm tắt mới, so recall bài với baseline
82,5/89,7.

**Acceptance Scenarios**:

1. **Given** câu hỏi rộng, **When** `global`, **Then** tóm tắt topic và bài tham gia chọn bài bổ sung.
2. **Given** eval 34 trang, **Then** recall bài ≥ 82,5/89,7 (không giảm).
3. **Given** trùng nội dung giữa tóm tắt topic và bài, **Then** không sinh hit trùng (FR-009).
4. **Given** `global_top = 0`, **Then** hành vi đúng như `default` (không đổi kết quả cũ).

---

### User Story 3 - Organizer: đóng gói ngữ cảnh (Priority: P3)

Sau retriever, một tầng **organizer** riêng đóng gói kết quả trước khi trả về: gộp hit trùng nội dung, đa dạng
ngữ cảnh, đóng gói quan hệ cha/con trong bài, và tuỳ chọn xếp hạng lại theo cấu trúc graph. Mặc định
không đổi kết quả hiện có; mọi thay đổi phải gate theo recall bài.

**Why this priority**: Khung GraphRAG đặt reranking/organizer là một tầng riêng (giữa retriever và generator).
`kblib` hiện chỉ có một dòng trộn PPR+RRF. Tầng này rẻ, deterministic, nhưng chưa có số đo xác nhận, nên đặt
sau US1/US2 và yêu cầu gate chặt.

**Independent Test**: Trên eval 34 trang, bật/tắt organizer và so recall bài; bật organizer không làm giảm
recall bài.

**Acceptance Scenarios**:

1. **Given** nhiều hit trùng nội dung, **When** organizer, **Then** gộp còn một hit và ghi nguồn trùng.
2. **Given** các hit cùng bài/cha, **Then** organizer đóng gói thành ngữ cảnh cha mà không tốn slot hit.
3. **Given** eval, **Then** recall bài không giảm; nếu có xếp hạng lại, gate theo recall bài (vì `rerank`
   cũ đã hại recall bài).
4. **Given** tắt organizer, **Then** hành vi đúng như hiện tại.
5. **Given** organizer, **Then** đường đi và điểm số cũ vẫn còn để truy vết.

---

### Edge Cases

- Câu hỏi rỗng / quá dài / tham số sai: giữ nguyên kiểm hiện có (`validate_params`).
- Câu hỏi chỉ có stopword / một token: rơi về `default`, `kind=None`.
- Không phân loại được dạng câu hỏi: mặc định `default`, không làm hỏng kết quả.
- `kind` không hợp lệ: báo lỗi rõ, không âm thầm bỏ.
- Graph cũ hơn gold: giữ cảnh báo `stale` như hiện tại.
- Hub: giữ chính sách bỏ cạnh hub mặc định (`include_hubs=False`).
- Không có bài bổ sung cho `global`: trả kết quả `default` như cũ.
- Organizer gộp hit phải giữ nguyên văn nội dung gold và trích dẫn `^[doc_id#sN]`.

## Requirements *(mandatory)*

### Functional Requirements

**Query processor (US1)**

- **FR-001**: Hệ thống MUST có một bước query processor tất định, không gọi LLM hay mạng, chạy trước
  retriever.
- **FR-002**: Query processor MUST chuẩn hoá câu hỏi (dấu, hoa/thường, khoảng trắng) bằng bộ chuẩn hoá
  dùng chung của vault.
- **FR-003**: Query processor MUST phân loại câu hỏi thành ít nhất hai lớp (cụ thể / rộng-toàn cục) theo
  quy tắc "khi nào dùng cái nào" của khung GraphRAG. Quy tắt cụ thể: tín hiệu rộng/toàn cục → `global`,
  còn lại → `default`; `kind` mặc định `None` (xem `research.md#R1`).
- **FR-004**: Khi người không truyền `strategy`, hệ thống MUST mặc định `global` (recall bài tốt nhất).
  Khi `auto=True`, query processor chọn `strategy` theo phân loại; `kind` do người gọi truyền (mặc định
  `None`), không tự đặt. Người gọi ghi đè được.
- **FR-005**: `Result` MUST ghi dạng câu hỏi, `strategy`, `kind` đã dùng.
- **FR-006**: Phân loại MUST tất định: cùng câu hỏi và cùng dữ liệu → cùng phân loại.
- **FR-007**: Không phân loại được thì MUST mặc định `default` và giữ nguyên hành vi cũ.

**Tầng tóm tắt (US2)**

- **FR-008**: Hệ thống MUST mở rộng `global` để tóm tắt mức topic (từ `gold/<topic>/_index.md`) tham gia
  chọn bài bổ sung, bên cạnh tóm tắt bài.
- **FR-009**: Tóm tắt MUST suy từ chữ gold, không gọi LLM; trùng nội dung phải không sinh hit trùng.

**Organizer (US3)**

- **FR-010**: Hệ thống MUST có tầng organizer riêng, hoạt động trên kết quả retriever, tất định.
- **FR-011**: Organizer MUST gộp hit trùng nội dung và đóng gói ngữ cảnh cha/con mà không thay đổi nội dung
  gold.
- **FR-012**: Organizer phải có cờ bật/tắt; tắt thì hành vi đúng như hiện tại.

**Phạm vi phủ đủ**

- **FR-013**: Trước khi đo US1, hành vi phải thêm câu hỏi eval cô lập query processor (tránh lỗi `fts_code`:
  tính năng đúng mà không câu nào chạm tới).
- **FR-014**: Mọi thay đổi MUST không làm giảm recall bài baseline trên eval hiện có.

### Key Entities

- **QueryPlan**: kết quả query processor — dạng câu hỏi, `strategy`, `kind`, câu hỏi đã chuẩn hoá.
- **SummaryLayer**: tóm tắt mức topic và mức bài dùng cho `global`.
- **OrganizerOutput**: kết quả sau organizer — danh sách hit đã gộp/đóng gói, nguồn trùng, ngữ cảnh cha.
- **Baseline số**: recall bài `global` 82,5/89,7 và `default` 79,8/87,8 trên eval 34 trang.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Mặc định (`global`) đạt recall bài ≥ 82,5/89,7 trên 34 trang; bật `--auto` không dưới baseline
  `default` (79,7/87,8) và không phá C19 (`check-serving`).
- **SC-002**: Trên câu hỏi eval mới cô lập query processor, phân loại `scope` đúng ≥ ngưỡng người duyệt
  (đề xuất 80%).
- **SC-003**: `global` mở rộng tầng tóm tắt giữ được recall bài ≥ 82,5/89,7.
- **SC-004**: Bật organizer không làm giảm recall bài; mặc định tắt thì kết quả y hệt hiện tại.
- **SC-005**: Mọi kết quả truy vết được dạng câu hỏi / strategy / kind; không gọi LLM hay mạng; thời gian
  truy vấn không tăng đáng kể.

## Assumptions

- Người gọi vẫn ghi đè được `kind`/`strategy`; query processor chỉ làm khi người không truyền.
- Bộ eval được phép mở rộng thêm câu hỏi do người/LLM viết (để FR-013).
- Không đổi constitution trong spec này.
- Graph hiện có (270 bài, 3.355 section) là dữ liệu dùng để đo.

## Out of Scope

- Hypothetical question retriever, community summary thật (Louvain/Leiden + LLM), entity traversal,
  reranker mới (G-RAG/G-Retriever) — đều cần LLM hay model thứ hai, hoặc đã đo trung tính–có hại; nếu muốn
  là **thay đổi constitution**, không phải increment.
- Generator (phiên Claude vẫn viết câu trả lời); sửa link gold; đổi C19.
- Đổi tham số xếp hạng đã cạn (PPR/FTS/edge) — ngoài phạm vi, đã đo ở spec 002/005.
