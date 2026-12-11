# Feature Specification: compile nhanh (fast-compile)

**Feature Branch**: `007-fast-compile`

**Created**: 2026-12-11

**Status**: Draft — chờ người dùng duyệt

**Input**: User description: "tối ưu thời gian compile khi sử dụng skill `compiling-knowledge-base`. Trung bình một
lần compile rất lâu (~10 phút); muốn còn ~1–2 phút nhưng vẫn đảm bảo quality."

Constitution áp dụng: `.specify/memory/constitution.md` 1.3.0 (C1–C19). Quy trình: `serving/blueprint-dev-tinh-nang-moi.md`.

## Bối cảnh đo (2026-12-11)

Đo trên vault hiện tại (50 bronze, 275 silver, 285 gold, 35 serving):

| Bước | Lệnh | Thời gian |
| --- | --- | --- |
| Tìm việc | `kb_compile.py pending` | 0,6 s |
| Section đổi | `kb_compile.py changed` | 1,4 s |
| Sổ sách | `kb_compile.py bookkeep` | 0,8 s |
| Lint | `kb_audit.py --baseline` (toàn vault) | 2,4 s |
| Đối chiếu | `verify_gold.py --article` (1 bài) | 0,7 s |
| Graph | `kb_graph.py build --apply` | 1,3 s |
| **Tổng phần tất định** | | **~7 s** |

**Đo thật một lượt ingest + compile (2026-12-11)** — xem `checks/baseline-eval.md`: một tài liệu mới 23 section,
~6,6 nghìn từ, từ `pending` tới `graph build` mất **441,9 s (~7,4 phút)**, trong đó phần tất định chỉ ~7 s. Vậy
~435 s là **phiên Claude đọc và viết**: đọc bronze, điền 23 mô tả, viết bài gold, đọc verify rồi sửa.

Kết luận: ~10 phút gần như không nằm ở Python mà ở **phiên Claude đọc và viết**: chọn `topic`, điền mô tả từng
section, cắt/sửa bài gold, đọc báo cáo `verify_gold` rồi sửa lặp.

Mục tiêu spec này là **giảm số lượt đọc/viết và số vòng lặp**, không nới cổẩn kiểm tra (C10 phủ đủ, C12 không bịa).

## User Scenarios & Testing *(mandatory)*

Người dùng ở đây là **phiên Claude chạy compile** (người viết phần cần phán đoán) và **người giữ vault** (duyệt kết quả).

### User Story 1 - Một lệnh gom phần tất định + một brief duy nhất (Priority: P1)

Phiên Claude không còn gọi rời 6–9 lệnh (`pending`, `silver`, `supersede`, `changed`, `bookkeep`, `audit`,
`verify`, `graph_build`). Thay vào đó là **một lệnh compile nhanh** chạy hết các bước tất định (mặc định vẫn
dry-run; `--apply` mới ghi) và trả về **một brief** gồm đúng những gì còn phải quyết: danh sách tài liệu, `topic`,
bảng section (id, heading, khoảng dòng, loại khối, mô tả đang có), bài gold nhà kèm nội dung hiện tại, và các vi
phạm cơ học. Phiên đọc **một** brief rồi viết/sửa gold, rồi gọi **một** lệnh kiểm cuối (audit + verify + graph).

**Why this priority**: Đây là gốc của mọi khoản tiết kiệm: bớt lượt gọi tool, bớt lượt đọc lặp, và brief là một chỗ
để gắn kèm draft (US2/US3).

**Independent Test**: Trên một vault fixture có 1 tài liệu mới và 1 tài liệu đổi, chạy lệnh compile nhanh: các bước
tất định đã ghi, brief liệt kê đúng section cần viết, và chạy lần hai không đổi gì.

**Acceptance Scenarios**:

1. **Given** vault có bronze chờ, **When** chạy lệnh compile nhanh, **Then** silver/supersede/bookkeep đã ghi đúng
   như chạy từng lệnh rời, và brief liệt kê đúng việc còn lại (chỉ phần phán đoán).
2. **Given** brief, **When** việc còn lại chỉ là sửa index/mô tả, **Then** phiên không cần mở tay bronze/silver/gold.
3. **Given** chạy lần hai ngay sau lần đầu, **Then** không có thay đổi nào (idempotent, FR cũ).
4. **Given** mọi lệnh ghi, **Then** mặc định chỉ in kế hoạch; `--apply` mới ghi (C17).

---

### User Story 2 - Draft mô tả silver tự động (Priority: P2)

Với mỗi section mới, brief đi kèm một **draft mô tả** dựng chỉ từ chính nội dung section (câu đầu + cột bảng + số
khối code), theo cách `compile_dbx_docs.py` đang làm. Phiên chỉ cần duyệt/sửa, không viết từ đầu. Section không đổi
giữ nguyên mô tả cũ (C16).

