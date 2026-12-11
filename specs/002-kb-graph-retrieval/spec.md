# Feature Specification: kb-graph-retrieval — truy xuất gold bằng graph dựng từ mục liên kết

**Feature Branch**: `002-kb-graph-retrieval` (vault không dùng git; chỉ là tên thư mục spec)

**Created**: 2026-12-07

**Status**: Implemented — chờ người dùng nghiệm thu (2026-12-10)

**Input**: User description: "Dựng graph từ các mục `## Liên kết` (section ↔ section, có kiểu) và `## Liên quan`
(bài ↔ bài, không kiểu) có sẵn trong gold. Khi có câu hỏi, công cụ tìm các heading liên quan bằng code
(chọn điểm vào, mở rộng theo cạnh, xếp hạng, cắt) và trả về danh sách heading kèm nội dung và đường đi. LLM chỉ
phân loại dạng câu hỏi và viết câu trả lời từ phần nội dung đó."

Constitution áp dụng: `.specify/memory/constitution.md` 1.2.0 (C1–C18). Quy trình: `serving/blueprint-dev-tinh-nang-moi.md`.

## Bối cảnh đo trên vault ngày 2026-12-07

| Số đo | Giá trị |
| --- | --- |
| Bài gold | 251 (cả 251 có `## Liên kết`) |
| Section nội dung | 3.208 |
| Cạnh section có kiểu (`## Liên kết`) | 1.523, mọi đầu mút đều tìm thấy; DETAILS chiếm 1.088 |
| Cạnh bài ↔ bài (`## Liên quan`) | 950, không link hỏng, không trỏ mơ hồ |
| Hub | `de-learning-resources/databricks-de-associate-doc-links` có 190 cạnh, 188 từ `databricks-docs` |
| Cạnh bài ↔ bài xuyên topic, bỏ hub | 7 |
| Số thành phần liên thông (bài ↔ bài) | 8 khi có hub; 32 khi bỏ hub (lớn nhất 165) |
| Bài không có cạnh bài ↔ bài, bỏ hub | 24, trong đó 20 thuộc `databricks-docs` |

Hệ quả cho spec: cạnh section chỉ nằm trong một bài (C15), nên đường đi xuyên bài và xuyên topic phải dựa vào cạnh
bài ↔ bài, mà cạnh này thưa và có hub. Công cụ không được coi hub là cầu nối nội dung.

## User Scenarios & Testing *(mandatory)*

Người dùng ở đây là **phiên Claude trả lời câu hỏi** (gọi công cụ, rồi viết câu trả lời theo luật "chỉ từ gold") và
**người giữ vault** (kiểm tra graph có phản ánh đúng gold).

### User Story 1 - Dựng graph tất định từ gold (Priority: P1)

Một lệnh đọc toàn bộ `gold/` bằng bộ đọc chung `kblib.gold` và tạo ra graph gồm node bài, node section và các cạnh có
sẵn trong gold. Không đoán thêm cạnh nào. Chạy lại lần hai trên gold không đổi cho ra graph y hệt.

**Why this priority**: Mọi bước truy xuất phụ thuộc vào graph. Nếu graph sai thì câu trả lời sai mà không ai biết.

**Independent Test**: Chạy trên thư mục gold mẫu (fixture) có bài với `## Liên kết` và `## Liên quan` đã biết. Số
node, số cạnh theo từng kiểu khớp với bảng kỳ vọng; chạy lại lần hai cho cùng kết quả.

**Acceptance Scenarios**:

1. **Given** vault thật, **When** dựng graph, **Then** có 251 node bài, 3.208 node section, 1.523 cạnh section có kiểu
   giữ nguyên tên kiểu trong gold, và 950 cạnh bài ↔ bài mang câu lý do gốc.
2. **Given** một dòng `## Liên kết` có đầu mút không phải heading của bài, **When** dựng graph, **Then** dòng đó bị
   bỏ và được liệt kê trong báo cáo, không làm hỏng cả lần dựng.
3. **Given** link `## Liên quan` trỏ tới bài không tồn tại hoặc tên bài trùng ở hai topic, **When** dựng graph,
   **Then** cạnh không được tạo và được liệt kê.
