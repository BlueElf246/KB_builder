# Feature Specification: kb-compile — code hoá lệnh compile của vault

**Feature Branch**: `001-kb-compile` (vault không dùng git; chỉ là tên thư mục spec)

**Created**: 2026-12-01

**Status**: Draft — chờ người dùng duyệt

**Input**: User description: "kb-compile: code hoá lệnh "compile" của vault research_space theo constitution C1–C17. Phần
tất định (tìm bronze chờ, nhóm phiên bản, chuyển superseded, doc_id, chia section, khung silver, cột gold, dòng index,
hash từng section) do code làm; lint mở rộng kb_audit có baseline; verify_gold so gold với bronze (phủ đủ, không bịa,
mô tả bám section). Phần phán đoán (topic, mô tả, cắt/viết bài, link) vẫn do LLM/người. Các lỗi thật trong
reports/nightly-*.md thành acceptance criteria."

Constitution áp dụng: `.specify/memory/constitution.md` 1.1.0 (C1–C18). Quy trình: `serving/blueprint-dev-tinh-nang-moi.md`.

## User Scenarios & Testing *(mandatory)*

Người dùng ở đây là **người giữ vault** (bỏ file vào bronze, đọc báo cáo nightly) và **phiên Claude chạy compile /
nightly** (người viết phần cần phán đoán).

### User Story 1 - Khung silver tất định (Priority: P1)

Người giữ vault bỏ một file mới (hoặc bản mới của file cũ) vào bronze. Một lệnh tìm ra file chờ compile, nhận ra nó là
bản mới của tài liệu nào, chọn bản mới nhất, chuyển bản cũ vào `_superseded`, rồi sinh file silver đủ mọi phần tất
định: front matter (bronze, sha1, source_url, ngày), bảng section (id, heading, khoảng dòng, loại khối) và hash từng
section. Chỉ còn trống `topic`, `doc_type`, `language` và cột mô tả để phiên Claude điền.

**Why this priority**: Đây là gốc của mọi section id và trích dẫn `^[doc_id#sN]`. Hiện có ba bộ tách heading lệch nhau
và lỗi mất dòng NSC-4653 L197 xuất phát từ đây (C5, C6).

**Independent Test**: Chạy lệnh trên một thư mục bronze mẫu (fixture) gồm file mới, file đổi và hai phiên bản. Kết quả là
silver đúng khung, bản cũ đã chuyển, và chạy lại lần hai không đổi gì.

**Acceptance Scenarios**:

