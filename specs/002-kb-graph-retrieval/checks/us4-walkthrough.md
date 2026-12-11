# `checks/us4-walkthrough.md` — thử quy trình mới trên một câu hỏi chưa có trang serving (T046)

Chạy ngày 2026-12-10, theo `CLAUDE.md` "Answering questions" + skill `answering-from-gold`.

## Câu hỏi

**"GraphRAG có những retriever nào và khi nào dùng cái nào?"** — câu hỏi chưa có trang serving
(đúng lúc này gold mới có 6 bài GraphRAG vừa compile: `graphrag-retrievers`, `graphrag-reranking`,
`graphrag-global-questions`, `graphrag-surveys`).

## Các bước đã chạy

1. **Serving trước**: `serving/_index.md` — chưa có trang nào cho câu hỏi này → sang bước 2.
2. **`kb_retrieve`** (không `kind`, `limit` 25, MiniLM + thân bài 500): trả **25 heading**, trong đó có
   đủ 4 bài GraphRAG mới (`graphrag-retrievers` — 3 retriever; `graphrag-reranking` — G-RAG, G-Retriever;
   `graphrag-global-questions` — From Local to Global, LightRAG, StructRAG; `graphrag-surveys` — 2 khảo sát)
   cùng `graphrag-tong-quan` (5 heading). Trả lời dựng được từ chính kết quả, không phải đọc tay.
3. **Viết trang nháp** `serving/graphrag-retrievers-khi-nao-dung.md`: bảng chọn retriever (yêu cầu graph /
   dùng khi / đánh đổi), chi tiết từng retriever, khung chung, mục giải thích nghiệp vụ.
4. **`check-serving`**: lần 1 — 1/11 ref ngoài kết quả (`lexical-graph-patterns#Pattern parent-child`,
   heading không được trả về); sửa bằng cách **bỏ ref đó** (C19: hoặc nói rõ bổ sung bằng tay — ở đây bỏ
   vì không cần cho câu trả lời); lần 2 — **10/10 ref nằm trong kết quả, 0 vi phạm** (exit 0).

## Kết luận

- Quy trình mới chạy được trọn vòng: serving → `kb_retrieve` → trả lời → `check-serving` xanh.
- Trang `graphrag-retrievers-khi-nao-dung.md` đã lưu (người dùng yêu cầu làm tới xong); muốn bỏ thì
  nói — không tự xoá.
- Ghi chú: `check-serving` phải chạy **sau** khi lưu trang nháp (tool đọc file trong `serving/`), nên
  luồng an toàn là lưu nháp → check → sửa → chốt.