4. **Given** hub `databricks-de-associate-doc-links`, **When** dựng graph, **Then** hub vẫn là node nhưng các cạnh
   của nó được đánh dấu là hub để bước truy xuất bỏ qua.
5. **Given** một bài gold đổi `updated`, **When** dựng lại, **Then** chỉ phần của bài đó thay đổi và báo cáo ghi bài
   nào đổi.
6. **Given** bất kỳ lần chạy nào, **Then** không file nào trong `bronze/`, `silver/`, `gold/`, `serving/` bị sửa.

---

### User Story 2 - Truy xuất heading liên quan tới một câu hỏi (Priority: P2)

Phiên Claude đưa câu hỏi (và tuỳ chọn dạng câu hỏi) vào công cụ. Công cụ chọn vài heading khớp nhất làm điểm vào, mở
rộng theo cạnh trong bài rồi sang bài lân cận, xếp hạng, và trả về khoảng 8–15 heading kèm nội dung, đường đi từ
điểm vào, và chỗ gold không có đường tới.

**Why this priority**: Đây là lý do dựng graph. Hiện việc gom heading dựa vào Claude đọc từng index và từng bài, tốn
nhiều lượt đọc và dễ bỏ sót.

**Independent Test**: Lấy `based_on` của các trang `serving/` đã lưu làm đáp án chuẩn (câu hỏi → tập heading). Chạy
công cụ với câu hỏi đó và đo tỉ lệ heading chuẩn có trong kết quả.

**Acceptance Scenarios**:

1. **Given** câu hỏi của trang `serving/blueprint-dev-tinh-nang-moi`, **When** truy xuất, **Then** kết quả chứa phần lớn
   26 heading trong `based_on` của trang đó (ngưỡng ở SC-001).
2. **Given** câu hỏi có từ không dấu hoặc viết hoa khác (ví dụ "tinh nang moi"), **When** truy xuất, **Then** vẫn tìm
   được heading tiếng Việt có dấu tương ứng.
3. **Given** câu hỏi chỉ có đường tới qua hub, **When** truy xuất, **Then** kết quả không kéo cả cụm `databricks-docs`
   về chỉ vì hub.
4. **Given** câu hỏi không khớp heading nào, **When** truy xuất, **Then** công cụ trả về rỗng kèm thông báo "không có
   điểm vào", không trả đại một danh sách.
5. **Given** mỗi heading trong kết quả, **Then** có đường đi (điểm vào → cạnh → heading), kiểu cạnh, và điểm số, đủ để
   người đọc hiểu vì sao nó được chọn.
6. **Given** kết quả, **Then** mỗi heading mang nội dung nguyên văn từ gold và trích dẫn `^[doc_id#sN]` của nó, không
   do công cụ viết lại.
7. **Given** cùng câu hỏi và cùng gold, **When** chạy hai lần, **Then** kết quả giống nhau.
8. **Given** câu hỏi diễn đạt bằng từ khác với heading (đồng nghĩa, hoặc viết tiếng Anh cho heading tiếng Việt),
   **When** truy xuất, **Then** tỉ lệ tìm được so với chỉ dùng từ khoá được `eval` đo và báo cáo (không có ngưỡng
   riêng; xem SC-001).
9. **Given** model embedding chưa cài hoặc chưa tải, **When** dựng hoặc truy xuất, **Then** công cụ dừng với thông báo
   nêu đúng lệnh cần chạy, và không trả kết quả bằng từ khoá thay thế.

---

### User Story 3 - Gọi qua MCP cạnh `kb-tools` (Priority: P3)

Công cụ truy xuất có mặt như một tool trong server MCP `kb-tools`, cùng kiểu với `kb_pending`, `kb_audit`. Phiên Claude
gọi tool này thay vì tự đọc từng index.

**Why this priority**: Làm cho tính năng dùng được trong mọi phiên mà không phụ thuộc terminal. Không cần để kiểm
chứng US1, US2.

**Independent Test**: Gọi tool từ một client MCP với câu hỏi mẫu, nhận đúng cấu trúc kết quả của US2.

**Acceptance Scenarios**:

1. **Given** server `kb-tools` đang chạy, **When** gọi tool truy xuất với câu hỏi, **Then** nhận danh sách heading
   cùng đường đi, theo đúng cấu trúc của US2.
