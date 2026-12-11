# kblib đã là retriever, còn thiếu query processor

**Trả lời trước:** đối chiếu `kblib` với khung 5 thành phần của GraphRAG (query processor / retriever / organizer / generator / data source) cho thấy `kblib` hiện chỉ triển khai **một thành phần duy nhất — retriever**, và là biến thể **graph-enhanced vector search**; query processor và generator nằm ngoài `kblib` (do phiên Claude thực hiện), organizer bị gộp vào bước trộn PPR+RRF, còn data source là đồ thị liên kết bài/section chứ không phải knowledge graph có entity/community. Vì vậy kblib đã nằm đúng khung về *hình dạng* retriever, nhưng **chưa có bất kỳ tầng query processing hay generation nào bên trong**, và hai họ retriever còn lại (hypothetical question, global community summary thật) đều cần LLM — điều đi ngược ràng buộc "offline, không LLM lúc build/query" của vault. Đề xuất: chỉ nên làm tiếp **query processor deterministic** (cải thiện chọn `kind` + rewrite nhẹ) và **mở rộng tầng tóm tắt bài/chủ đề** đang nền tảng cho `global`; không nên làm hypothetical question, community summary thật, entity traversal hay reranker mới.

Đối tượng đối chiếu: `tools/kblib/retrieve.py`, `tools/kb_graph.py`, `tools/kb_mcp.py` (`research_notes/Kblib GraphRAG retrievers/current-kblib-retrieval.md`), khung và bảng chọn từ `serving/graphrag-retrievers-khi-nao-dung.md`, số đo từ `research_notes/Kblib GraphRAG retrievers/evidence-recall.md`. Phần "đo trên vault này" ghi số recall/tuning; phần "web, ngoài gold" ghi chi phí LLM; phần suy luận được đánh dấu **Suy luận**; phần là sự thật gold trích từ heading gold.

---

## Khung 5 thành phần đối chiếu kblib

