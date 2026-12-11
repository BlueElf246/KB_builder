# Research: kblib theo khung GraphRAG retrievers

Ngày: 2026-12-11. Nối tiếp `reports/Kblib GraphRAG retrievers.md` và
`research_notes/Kblib GraphRAG retrievers/{current-kblib-retrieval,graphrag-framework,evidence-recall}.md`.
Mỗi mục ghi **quyết định**, **lý do**, **phương án đã bỏ**. Chỗ chưa đo thì nói rõ.

## R1. Query processor đặt ở đâu, chọn `strategy`/`kind` thế nào?

- **Quyết định**: module thuần `tools/kblib/query.py`, hàm `classify(question) -> QueryPlan`. Không I/O,
  không mạng, không LLM. `retrieve.retrieve` nhận cờ `auto` (mặc định `True`); khi bật, `classify`
  chọn `strategy`/`kind`; người gọi truyền `kind`/`strategy` thì thắng. `Result` ghi `QueryPlan`.
- **Luật phân loại** (bền, tất định):
  - `scope = "broad"` khi câu hỏi có tín hiệu rộng/toàn cục (ví dụ: "toàn bộ", "tất cả", "tổng hợp",
    "tổng quan", "toàn cục", "những chủ đề", "main topics", "overview", "whole", "all"); còn lại
    `specific`.
  - `strategy = "global"` khi `broad`; còn lại `"default"`.
  - `kind` **không tự đặt** (luôn `None`): người gọi truyền. Đo 2026-12-11 cho thấy tự đặt `kind` cho 24/34
    câu eval, lọc cạnh làm giảm recall heading (56,4% → 48,8%) và phá C19 1 trang
    (`checks/us1-query.md`). Người dùng chọn "auto=True, chỉ chọn strategy" (2026-12-11).