2. **Given** graph cũ hơn gold (có bài đổi `updated` sau lần dựng), **When** gọi tool, **Then** kết quả có cảnh báo
   "graph cũ" nêu các bài đổi.
3. **Given** tool bị gọi với tham số sai (độ sâu âm, giới hạn bằng 0), **Then** trả lỗi rõ ràng, không chạy.

---

### User Story 4 - Quy trình trả lời dùng công cụ (Priority: P4)

Mục "Answering questions" trong `CLAUDE.md` được cập nhật: sau khi kiểm tra `serving/_index.md`, phiên Claude gọi tool
truy xuất, đọc kết quả, rồi viết câu trả lời theo định dạng serving. Có một bước kiểm cơ học: mọi heading trong `## Dựa
trên` phải nằm trong tập heading công cụ đã trả về.

**Why this priority**: Không có bước này công cụ không được dùng. Nhưng nó đổi luật vận hành nên cần người duyệt sau cùng.

**Independent Test**: Trên một câu hỏi mẫu, trang serving sinh ra có `## Dựa trên` là tập con của kết quả công cụ.

**Acceptance Scenarios**:

1. **Given** câu trả lời có heading trong `## Dựa trên` mà công cụ không trả về, **When** kiểm, **Then** báo vi phạm kèm
   heading đó.
2. **Given** công cụ không tìm được đường tới nội dung cần có, **Then** câu trả lời ghi "Gold không ghi ..." thay vì
   lấp chỗ trống.

---

### Edge Cases

- Heading trùng tên trong cùng một bài: node section phải phân biệt được (theo thứ tự hoặc id nguồn).
- Heading có nhiều trích dẫn `^[...]` (ví dụ nhiều section nguồn): giữ đủ danh sách trích dẫn.
- Bài không có cạnh bài ↔ bài nào (24 bài sau khi bỏ hub): vẫn tìm được qua điểm vào, chỉ không mở rộng sang bài khác.
- Câu hỏi nhiều ngôn ngữ (Việt lẫn Anh, tên bảng, mã định danh): điểm vào không được chỉ dựa vào tiếng Việt.
- Hub mới xuất hiện (bài có bậc rất cao): được nhận ra theo bậc, không chỉ theo tên cố định.
- `## Liên quan` trỏ `[[topic/_index|…]]`: là cạnh topic, không phải cạnh bài; hiện có 0 dòng, nhưng không được làm sập.
- Gold đang được compile dở (file ghi dở): dựng graph không được trả graph rỗng thay cho lỗi.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The tool shall build the graph only from what gold states: section edges from `## Liên kết`, article
  edges from `## Liên quan`, and article ↔ section membership from headings. It shall not infer any other edge.
- **FR-002**: The tool shall read gold only through `kblib.gold` (C5, constitution tầng 1), not with a second parser.
- **FR-003**: Every section edge shall keep the relation name written in gold; the tool shall reject names outside the
  vocabulary in `CLAUDE.md` and report them.
- **FR-004**: Every article edge shall keep its original reason text.
- **FR-005**: The tool shall mark hub nodes by degree (above a configurable threshold) and by an explicit list, and
  retrieval shall not traverse hub edges by default.
- **FR-006**: The tool shall never write to `bronze/`, `silver/`, `gold/`, `serving/`, `raw/` or `*_bk/`; derived
  files live in a separate folder that can be deleted and rebuilt.
- **FR-007**: The build and retrieval shall not call the network. The only allowed network use is a one-time model
  download started by an explicit command; after it, build and query work offline.
- **FR-008**: Retrieval shall return, for each heading: article, heading, topic, `updated`, score, the path from its
  entry point (edge kinds and article reasons), the heading's gold text unchanged, and its `^[doc_id#sN]` citations.
  When the text is longer than the per-heading limit, the tool shall return the leading part only and flag it as
  truncated; it shall never rewrite or summarise it.