Gold phát biểu khung hai lần tương đương: khảo sát 2025 liệt kê **query processor, retriever, organizer, generator, data source** ([graphrag-surveys#Retrieval-Augmented Generation with Graphs (GraphRAG) (2501.00309)](gold/rag-retrieval/graphrag-surveys.md)), khảo sát 2024 liệt kê ba pha **Graph-Based Indexing → Graph-Guided Retrieval → Graph-Enhanced Generation** ([graphrag-surveys#Graph Retrieval-Augmented Generation: A Survey (2408.08921)](gold/rag-retrieval/graphrag-surveys.md)); serving gom lại thành sơ đồ một chiều: query processor → retriever (lấy subgraph) → organizer (reranking nằm ở đây) → generator (context vào prompt) → data source là knowledge graph ([serving#Khung chung](serving/graphrag-retrievers-khi-nao-dung.md)). **Reranking thuộc organizer, nằm giữa truy xuất và sinh** ([serving#Khung chung](serving/graphrag-retrievers-khi-nao-dung.md)).

| Thành phần | kblib đang có | Còn thiếu |
| --- | --- | --- |
| ① Query processor | Chuẩn hoá dấu + token OR (`textindex.py:15-42`); `kind` do người gọi truyền (`retrieve.py:19-26`), không suy ra từ câu hỏi | Trích entity/quan hệ từ câu hỏi; khớp entity vào node; rewrite/expansion; HyDE; tự động phân loại `kind`/`strategy` |
| ② Retriever | Hạt giống FTS5 + cosine → RRF → BFS → PPR (`retrieve.py:389-503`); nhánh `global` bổ sung tóm tắt bài (`318-367`) | hypothetical-question; community summary thật; mở rộng parent-child theo nội dung; reranker riêng |
| ③ Organizer | Trộn PPR+RRF là toàn bộ việc sắp xếp lại (`retrieve.py:477-484`) | Tầng organizer riêng: không diversity, không dedup, không đóng gói subgraph, không cross-encoder/graph reranker (`rerank` đã bị bỏ) |
| ④ Generator | Không có trong kblib (theo thiết kế; Claude viết câu trả lời) | Lắp ráp ngữ cảnh / prompt template; serving page do phiên viết |
| ⑤ Data source | Một SQLite `tools/_cache/kbgraph/kbgraph.db` (`store.py:19`) + file gold + mô tả silver + vector | Knowledge graph: không có entity node, không có cộng đồng phân cấp, không có community summary, không có ontology |

Nguồn cột "đang có": `current-kblib-retrieval.md#kq1` (stage-by-stage) và `#kq4` (bảng đối chiếu). **Suy luận:** kiến trúc cố ý "retriever-only": phiên Claude là query processor và generator, còn kblib deterministic/offline (FR-007/FR-009); đây là sự phân chia hợp lý cho vault nhỏ, nhưng nghĩa là các thành phần GraphRAG cần LLM không thể thêm vào kblib mà không phá ràng buộc no-LLM (`current-kblib-retrieval.md#kq4` Inferences).

Một điểm đáng chú ý: **organizer hiện là một dòng trộn điểm**, không phải một tầng. Vì `blend_ppr=0.3` nên điểm cuối là `0,3 × PPR + 0,7 × RRF` (`retrieve.py:44`, `482`) — tức RRF chiếm ưu thế; đây là lý do mọi tinh chỉnh trọng số PPR/FTS đều cho hiệu lực gần bằng 0 (`current-kblib-retrieval.md#kq2`, bảng tuning).

## Các họ retriever và mức khả thi trên vault

Gold mô tả ba họ mở rộng trên nền vector search thường — hypothetical question (sửa **đầu vào** so khớp), graph-enhanced vector search (mở rộng **ngữ cảnh đầu ra**), global community summary (cho câu hỏi **toàn cục**) — cộng một bước reranking riêng; basic/parent-child là mức nền ([graphrag-retrievers#Key Takeaways](gold/rag-retrieval/graphrag-retrievers.md)). Bảng dưới gộp "độ cần graph — khi nào dùng — chi phí" theo gold (`serving#Bảng chọn`, các heading `graphrag-retrievers`) với cột "khả thi trên vault" là suy luận từ spec + số đo vault.

| Họ retriever | Cơ chế | Yêu cầu graph | Khi nào dùng | Chi phí (gold) | Khả thi trên vault |
| --- | --- | --- | --- | --- | --- |
| Basic / Parent-Child | Vector ANN; parent-child: nhúng child, trả parent | Lexical graph (parent-child) | Câu hỏi trỏ nội dung rõ trong chunk | Đơn giản nhất; ngữ cảnh có thể thiếu | **Có phần:** hybrid FTS+vector đã có; parent-child mới ở mức metadata (`Hit.parent`), chưa trả nội dung parent |
| Hypothetical Question | Sinh câu hỏi giả định/chunk, nhúng, lưu quan hệ chunk–câu hỏi; so câu hỏi với câu hỏi | Lexical graph with hypothetical questions | Vector similarity câu hỏi–chunk thấp | Cần **LLM sinh câu hỏi** cho từng chunk (preprocessing + LLM call) | **Thấp:** cần LLM quét ~3.355 section; spec để ngoài phạm vi |
| Graph-Enhanced Vector Search | Vector search chunk rồi traversal qua entity lấy thêm ngữ cảnh | Lexical graph with extracted entities | Ngữ cảnh rải rác nhiều chunk, nối qua entity | Preprocessing đắt; ngữ cảnh trả về có thể rất lớn | **Đây là hình dạng kblib đã có** (seed + traversal + PPR), khác ở chỗ "entity" là section/bài chứ không phải entity trích bằng LLM |
| Global Community Summary | Louvain/Leiden cộng đồng phân cấp + LLM tóm tắt từng cộng đồng; lấy summary của một level đưa LLM | Lexical graph + community summaries | Câu hỏi **toàn cục** (tổng hợp cả tập) | Dựng tốn công nhất (entity + Louvain/Leiden + LLM tóm tắt) | **Chỉ có bản giả:** `global` thêm tóm tắt bài; không cộng đồng, không LLM summary |
| Reranking (G-RAG / G-Retriever) | G-RAG: GNN + AMR giữa retriever và reader; G-Retriever: Prize-Collecting Steiner Tree | graph + AMR / Steiner tree | Truy xuất được nhưng chưa đúng cái cần | Thêm một bước tính toán giữa retriever và reader | **Đã thử và bỏ:** `rerank` giúp heading nhưng hại article recall; cross-encoder cần model thứ hai |

Chi phí LLM (ví dụ: ~$30/2.000 bài cho trích entity, ~8.590 community summary = 8.590 LLM call) là **web, ngoài gold** (`evidence-recall.md#key-question-4`), không phải số đo trên vault.

## Quy tắc chọn khi nào dùng cái nào

Gold đưa quy tắc dạng **thang câu hỏi → chi phí graph**, bắt đầu từ giả định rẻ nhất và chỉ trả thêm khi dạng câu hỏi bắt buộc ([serving#Từng bước bằng lời thường](serving/graphrag-retrievers-khi-nao-dung.md), `graphrag-framework.md#kq3`):

1. Câu hỏi đơn giản, nội dung gọn trong một đoạn → vector thường (hoặc parent-child để đủ ngữ cảnh).
2. So trực tiếp câu hỏi với đoạn không khớp → sinh sẵn câu hỏi mà đoạn trả lời được, rồi so câu hỏi với câu hỏi.
3. Cần ngữ cảnh rải rác → vector tìm đoạn rồi **đi theo đồ thị**.
4. Câu hỏi về **toàn bộ** kho → tóm tắt theo cộng đồng, mỗi nhóm một phần rồi gộp.
5. Kết quả nhiều nhưng lộn xộn → **rerank** bằng đồ thị hoặc LLM trước khi trả lời.

Hai điểm phụ quan trọng: reranking **không phải retriever**, mà là tầng organizer cho lỗi "truy xuất được nhưng chưa đúng" ([graphrag-framework.md#kq3]); và ba họ mở rộng là **ba công tắc độc lập** gắn với (lỗi khớp / ngữ cảnh rải / câu hỏi toàn cục), không phải một danh sách xếp hạng duy nhất ([graphrag-retrievers#Key Takeaways](gold/rag-retrieval/graphrag-retrievers.md)). **Suy luận:** quy tắc này là thang + chi phí làm tiêu chí phụ, nên có thể hoá thành "phân loại câu hỏi → chọn retriever → kiểm ngân sách"; gold không đưa ngưỡng định lượng cho "similarity thấp" hay quy tắc chọn community level.

## Đo trên vault này: retriever hiện tại đang dừng ở đâu

Trên bộ eval 34 trang, `limit=50` (MiniLM + body lead 500, `DEFAULTS` hiện tại), báo cáo 2026-12-11 ghi recall trung bình **55,8%**, recall chuẩn hoá **56,0%**, recall bài **86,0%**; phân bố miss: `no_entry_point` 4, `seed_cap` 64, `beyond_depth` **172**, `ranked_below_limit` **94**, tổng 334; chỉ 5 heading không có đường từ entry point nào ([reports/kbgraph-eval-2026-12-11.md](reports/kbgraph-eval-2026-12-11.md); `evidence-recall.md#key-question-3`). Nghĩa là **80% miss là depth/ranking** (beyond_depth + ranked_below_limit = 266/334), không phải kết nối.

Lịch sử tinh chỉnh cho thấy bề mặt ranking gần như cạn: vòng 2026-12-08 (54 lần thử) chỉ giữ **hai** thay đổi — `max_seeds_per_article` 2→3 và `blend_ppr` 0.7→0.3, tune **39,4%→41,8%**; mọi thay đổi mở rộng traversal hoặc trọng số PPR/FTS đều hiệu lực 0 hoặc chỉ chuyển miss giữa `beyond_depth` và `ranked_below_limit` ([reports/kbgraph-tuning-2026-12-08.md](reports/kbgraph-tuning-2026-12-08.md); `current-kblib-retrieval.md#kq2`). Sau đó chỉ có thay đổi nội dung/limit mới làm recall dịch: body lead 500 khiến tune **31,6%→34,5%**, holdout **38,3%→41,2%**, và `limit` 15→25 ([reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md)). `traverse`/`rerank` từng tăng recall heading (tune 51,0→53,8→55,3) nhưng **giảm recall bài** (59,0/50,3 và 58,2/64,5 so với default 76,2/78,4) nên bị bỏ ngày 2026-12-10; `global` được giữ, mua ~+2–3 điểm recall bài (82,5/89,7 so với 79,8/87,8) với một chút recall heading ([specs/005-structure-aware-retrieval/checks/us1-structure.md](specs/005-structure-aware-retrieval/checks/us1-structure.md); `current-kblib-retrieval.md#kq3`).

Kết luận đo được, nói gọn: **kblib đã khai thác hết nhóm retriever "không cần LLM" theo hướng ranking; phần còn lại đòi hỏi hoặc LLM, hoặc tín hiệu khác (article-level) mà các lần thử trước đã thất bại.** `kind` hiện là yếu tố query-processing duy nhất và đang yếu: trên câu hỏi "logic bảng level", bỏ `kind` cho 7/15 heading trong khi `kind=how_it_works`/`definition` chỉ 2/15 — một ca walkthrough, không phải đo trên eval set ([reports/kbgraph-tuning-2026-12-09.md](reports/kbgraph-tuning-2026-12-09.md) T046; `evidence-recall.md#key-question-4`).

## Đề xuất: user story nào đáng làm, cái nào không

Dưới ràng buộc đứng của vault — deterministic, offline lúc build/query, một file SQLite, không LLM ở runtime (FR-007/FR-009) — chỉ hai pha tuyến **khả thi mà không cần LLM**: **query processor deterministic** và **mở rộng tầng tóm tắt bài/chủ đề** đang nền tảng cho `global`.

**Đáng làm:**
1. **Query processor deterministic** (cải thiện chọn `kind` + rewrite nhẹ dùng dấu/table-name/metadata sẵn có). Không cần model mới, không mạng; có headroom thật vì `kind` hiện yếu (7/15 vs 2/15). **Rủi ro đo lường:** eval set hiện không có câu hỏi cô lập việc rewrite/kind — nếu không thêm câu hỏi eval, đúng lỗi của `fts_code` (tính năng đúng nhưng không câu nào chạm tới). Phải thêm câu hỏi eval trước ([evidence-recall.md#key-question-5](research_notes/Kblib GraphRAG retrievers/evidence-recall.md)).
2. **Mở rộng tóm tắt bài/chủ đề** (nó là mức rẻ nhất trong họ global community summary, đã đo dương trên recall bài). Rẻ vì tóm tắt suy từ chữ gold; lần dọn biên heading 2026-12-11 gần như trung tính (82,4/89,7 so với 82,5/89,7). **Ràng buộc:** phải gate theo recall bài, vì `global` đổi recall heading lấy recall bài.

**Không nên làm ngay (trong ràng buộc hiện tại):** hypothetical question, community summary thật, entity-based traversal, reranker mới. Cả bốn đều cần LLM ở build hoặc ranking, và/hoặc đã đo trung tính–có hại ở mức bài. Nếu muốn, phải coi đó là **thay đổi constitution/kiến trúc** (mạng hay LLM local, build nặng hơn), không phải increment kblib ([evidence-recall.md#key-question-5](research_notes/Kblib GraphRAG retrievers/evidence-recall.md); `current-kblib-retrieval.md#kq4`).

## Kết luận

`kblib` không thiếu "retriever" theo khung GraphRAG — nó **đã là một graph-enhanced vector search retriever** hoạt động đúng hình dạng, và đã đo được giới hạn của chính nó: recall kẹt ở depth/ranking, phần khai thác được đã khai thác hết. Thứ thật sự còn thiếu theo khung 5 thành phần là **query processor bên trong kblib** (hiện do phiên Claude gán tay `kind`/`strategy`) và **tầng organizer thật** (hiện chỉ là một dòng trộn PPR+RRF). Cả hai đều là ứng viên rẻ, deterministic, offline; còn hypothetical question và community summary thật vẽ đúng họ mà vault đang thiếu, nhưng chúng nằm sau rào "không LLM". Việc tiếp theo đúng thứ tự là dựng query processor deterministic kèm câu hỏi eval riêng, và mở rộng tóm tắt bài/chủ đề có gate recall bài — chứ không phải thêm một retriever mới cần model thứ hai.

---

## Dụng ý nguồn và ranh giới

- **Gold (sự thật):** `serving/graphrag-retrievers-khi-nao-dung.md` (`#Bảng chọn`, `#Khung chung`, `#Từng bước bằng lời thường`); `gold/rag-retrieval/graphrag-retrievers.md`, `gold/rag-retrieval/graphrag-reranking.md`, `gold/rag-retrieval/graphrag-surveys.md`, `gold/rag-retrieval/graphrag-global-questions.md`, `gold/knowledge-graphs/graphrag-tong-quan.md`. Đối chiếu: `research_notes/Kblib GraphRAG retrievers/graphrag-framework.md`.
- **Đo trên vault:** `reports/kbgraph-eval-2026-12-11.md`, `reports/kbgraph-tuning-2026-12-08.md`, `reports/kbgraph-tuning-2026-12-09.md`, `specs/005-structure-aware-retrieval/checks/us1-structure.md`, `specs/005-structure-aware-retrieval/checks/us2-parent.md`, `specs/002-kb-graph-retrieval/checks/final.md`; tổng hợp ở `research_notes/Kblib GraphRAG retrievers/current-kblib-retrieval.md` và `evidence-recall.md`.
- **Web, ngoài gold:** mọi con số chi phí LLM (extraction ~$30/2.000 bài, ~29.000 element-summary call, 8.590 community-summary call, −77% token khi dynamic community selection) — chỉ là chỉ báo quy mô từ corpus/model khác, **không phải ước tính cho vault này**.
- **Suy luận (nội suy, không phải gold):** mọi phép mapping họ retriever ↔ vault, cột "khả thi trên vault", và khẳng định "kblib đã là graph-enhanced vector search" — suy từ yêu cầu hình dạng graph của gold cộng spec vault (`graphrag-framework.md#kq5`, `current-kblib-retrieval.md#kq5`). Gold không ghi ánh xạ này.
- **Gold không ghi:** ưởngưỡng định lượng "similarity thấp"; quy tắc chọn community level; ánh xạ retriever ↔ vault Markdown; chi phí bằng tiền/token cho bất kỳ retriever nào.