**Why this priority**: Mô tả là việc viết nhiều mà kiểm tra cơ học dễ (C8). Tự động draft giảm một lượt viết lớn
mà không đổi nghĩa C8.

**Independent Test**: Trên fixture, sinh draft cho một section có bảng + code; `kb_audit` không báo C8 mới; sửa tay
một draft thì báo lỗi đúng chỗ.

**Acceptance Scenarios**:

1. **Given** một section mới, **When** sinh draft, **Then** draft chỉ chứa tên/con số có trong section đó, dài ≤ 2
   câu, không lặp heading (C8).
2. **Given** bronze đổi một section, **When** cập nhật silver, **Then** chỉ section đổi được đánh dấu cần viết lại;
   mô tả và ô gold của section khác giữ nguyên.
3. **Given** draft, **When** người dùng không muốn dùng, **Then** có thể xoá draft và tự viết; draft không bị coi là
   nội dung bắt buộc.

---

### User Story 3 - Draft bài gold tự động cho section mới/đổi (Priority: P3)

[NEEDS CLARIFICATION: đây là khâu quyết định có đạt được ~1–2 phút hay không — xem Q2. Nếu chọn "giữ viết tay" thì
US3 ra khỏi phạm vi v1.]

Brief đi kèm một **draft bài gold** cho từng section mới/đổi, dựng lại từ chính nội dung section: giữ nguyên bảng,
khối code, con số, kèm `^[doc_id#sN]`, và sinh `## Liên kết` chỉ từ quan hệ nguồn ghi rõ (cha→con, hoặc link tới
trang khác trong cùng bộ). Phiên duyệt draft, sửa nơi cần, rồi verify. Cách này làm C10 (phủ đủ) và C12 (không bịa)
đạt theo cấu trúc, vì nội dung được chép từ nguồn chứ không suy đoán.

**Why this priority**: Nếu vẫn viết gold tay cho 13 section thì không thể về 1–2 phút. Draft tự động là chỗ tiết kiệm
lớn nhất, nhưng cần người duyệt vì nó đổi nội dung bài viết.

**Independent Test**: Trên fixture, sinh draft cho một section; `verify_gold` đạt; sửa tay draft thì verify vẫn đạt.

**Acceptance Scenarios**:

1. **Given** một section mới, **When** sinh draft, **Then** draft có heading kèm `^[doc_id#sN]`, giữ nguyên bảng/code/
   con số của section, và có `## Liên kết` chỉ với quan hệ nguồn ghi rõ.
2. **Given** draft, **When** chạy `verify_gold`, **Then** bài đạt (không "thiếu", không "có thể bịa").
3. **Given** draft, **When** người duyệt từ chối, **Then** bỏ draft và viết tay; verify vẫn là cổẩn duy nhất quyết định
   đạt/không.

---

### Edge Cases

- **Bronze rỗng**: không sinh draft, không compile; brief liệt kê như một vấn đề cở (C4).
- **Section chỉ có heading, không có nội dung**: draft mô tả ghi "Heading only" + tên mục con; draft gold giữ nguyên.
- **Section đổi mất nội dung so với bản trước** (lỗi clip, không phải đổi nội dung): brief phải cảnh báo bằng diff, không
  sinh draft gold; đề xuất `kb_clip(new_version=true)` (xem skill `ingesting-web-sources`).
- **Trùng tên heading trong cùng bài**: thêm hậu tố `(2)`, `(3)` để `[[article#heading]]` không mơ hồ.
- **Section bị hai bài nhận**: brief báo, không tự chọn (C11).
- **Chạy lệnh compile nhanh khi không có gì chờ**: brief rỗng, không ghi file, không lỗi.
- **Idempotence**: chạy `--apply` hai lần liên tiếp không đổi lần hai.

## Requirements *(mandatory)*

### Functional Requirements

**Gom lệnh + brief (US1)**

- **FR-001**: Hệ thống MUST có một lệnh compile nhanh chạy được các bước tất định đã có (tìm việc, silver, supersede,
  bookkeep) trong **một** lượt gọi, mặc định chỉ in kế hoạch, `--apply` mới ghi.
- **FR-002**: Lệnh MUST trả về một brief có cấu trúc, đủ để phiên biết: tài liệu nào, `topic`, từng section cần viết
  (id, heading, khoảng dòng, loại khối, mô tả đang có), bài gold nhà kèm nội dung hiện tại, và vi phạm cơ học của các
  file đã sửa.
- **FR-003**: Brief MUST chỉ chứa việc cần phán đoán; không lặp lại nội dung đã ghi tay được.
- **FR-004**: Hệ thống MUST có một lệnh kiểm cuối chạy audit (chỉ file đã sửa), verify (chỉ bài đã sửa) và graph build
  trong **một** lượt gọi.
- **FR-005**: Mọi bước ghi của lệnh compile nhanh MUST đúng như khi chạy từng lệnh rời (cùng kết quả silver/gold/
  `_superseded/`).