- **FR-009**: Retrieval shall be deterministic for the same question, graph and parameters.
- **FR-010**: Retrieval shall accept parameters for number of entry points, maximum depth and maximum headings, with
  defaults of 5, 2 and 25, and reject out-of-range values. Depth counts one step per section edge and one step per
  article edge; moving between an article and its own sections costs no step. (Người dùng nâng `limit` 15 → 25
  ngày 2026-12-09: đo được câu hỏi "logic bảng X" cần nhiều heading cấp bài; xem
  `reports/kbgraph-tuning-2026-12-09.md`.)
  Retrieval shall also accept a `strategy` in {`default`, `global`}: `default` giữ hành vi cũ (điểm vào từ khoá +
  vector, duyệt hẹp, RRF chi phối); `global` lấy kết quả của `default` (duyệt tối thiểu 3 bước) và bổ sung các
  bài có **tóm tắt bài** giống câu hỏi nhất mà chưa có hit — nhại lớp community summary của GraphRAG global.
  (Đơn giản hoá 2026-12-10: gỡ `traverse`/`rerank` vì bị lấn át ở SC-001 mới — đo mức bài, `default` 76,2/78,4%,
  `global` 85,9/85,8% vs `traverse` 59,0/50,3%, `rerank` 58,2/64,5%; số đo cũ lưu ở
  `reports/kbgraph-tuning-2026-12-09.md`.)
- **SC-002**: Dựng cấu trúc graph (chưa tính embedding) toàn vault xong dưới 10 giây. Một lần truy xuất xong dưới 2
  giây khi chỉ dùng từ khoá. Với embedding: lần gọi đầu có tải model, ghi lại thời gian đo được; các lần sau trong
  cùng tiến trình dưới 2 giây. Tính embedding toàn vault lần đầu: ghi lại thời gian đo được, không đặt ngưỡng.
  (Đã có số đo 2026-12-10: nạp model 2,58 s; truy vấn có embedding 0,23–0,28 s trong cùng tiến trình — đạt trên môi trường Windows + uv + fastembed; số WSL cũ 2,2–3,3 s là do đọc vault qua `/mnt/c`, xem `checks/us2-query.md`.)
- **SC-003**: Dựng hai lần liên tiếp trên gold không đổi cho cùng một mã băm nội dung cấu trúc (node, cạnh, cạnh bị bỏ,
  chỉ mục chữ), và lần hai không tính lại vector nào (FR-021).
- **SC-004**: 100% heading trong kết quả có đường đi, và phần nội dung trả về (đầy đủ hoặc phần đầu khi có cờ cắt)
  khớp từng ký tự với bài gold nguồn.
- **SC-005**: Báo cáo dựng graph luôn nêu đủ số cạnh bị bỏ và lý do; 0 cạnh bị bỏ âm thầm.
- **SC-006**: Chạy trên vault thật không làm đổi sha1 của bất kỳ file nào trong `bronze/`, `silver/`, `gold/`, `serving/`.

## Assumptions

- Người dùng chính là phiên Claude; tính năng không có giao diện cho người cuối.
- Vault không dùng git; "dựng lại" nghĩa là chạy lệnh lại, không phải áp thay đổi tăng dần.
- Cạnh `RELATED` (bài ↔ bài) dùng chung một kiểu, vì gold không ghi kiểu cho cạnh này; công cụ không suy kiểu từ câu lý
  do (giữ luật "không suy diễn").
- Đáp án chuẩn của SC-001 lấy từ các trang serving đã có; những trang này do Claude viết nên có thiên lệch, và chưa có
  đáp án chuẩn do người gán.
- Chọn model embedding cụ thể, định dạng file lưu trữ và cách kết hợp hai bảng xếp hạng thuộc `plan.md` và
  `research.md`, không thuộc spec này.
- Người dùng đã chọn lưu trữ nhẹ dạng một file như SQLite, không cần Docker hay dịch vụ chạy nền (2026-12-07).
- `databricks-docs` có cạnh bài ↔ bài lấy từ link gốc của trang web ("trang gốc có link tới trang X"); đây là gần kề
  về chủ đề, không phải quan hệ suy luận.
- Không đổi luật C15 (`## Liên kết` chỉ trong một bài) trong spec này.

## Out of Scope

- Sửa hay thêm link trong gold, kể cả thêm cạnh xuyên topic. Chỉ đo và báo cáo.
- Gán kiểu cho cạnh bài ↔ bài.
- Community detection và tóm tắt cộng đồng kiểu Microsoft GraphRAG (global search).
- Trích thực thể từ văn bản gold bằng LLM.
- Tự động viết hay lưu trang serving.
- Thay `kb_verify` hay `kb_audit`.