1. **Given** một file bronze chưa có silver, **When** chạy compile silver, **Then** có file silver với đủ trường tất
   định, mỗi heading ngoài khối code (cả ```` ``` ```` lẫn `~~~`) là một dòng `s<N>`, và các khoảng dòng phủ kín file
   không hở, không chồng.
2. **Given** bronze NSC-4653 (fixture), **When** sinh bảng section, **Then** dòng 197 thuộc section s24 (lỗi nightly
   2026-11-25 không tái diễn).
3. **Given** 4 bản GORIC-3687 cùng `source`, hai bản hoà `created`, **When** chạy, **Then** bản thắng là bản có mtime
   mới hơn, 3 bản còn lại vào `bronze/_superseded/GORIC-3687/` với tên giữ nguyên, và silver liệt kê đủ 3 bản kèm
   sha1 trong danh sách `superseded:` gọn.
4. **Given** hai file GORIC-3378 có URL dạng `viewpage.action?pageId=341382952` và `/pages/341382952/…`, **When** nhóm
   phiên bản, **Then** chúng là một tài liệu.
5. **Given** hai file All Code Is Slop cùng video nhưng doc_id khác (transcript và slide), **When** nhóm phiên bản,
   **Then** chúng **không** bị coi là phiên bản của nhau.
6. **Given** file bronze 0 byte, **When** chạy, **Then** file bị từ chối, không có silver, và có trong danh sách vấn đề.
7. **Given** file silver đã có mô tả và cột gold do LLM viết, **When** bronze đổi một section, **Then** chỉ dòng của
   section đổi được đánh dấu cần viết lại; mô tả và cột gold của các section khác giữ nguyên.
8. **Given** bất kỳ lần chạy nào, **Then** sha1 của mọi file bronze còn lại ở chỗ cũ không đổi (C1).

---

### User Story 2 - Lint chặn lỗi cơ học, có baseline (Priority: P2)

Sau mỗi lần compile và trong nightly, bộ kiểm tra hiện có của vault báo thêm các lỗi cơ học mới. Vi phạm cũ nằm trong
baseline, chỉ vi phạm mới bị báo là lỗi, và baseline chỉ được ngắn đi. Mỗi thông báo nói luật nào, file:dòng nào, sửa
thế nào.

**Why this priority**: Bắt ngay khi viết những lỗi hiện chỉ lộ khi người đọc báo cáo nightly (C4, C6, C7, C8, C15).

**Independent Test**: Chạy bộ kiểm trên fixture chứa từng lỗi đã biết; mỗi fixture cho đúng một vi phạm mới. Chạy trên
vault thật ra 0 vi phạm mới sau khi lập baseline.

**Acceptance Scenarios**:

1. **Given** silver có `doc_type: design` (không thuộc danh sách), **When** lint, **Then** báo vi phạm C7, trừ khi
   danh sách cho phép đã có `design`.
2. **Given** silver mà khoảng dòng các section bỏ sót một dòng bronze, **When** lint, **Then** báo vi phạm C6 kèm số dòng.
3. **Given** bài gold có `[data-model.md](../data-model.md#x)`, **When** lint, **Then** báo vi phạm C15 kèm dòng.
4. **Given** mô tả section dài hơn 2 câu hoặc lặp lại đúng heading, **When** lint, **Then** báo vi phạm C8.
5. **Given** bronze 0 byte trong hàng chờ, **When** lint, **Then** báo vi phạm C4.
6. **Given** baseline có N vi phạm cũ, **When** cập nhật baseline mà có vi phạm mới, **Then** từ chối thêm; baseline
   chỉ được giảm.
7. **Given** cả vault (~226 bronze, ~242 trang gold), **When** chạy toàn bộ lint, **Then** xong dưới 10 giây.
8. **Given** bài gold không có `## Liên kết`, **When** lint, **Then** báo vi phạm C18. 175 bài hiện thiếu nằm trong
   baseline, nên bài mới thiếu mục này mới làm lint báo lỗi.

---

### User Story 3 - Đối chiếu gold với bronze (Priority: P3)

Sau một đợt compile, một lệnh chỉ đọc so mỗi bài gold với các section bronze mà nó nhận. Lệnh này báo: phần thiếu (bảng,
khối code, con số, định danh có trong section mà bài không có), phần có thể bịa (định danh hay con số có trong bài mà
không có trong nguồn), và mô tả silver không bám section. Báo cáo là bằng chứng cho người duyệt; lệnh không sửa gì.

**Why this priority**: Phủ đủ (C10), không bịa (C12) và mô tả bám section (C8) hiện không máy nào kiểm. Bộ sách FoDE
bằng 46–75% số từ của nguồn từ 2026-11-25 mà chưa ai biết thiếu gì.

**Independent Test**: Chạy trên fixture có một bài gold cố ý thiếu một bảng và thêm một con số lạ. Báo cáo chỉ ra đúng
hai chỗ đó.

**Acceptance Scenarios**:

1. **Given** section có 3 khối code và bài nhà chỉ có 2, **When** đối chiếu, **Then** báo thiếu 1 khối code kèm section id.
2. **Given** bài gold nêu một con số không có trong bất kỳ section nào nó nhận, **When** đối chiếu, **Then** báo "có
   thể bịa" kèm dòng trong bài.
3. **Given** mô tả silver của FoDE s705/s706 nói về phần index trong khi section là tiểu sử tác giả và colophon,
   **When** đối chiếu, **Then** cả hai bị báo "mô tả không bám section".
4. **Given** bài gold được viết bằng tiếng Việt từ nguồn tiếng Anh, **When** đối chiếu, **Then** chỉ so những thứ
   không phụ thuộc ngôn ngữ (bảng, khối code, con số, định danh trong backtick, tên riêng), không so câu chữ.
5. **Given** 20 bài FoDE hiện bằng 46–75% số từ nguồn, **When** đối chiếu, **Then** mỗi bài thiếu bị báo **không
   đạt**, kèm danh sách bảng / khối code / con số / định danh thiếu theo từng section (FR-021).
6. **Given** 67 bài gold viết tay, **When** đối chiếu, **Then** báo cáo có tỉ lệ heading được liên kết của từng bài
   (hiện 631/833) và danh sách heading mồ côi (FR-023).

---

### User Story 4 - Sổ sách gold tự điền (Priority: P4)

Sau khi phiên Claude viết hoặc sửa bài gold, một lệnh tự điền cột `gold` trong silver từ các trích dẫn `^[...]` của bài,
thêm dòng thiếu vào `_index.md` / `_master-index.md`, và liệt kê các bài nhà cần sửa vì section nguồn đã đổi.

**Why this priority**: Đây là việc nightly đang làm tay như "safe fix". Nó phụ thuộc US1 (hash từng section) để biết bài
nào phải sửa (C14, C16).

**Independent Test**: Trên fixture, xoá cột gold và một dòng index. Lệnh khôi phục đúng như cũ. Đổi một section bronze
thì lệnh liệt kê đúng một bài nhà.

**Acceptance Scenarios**:

1. **Given** bài gold có heading `^[X#s3-s5]` và silver X có ô gold trống ở s3–s5, **When** chạy, **Then** ba ô được
   điền `[[bài#heading]]`.
2. **Given** một section được hai bài nhận, **When** chạy, **Then** không điền ô đó mà báo vi phạm C11.
3. **Given** bronze đổi chỉ ở section s8, **When** chạy, **Then** danh sách cần sửa chỉ gồm bài nhà của s8. Khác với
   nightly 2026-11-20, không cần đọc lại cả file.

### Edge Cases

- File không có heading: chia thành nhóm đoạn `p<N>` khoảng 300 từ.
- Heading nằm trong khối code, hoặc khối code mở bằng `~~~` chứa ```` ``` ````: không tính là heading.
- Trùng tên khi chuyển vào `_superseded/<doc_id>/`: thêm ` (2)`, ` (3)`… trước `.md`.
- File chỉ đổi CR/LF: không coi là thay đổi (C2).
- Silver cũ (225 file) được tạo bằng nhiều cách khác nhau: bộ tách mới có thể cho id hoặc khoảng dòng khác. Khác biệt
  được báo cáo và đưa vào baseline, không tự viết lại (vì sẽ làm gãy trích dẫn trong gold).
- Bronze trong `_superseded/` không bao giờ được compile lại hay chuyển ngược.
- Bronze có file đính kèm trong `bronze/attachments/`: không bao giờ di chuyển.
- Bộ `databricks-docs` (174 trang, script compile riêng): dùng chung bộ tách section, giữ cách sinh mô tả riêng của nó.

## Requirements *(mandatory)*

### Functional Requirements

**Silver tất định (US1)**

- **FR-001**: Hệ thống MUST tìm mọi bronze chờ compile: chưa có silver, hoặc sha1 (bỏ CR) khác silver và khác mọi
  bản trong danh sách `superseded:`.
- **FR-002**: Hệ thống MUST nhóm phiên bản theo `source` đã chuẩn hoá hoặc theo doc_id, và chọn bản mới nhất theo
  `created`, hoà thì theo mtime.
- **FR-003**: Hệ thống MUST chuyển bản cũ vào `bronze/_superseded/<doc_id>/` chỉ sau khi bản mới nhất đã có silver,
  giữ tên file, và không làm gì khác với bronze.
- **FR-004**: Hệ thống MUST gán doc_id: số ticket nếu tên file hoặc title có dạng ticket (ví dụ `GORIC-3378`), nếu
  không thì slug tên file. doc_id đã có thì giữ nguyên.
- **FR-005**: Hệ thống MUST dùng **một** bộ tách section duy nhất cho mọi công cụ của vault. Section id theo quy ước
  `s0`/`s<N>`/`p<N>` của CLAUDE.md.
- **FR-006**: Hệ thống MUST sinh bảng section gồm id, đường dẫn heading, khoảng dòng `L<a>-<b>` và loại khối (`prose`,
  `table`, `code:<ngôn ngữ>`). Các khoảng dòng phủ kín file.
- **FR-007**: Hệ thống MUST lưu hash nội dung của từng section trong silver, để lần sau biết section nào đổi.
- **FR-008**: Hệ thống MUST nhận `topic` do phiên Claude chọn trước khi ghi silver mới (silver nằm đúng
  `silver/<topic>/`, không có thư mục trung gian), và để trống (đánh dấu `TODO`) `doc_type`, `language` và mô tả. Khi refresh, hệ
  thống MUST giữ nguyên mô tả và cột gold của section không đổi.
- **FR-009**: Hệ thống MUST từ chối bronze rỗng và ghi vào danh sách vấn đề.
- **FR-010**: Chạy hai lần liên tiếp trên cùng dữ liệu MUST không thay đổi gì ở lần hai.

**Lint (US2)**

- **FR-011**: Bộ kiểm tra hiện có MUST thêm các luật: C4 bronze rỗng; C6 khoảng dòng phủ kín; C7 `topic` và
  `doc_type` thuộc danh sách; C8 mô tả 1–2 câu, không lặp heading; C15 không có link Markdown tương đối trong gold.
- **FR-012**: Mỗi thông báo MUST có mã luật, file:dòng và cách sửa.
- **FR-013**: Vi phạm cũ MUST nằm trong baseline. Chỉ vi phạm mới làm lệnh báo lỗi. Cập nhật baseline MUST từ chối
  thêm vi phạm.
- **FR-014**: Lint MUST chỉ đọc, chạy offline.

**Đối chiếu (US3)**

- **FR-015**: Lệnh đối chiếu MUST so mỗi bài gold với các section trong `sources` của nó: số bảng, số khối code, con
  số, định danh trong backtick, tên riêng.
- **FR-016**: Lệnh MUST báo "có thể bịa" cho con số hoặc định danh có trong bài mà không có trong nguồn, kèm dòng.
- **FR-017**: Lệnh MUST báo mô tả silver có tên hoặc con số không có trong section đó.
- **FR-018**: Lệnh MUST chỉ đọc, ghi báo cáo, không sửa silver hay gold.

**Sổ sách gold (US4)**

- **FR-019**: Hệ thống MUST điền ô gold trống khi đúng một bài nhận section đó. Section bị hai bài nhận thì báo, không điền.
- **FR-020**: Hệ thống MUST thêm dòng thiếu vào `_index.md` / `_master-index.md`, mô tả lấy từ câu đầu phần tóm tắt
  của bài, và liệt kê bài nhà của các section đã đổi.

**Phạm vi phủ đủ**

- **FR-021**: Lệnh đối chiếu MUST áp kiểm tra phủ đủ cho mọi topic, kể cả bộ sách *Fundamentals of Data Engineering*:
  phần thiếu là **không đạt**, không có ngoại lệ "cô đọng" (người dùng chọn 2026-12-01). Viết lại 20 bài FoDE là việc
  nội dung, ngoài spec này; spec chỉ cần báo cáo liệt kê đủ chỗ thiếu để làm việc đó.

**Liên kết section (C18)**

- **FR-022**: Lint MUST báo bài gold không có mục `## Liên kết` (C18). 174 bài `databricks-docs` và 1 bài
  `de-learning-resources` hiện thiếu đi vào baseline.
- **FR-023**: Lệnh đối chiếu MUST ghi, cho mỗi bài, tỉ lệ heading nội dung có mặt trong ít nhất một dòng `## Liên kết`,
  và liệt kê heading mồ côi. Đây là số đo, không phải vi phạm, vì luật "không link hơn là đoán link" cho phép heading
  không có liên kết.
- **FR-024**: Công cụ sinh bài tự động (bộ `databricks-docs`) MUST sinh mục `## Liên kết` chỉ từ quan hệ mà nguồn
  ghi rõ: heading cha → heading con (`DETAILS`), hoặc đoạn có link tới heading khác trong cùng trang. Không đoán quan hệ.

**Ngoài phạm vi**

- Viết hoặc sửa nội dung bài gold (kể cả viết lại 20 bài FoDE), chọn topic, cắt bài, chọn quan hệ cho `## Liên kết`
  trong bài viết tay, đặt `## Liên quan`: vẫn do phiên Claude hoặc người.
- Gọi LLM từ bên trong công cụ: phần phán đoán vẫn do phiên Claude (compile tay hoặc nightly) làm.
- Tự sửa silver cũ cho khớp bộ tách mới, tự gộp nội dung trùng giữa các bài gold.
- Clip web (đã có `tools/clipper`), serving, gold dashboard.

### Key Entities

- **Tài liệu bronze**: file nguồn bất biến. Có doc_id, `source`, `created`, sha1 (bỏ CR), và có thể có các phiên bản cũ.
- **Section**: một heading (hoặc nhóm đoạn) của bronze. Có id, đường dẫn heading, khoảng dòng, loại khối, hash nội dung.
- **Chỉ mục silver**: một file cho mỗi tài liệu. Gồm front matter, bảng section (mô tả, ô gold) và danh sách bản cũ.
- **Bài gold**: bài viết nhận một số section làm nhà (`sources`, `^[...]`). Có `updated`.
- **Baseline**: danh sách vi phạm cũ đã biết của mỗi luật, chỉ được giảm.
- **Báo cáo đối chiếu**: kết quả từng bài gold: thiếu, có thể bịa, mô tả lệch.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Một bronze mới đi tới silver khung đầy đủ mà người hay LLM không phải gõ tay trường tất định nào.
  Mọi trường tất định do máy sinh.
- **SC-002**: 9/9 lỗi thật trong báo cáo nightly có fixture và test tái hiện, mỗi lỗi bị bắt đúng một lần: NSC-4653
  L197, `doc_type: design`, FoDE s705/s706, 25 link tương đối, URL GORIC-3378, hoà `created` GORIC-3687, bronze 0
  byte, ba bộ tách heading lệch nhau, bronze đổi mà không biết section nào đổi.
- **SC-003**: Gỡ bản sửa của một lỗi thì test của lỗi đó fail; đặt lại thì pass (kiểm chứng test).
- **SC-004**: Bộ tách mới cho cùng section id và khoảng dòng (đầu và cuối) với silver hiện có ở ít nhất 95% trong
  225 file. Mọi file khác biệt được liệt kê; danh sách phải trùng với research.md R1 + R2.
- **SC-005**: Toàn bộ lint trên vault xong dưới 10 giây, 0 vi phạm mới sau khi lập baseline.
- **SC-006**: Báo cáo đối chiếu phủ 100% bài gold có `sources`, và tìm lại được hai lỗi cài sẵn trong fixture của US3.
- **SC-007**: 0 file bronze bị đổi nội dung qua mọi lần chạy. Thay đổi duy nhất là chuyển bản cũ vào `_superseded`.
- **SC-009**: Baseline C18 giảm từ 175 bài; bài `databricks-docs` sinh lại có `## Liên kết` chỉ chứa quan hệ nguồn ghi rõ.
- **SC-008**: Phần compile trong `CLAUDE.md` thu lại còn các việc cần phán đoán, các bước tất định được thay bằng lệnh
  chạy công cụ.

## Assumptions

- Phiên Claude (compile tay hoặc task `kb-nightly-compile`) gọi các lệnh này và viết phần cần phán đoán. Công cụ không
  gọi LLM hay mạng.
- Silver cũ giữ nguyên. Khác biệt với bộ tách mới vào baseline, sửa dần (luật MỤC TIÊU).
- Danh sách `doc_type` cho phép lấy từ CLAUDE.md. Thêm `design` hay không là việc của người duyệt constitution, ngoài
  spec này (1 file hiện dùng `design`).
- Công cụ viết bằng Python, chạy với `python -I` như các tool hiện có. Chi tiết để pha plan quyết.
- `kb_audit.py` được mở rộng thay vì viết bộ lint mới. `compile_dbx_docs.py` chuyển sang dùng bộ tách chung.
- Vault không có git. "Hoàn tác" dựa vào việc bronze không bị sửa và silver/gold được sinh lại được.