- **Lý do**: khung GraphRAG đặt query processor là thành phần đầu (serving#Khung chung); vault thiếu
  thành phần này trong `kblib`. `kind` đang yếu (1 ca: bỏ `kind` 7/15 vs 2/15 —
  `reports/kbgraph-tuning-2026-12-09.md` T046), nên mặc định **không** lọc cạnh; chỉ bật khi tự tin.
- **Alternatives**:
  - *Để LLM phân loại*: vi phạm FR-007 (offline, không LLM) và đẩy phán đoán vào tool — bỏ.
  - *Chỉ gợi ý, không tự chọn*: không đáp ứng US1 ("chọn strategy/kind"). Bỏ.
  - *Đặt `kind` mặc định theo hồi quy*: chưa có tập gắn nhãn; bỏ tới khi có dữ liệu.
- **Giới hạn đã biết**: gold **không ghi** ngưỡng "similarity thấp" hay quy tắc chọn `kind`; luật trên là
  quyết định của vault, phải kiểm bằng câu hỏi eval (FR-013).

## R2. `auto` mặc định bật hay tắt?

- **Quyết định**: `auto=True` là mặc định ở `retrieve.retrieve`, CLI `kb_graph.py query`, MCP
  `kb_retrieve`; `--no-auto` / `auto=False` để tắt. Người truyền `kind`/`strategy` thì thắng.
- **Lý do**: US1 yêu cầu công cụ tự chọn khi người không truyền; SC-001 đo ở chế độ không truyền. Luật
  phân loại bảo thủ (mặc định `default`, `kind=None`) nên hành vi phổ biến không đổi.
- **Rủi ro**: C19 `check-serving` và các kết quả cũ có thể dịch nếu `classify` chọn `global`. Giảm bằng
  gate: mọi thay đổi phải giữ recall bài (FR-014); nếu không giữ được thì chuyển `auto` mặc định `False`.
- **Alternatives**: `auto=False` mặc định (an toàn nhất nhưng không đáp ứng SC-001). Chọn `True` + gate.

## R3. Tóm tắt topic lấy từ đâu, dùng thế nào?

- **Quyết định**: module `tools/kblib/summaries.py` dựng `SummaryLayer`:
  - **topic**: đọc `gold/<topic>/_index.md`, lấy tiêu đề + đoạn tóm tắt tới trước heading đầu (cùng cách
    cắt theo ranh giới heading đã dùng cho tóm tắt bài, `retrieve.py:278-306`).
  - **bài**: tái dùng `retrieve._article_summaries` (đã cắt theo ranh giới heading).
  - Mỗi entry: `{level: "topic"|"article", key, text}`. Vector hoá, cache trên `Index` theo tên model.
  - Trong `global`: xếp hạng cả topic và bài theo cosine; trúng topic thì chọn bài tốt nhất trong topic
    rồi section tốt nhất của bài; dedup theo bài.
- **Lý do**: `global` hiện chỉ có tóm tắt bài, đã đo dương +2–3 điểm recall bài
  (`specs/005-structure-aware-retrieval/checks/us1-structure.md`). Thêm topic là mức rẻ nhất trong họ
  community summary; tóm tắt suy từ chữ gold, không LLM.
- **Alternatives**:
  - *Louvain/Leiden + LLM summary*: đúng hơn về hình dạng nhưng cần entity graph + LLM; đã ngoài phạm vi
    (spec 002 Out of Scope) — bỏ.
  - *Chỉ dùng `_master-index.md`*: quá cấp cao, không phân biệt được trong topic; bỏ.
- **Giới hạn**: chưa đo trên vault; phải gate recall bài.

## R4. Organizer làm gì, mặc định bật hay tắt?

- **Quyết định**: module thuần `tools/kblib/organizer.py`, hàm `organize(result, graph, vault) ->
  OrganizerOutput`. Các bước (tất định, có cờ từng bước):
  1. **gộp trùng**: hai hit có cùng nội dung đã chuẩn hoá (hoặc cùng `section`) → giữ hit điểm cao, ghi
     nguồn trùng.
  2. **đa dạng**: giới hạn số hit mỗi bài (`max_per_article`, mặc định 3) để không lấy nhiều section cùng
     một bài.
  3. **đóng gói cha/con**: hit cùng cha trong bài gắn `group` = cha (dùng `Hit.parent` sẵn có, spec 005).
  4. **rerank tuỳ chọn**: nếu bật, xếp lại theo cấu trúc graph; mặc định **tắt** (vì `rerank` cũ đã hại
     recall bài — `specs/002-kb-graph-retrieval/tasks.md` T056).
  - Mặc định `organize=False` ở CLI/MCP/retrieve để không đổi kết quả hiện có (SC-004).
- **Lý do**: khung GraphRAG tách organizer là tầng riêng (serving#Khung chung); `kblib` chỉ có một dòng
  trộn PPR+RRF. Organizer đóng gói giúp người đọc và đa dạng, nhưng chưa đo → đặt P3, mặc định tắt.
- **Alternatives**:
  - *Bật organizer mặc định*: có thể làm dịch recall (rủi ro cao, chưa đo). Bỏ.
  - *Xếp hạng lại bằng cross-encoder/GNN*: cần model thứ hai hoặc GNN/AMR — ngoài ràng buộc offline; bỏ.
- **Giới hạn**: chưa có số đo; gate bắt buộc (SC-004).

## R5. Tích hợp vào `retrieve.retrieve` mà không làm hỏng gì?

- **Quyết định**: giữ nguyên chữ ký hiện có, thêm tham số có mặc định an toàn:
  `retrieve(..., auto=True, organize=False, eval_set=None)`.
  - `auto`: gọi `query.classify` khi `kind`/`strategy` chưa được truyền; người truyền thắng.
  - `organize`: sau khi dựng `hits`, gọi `organizer.organize` nếu bật.
  - `Result` thêm `plan: dict | None` và `organized: bool`.
- **Lý do**: tránh phá API đang dùng (CLI, MCP, app, test). Kiểm chứng bằng test hồi quy và đo eval
  trước/sau.
- **Alternatives**: thay hàm cũ bằng hàm mới — phá nhiều chỗ gọi; bỏ.

## R6. Câu hỏi eval cô lập query processor (FR-013) lấy ở đâu?

- **Quyết định**: thêm fixture `tools/test/fixtures/eval_query/*.md`, mỗi file có `question` + `based_on`
  (cùng khuôn front matter serving). Mở rộng `evaluate` để đọc thêm thư mục này (lệnh `eval` có
  `--set fixture|serving`, mặc định cả hai). Câu hỏi gồm: câu rộng/toàn cục, câu cụ thể, câu diễn đạt
  khác heading (paraphrase), câu thiếu dấu.
- **Lý do**: `fts_code` đã bị bỏ đúng vì "trên bộ eval 34 câu không có câu nào khớp code"
  (`specs/005-structure-aware-retrieval/spec.md`). Tránh lặp lỗi: phải có câu chạm tới query processor
  trước khi đo.
- **Alternatives**: thêm trang serving thật — cần viết cả bài trả lời, nặng hơn và lẫn với tầng serving;
  bỏ. Dùng lại `based_on` hiện có — không cô lập query processor; bỏ.

## R7. Kiểm chứng bằng trước/sau như thế nào?

- **Quyết định**: ba cổng:
  1. **Recall bài**: `global` ≥ 82,5/89,7 trên 34 trang (spec 005). Đo bằng `kb_graph.py eval` trước/sau.
  2. **Hành vi cũ**: tắt `auto`/`organize` phải cho đúng kết quả hiện tại (test hồi quy + eval trước/sau
     trùng khớp).
  3. **Tất định**: chạy hai lần cùng đầu vào → cùng kết quả.
- **Lý do**: đúng "giữ baseline" đã dùng ở spec 005 (merge gate "no baseline row may drop").
- **Alternatives**: đặt ngưỡng mới (vd ≥ 90%) — chưa có căn cứ; bỏ, giữ baseline.

## R8. Tầng 2 (lint/check) cần gì?

- **Quyết định**: tham số mới (`auto`, `organize`, `--set`) chỉ là tham số runtime, không ghi file nguồn,
  nên **không cần luật lint mới**. Tầng 2 là test hồi quy + `kb_audit` (đảm bảo 0 vi phạm mới) và
  `check-serving` (C19). Docstring MCP/CLI phải nói rõ `auto`/`organize`.
- **Lý do**: constitution C17/blueprint: lint những gì đọc được từ kết quả; tính năng này không tạo nội dung
  nguồn.
- **Alternatives**: thêm luật baseline cho organizer — không có gì để baseline; bỏ.

## Chưa quy định / cần người khi gặp

- **Ngưỡng phân loại**: gold không ghi; luật trong R1 là quyết định vault. Nếu eval cho thấy sai, sửa
  luật rồi đo lại — không sửa bằng cảm tính vô bằng chứng.
- **`auto` mặc định**: nếu gate trong R7 trượt, chuyển `auto=False` mặc định và báo người.
- **Organizer**: nếu không chứng minh được giá trị, giữ tắt và ghi vào "Chưa quy định".