**Draft mô tả (US2)**

- **FR-006**: Với section mới, hệ thống MUST sinh draft mô tả chỉ từ nội dung section (câu đầu, cột bảng, số khối code),
  dài ≤ 2 câu, không lặp heading.
- **FR-007**: Section không đổi MUST giữ nguyên mô tả và ô gold cũ (C16); chỉ section đổi được đánh dấu.

**Draft bài gold (US3)**

- **FR-008**: [NEEDS CLARIFICATION: có cho phép sinh draft gold tự động không — xem Q2.]
- **FR-009**: Draft gold MUST giữ nguyên bảng, khối code, con số, định danh của section và cite `^[doc_id#sN]`; không
  thêm thứ nguồn không ghi.
- **FR-010**: `## Liên kết` của draft MUST chỉ chứa quan hệ nguồn ghi rõ, dùng đúng từ vựng quan hệ; không đoán.
- **FR-011**: Draft gold MUST là **nháp**: người duyệt từ chối được, và `verify_gold` là cổẩn duy nhất quyết định đạt.

**Chung**

- **FR-012**: Lệnh compile nhanh MUST không sửa bronze (trừ chuyển bản cũ vào `_superseded/`, C1), không xoá bài
  gold/serving.
- **FR-013**: Lệnh compile nhanh MUST chỉ đọc/ghi offline, không gọi mạng, không gọi LLM từ trong tool (đúng luật
  phân tầng của constitution).
- **FR-014**: Kết quả chạy lệnh compile nhanh phải khớp với chạy từng lệnh rời trên cùng dữ liệu (test so kết quả).

### Key Entities

- **Brief compile**: một cấu trúc dữ liệu (JSON) liệt kê việc còn lại cho phiên Claude; sinh lại được, không ghi vào
  vault.
- **Draft mô tả**: mô tả nháp của một section, suy từ chính nội dung section.
- **Draft bài gold**: bài nháp cho một section/nhóm section, giữ nguyên nội dung nguồn kèm cite.
- **Kết quả kiểm cuối**: audit (file đã sửa), verify (bài đã sửa), trạng thái graph.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Với **cùng tải đã đo** (1 tài liệu mới ~23 section, ~6,6 nghìn từ — `checks/baseline-eval.md`), thời
  gian compile từ lúc gọi lệnh tới lúc xong còn **≤ 120 giây** (hiện trạng: **441,9 s**). Đo bằng đúng quy trình
  đó, trên ≥ 3 lượt compile thật, cùng máy và cùng phiên.
- **SC-002**: `verify_gold` đạt cho **100%** bài đã sửa; `kb_audit --baseline` ra **0 vi phạm mới**.
- **SC-003**: **0** file bronze bị đổi nội dung qua mọi lần chạy (chỉ chuyển bản cũ vào `_superseded/`).
- **SC-004**: Brief phủ **100%** section cần viết của đợt compile; không section nào bị bỏ (so với `kb_compile changed`).
- **SC-005**: Chạy lệnh compile nhanh và chạy từng lệnh rời trên cùng dữ liệu cho **cùng** kết quả silver/gold/
  `_superseded/`.
- **SC-006**: Số lượt gọi tool của phiên Claude trong một đợt compile giảm **≥ 70%** so với quy trình hiện tại.

## Assumptions

- Phiên Claude vẫn là người viết/sửa phần cần phán đoán (topic, cắt bài, link, `## Liên quan`); tool không gọi LLM.
- Vault hiện có (50 bronze, 275 silver, 285 gold) là quy mô tham chiếu; hiệu quả phải đo trên vault thật.
- Các lệnh tất định hiện có (`silver`, `supersede`, `bookkeep`, `changed`, `audit`, `verify_gold`, `kb_graph build`)
  được tái sử dụng, không viết lại.
- Thêm lệnh/sửa `tools/kb_compile.py`, `tools/kb_mcp.py` và sửa skill `compiling-knowledge-base` nằm trong phạm vi.
- Nếu US3 được chọn, phải sửa constitution (C10/C13 hoặc thêm luật "draft gold") theo đúng quy trình constitution.
- Đơn vị "một lần compile" là **một lần gọi lệnh trên mọi thứ pending** [NEEDS CLARIFICATION: xem Q1].
- "Đảm bảo quality" nghĩa là `verify_gold` đạt + audit 0 vi phạm mới + C1 được giữ [NEEDS CLARIFICATION: xem Q3].

## Ngoài phạm vi

- Viết lại nội dung bài gold có sẵn (trừ US3 nếu được chọn), cô đọng bài FoDE, tự gộp nội dung trùng.
- Clip web, serving, gold dashboard, truy xuất (spec 002/006).
- Đổi các lệnh tất định hiện có một cách không tương thích ngược.
- Gọi LLM hay mạng từ trong tool.
