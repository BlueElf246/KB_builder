# Serving — câu hỏi đã trả lời

Mỗi trang trả lời một câu hỏi bằng cách tổng hợp các bài gold. Trang bị coi là stale khi một bài trong `based_on` có `updated` mới hơn.

## ai-coding-agents

- [[all-code-is-slop-y-chinh]] — Ý chính bài nói *All Code Is Slop (Except Mine)* (Lauren Tan): đầu tư môi trường của agent (kiến trúc, lint rule, verification) trước, tự động hóa sau; 11.000 PR/tháng, khoảng 0,5% revert.
- [[thap-niem-tin-tung-tang]] — Năm tầng của tháp niềm tin (the poteto pyramid): codebase, static analysis, verification, prose, human review; vai trò và ví dụ từng tầng, mũi tên cost hướng xuống.
- [[sdd-so-voi-thap-niem-tin]] — SDD và tháp niềm tin: cùng giới hạn agent và kiểm chứng ý định; khác về nguồn sự thật, nơi đặt luật, review và tự merge. Gold không ghi cách kết hợp.
- [[vong-lap-constitution-code-verification]] — Vòng lặp constitution → tầng 1–2 → verification → sửa: bug của cả repo thành kiểm tra tất định (hàm `guardrails` ở tầng 1, lint L01–L11 ở tầng 2) rồi constitution ghi "Kiểm bởi …", bug riêng feature sửa spec; bảng luật C1–C11 × tầng 1/2/3 và nơi sửa 5 bug thật của use-case WMS theo ba draft (chưa duyệt, chưa chạy).
- [[blueprint-dev-tinh-nang-moi]] — Blueprint dev tính năng mới: pha 0 constitution (Spec Kit, "Kiểm bởi"), pha 1–3 spec / plan / tasks với skill `speckit-*` và review ở ranh giới pha, pha 4 implement theo tầng 1 (hàm chung) → 2 (lint + baseline) → 3 (verification chỉ đọc), vòng lặp bug (fixture, phân loại, tầng rẻ nhất), pha 5 review bằng chứng; checklist 8 mục. Gold không ghi việc đưa tầng 1–3 vào ngay plan của một spec.

## career-ai-era

- [[lam-sao-khong-bi-ai-thay-the]] — Làm sao để không bị AI thay thế: bốn việc theo gold (học cách học và học suốt đời, trung dung với AI + xếp lớp kỹ năng, ba năng lực AI-proof — giao tiếp, phản biện + thẩm mỹ, phán đoán và chịu trách nhiệm, định nghĩa lại công việc theo giá trị tạo ra), kèm bốn năng lực bền vững và lưu ý nguồn video do Coursera tài trợ.

## data-engineering-fundamentals

- [[fode-chuong-1-ke-chuyen]] — Chương 1 *Fundamentals of Data Engineering* kể thành truyện (Linh và anh Khoa, hư cấu): vì sao cần data engineer trước AI, định nghĩa và lifecycle, lịch sử 1980s–2020s, 3 giai đoạn data maturity, ngôn ngữ, Type A/B, bản đồ stakeholder.
- [[de-source-system-keywords]] — Keyword khảo sát source system khi xây pipeline: loại nguồn, CDC/snapshot, đặc tính dữ liệu, data contract & SLA, và 6 undercurrents (security, data management, DataOps, architecture, orchestration, software engineering) áp tại nguồn.
- [[de-project-portfolio-nang-tam-senior]] — Nâng project DE phổ thông (pipeline medallion) lên mức senior: bảy lớp (ADR và quyết định đảo ngược được, immutable/transitory, TCO/TOCO/FinOps, plan for failure RTO/RPO, quản trị dữ liệu và lineage, DataOps đo MTTD/MTTR, bảo mật và lãnh đạo), mỗi lớp kèm bằng chứng trong repo. Gold không ghi thiết kế nguồn giả sinh lỗi và lineage từ code.
- [[kho-khan-ingest-du-lieu-tu-api]] — Khó khăn khi ingest từ API: không có chuẩn nên mỗi nguồn phải tự viết và bảo trì kết nối, REST thiếu đặc tả, API vỏ mỏng buộc hiểu nội bộ ứng dụng, schema/payload đổi thầm lặng, phụ thuộc bên ngoài, webhook dễ giòn; xử lý bằng managed connector, data contract, monitor. Gold không ghi auth, rate limit, phân trang, retry.

## de-learning-resources

- [[use-case-ingest-object-storage-copy-into-auto-loader]] — Use-case ingest CSV từ volume (object storage) bằng COPY INTO / Auto Loader / streaming table: dữ liệu nguồn là gì và vì sao không để trong DB, FROM là thư mục, header/delimiter, tên cột ký tự cấm (alias / column mapping), TRUNCATE không reset vết nạp (cần `force`), ghi đè cùng tên không nạp lại, khử trùng `head, relation, tail` giữ bản mới nhất, đặt tên file lexical, SCHEDULE và vận hành streaming table. Có docs web chưa vào gold.
- [[use-case-lakeflow-connect-postgresql-free-edition]] — Use-case ingest PostgreSQL (Lakebase) vào Free Edition: chỉ query-based (CDC cần classic compute), lỗi Default Storage, federation vs ingest, cursor `updated_at` đo bằng CLI (nguồn trả 3 dòng; ~23k Rows read là MERGE quét bảng đích), tối ưu MERGE/liquid clustering, bronze không sửa tay, đổi DDL. Có số liệu đo thực tế và docs web chưa vào gold.
- [[on-tap-module-1-lakeflow-connect]] — Ôn Module 1 khoá Data Engineering with Databricks (Lakeflow Connect): managed vs SQL/Spark API, batch/incremental/streaming theo Medallion, COPY INTO vs Auto Loader, schema evolution 5 mode, `_rescued_data`, JSON/explode, CDC vs query-based connector; 4 checkpoint kèm đáp án. Gold không ghi MERGE INTO, Marketplace, CTAS.
- [[on-tap-module-2-lakeflow-jobs]] — Ôn Module 2 (Lakeflow Jobs): job/task/DAG, trạng thái theo task lá, compute theo task, 4 trigger (schedule, file arrival, table update, continuous), queue/concurrency, Run if 6 điều kiện, If/else, For each, task values, parameters, retries, repair run (không idempotent), matrix view, job health, performance mode; 5 checkpoint kèm đáp án. Gold không ghi Run Job task, notifications, system table jobs.
- [[on-tap-module-3-spark-declarative-pipelines]] — Ôn Module 3 (Spark Declarative Pipelines): streaming table vs materialized view vs temporary view, triggered/continuous, serverless vs classic (incremental refresh MV chỉ serverless), expectations warn/drop/fail và quarantine, debug (event log, Refresh failed tables, Dry run), `AUTO CDC` và SCD Type 1/2/3; 5 checkpoint kèm đáp án. Gold không ghi SCD Type 2 trong AUTO CDC, streaming join, query event log.

## databricks-docs

- [[auto-loader-options-va-schema-evolution-trong-read-files]] — Option Auto Loader trong `read_files` (streaming table) truyền dạng `key => value`, kể cả `schemaEvolutionMode`; 5 mode và bảng chọn theo tình huống (thêm cột → `addNewColumns`, đổi kiểu → type widening, hợp đồng chặt → `failOnNewColumns`, không đoán trước → `Variant`); các option gold nhắc tới theo nhóm (schema, định dạng/lọc, phát hiện file, chi phí/state); thực hành `_corrupt_record` + expectation + metadata file. Gold không ghi danh sách đủ option và quy tắc tiền tố `cloudFiles.` trong `read_files`.
- [[mv-vs-delta-table-va-incremental-refresh]] — MV không phải định dạng đối lập với bảng Delta (MV lưu bằng Delta, `USING DELTA` mặc định); khác ở ai ghi (pipeline tự refresh vs bạn `INSERT`/`UPDATE`/`DELETE`/`MERGE`); nên bắt đầu bằng MV khi một phép tính đắt được dùng lại và độ mới 1–3 lần/ngày, chỉ tự viết Delta/MERGE khi refresh history toàn `Complete` và chi phí đau; refresh `Incremental` cần serverless, `AUTO` không đảm bảo, UDF đổi hành vi phải tự full refresh. Gold không có danh sách phép tính buộc full refresh.

## investing-basics

- [[tong-quan-chung-khoan-nhap-mon]] — Tổng quan topic chứng khoán (thị trường Mỹ): thị trường vận hành thế nào (bid/ask, sơ cấp/thứ cấp, bull/bear/correction), đầu tư dài hạn ≥ 5 năm, đa dạng hóa qua index fund/ETF, đọc bảng giá (volume, market cap, EPS, P/E, cổ tức). Gold chưa có thị trường Việt Nam.
- [[phan-loai-kenh-dau-tu-va-cach-bat-dau]] — Phân loại kênh đầu tư (5 kênh theo DSC; theo mục đích: Tăng trưởng vs Giữ vốn và tạo thu nhập) và cách bắt đầu: quỹ khẩn cấp, Rule of 110, quỹ chỉ số/ETF, tiết kiệm/CD/quỹ trái phiếu/Treasury. Gold chưa có cách làm ở Việt Nam.

## drd-fpt-retail

- [[super-hot-stream-agg-vac-shop-daily]] — GORIC-4274: gold chỉ định nghĩa hot (`product_classification='1'`); đề xuất 4 cột super hot (doanh thu và tỷ trọng ngày / MTD) theo mẫu cột hot của `stream_agg_vac_shop_daily`; theo code, super hot = thuộc tính PIM 16504 (nằm trong hot), HI đã có `super_hot_revenue`, lab chưa có cờ super hot.
- [[vai-tro-stream-fact-vaccine-ticket]] — GORIC-4521/4523: `stream_fact_vaccine_ticket` sinh ra để điền khoảng trống "giao dịch khám vaccine" của luồng realtime (<15 phút, job `vac_realtime.yml`) — tracking thời gian khám / SL khách khám và làm nguồn tính tổng lượt khách lên `stream_agg_vac_shop_daily` (nguồn chung Báo cáo Tím + EHO); kèm lineage batch (`vac_examination_ticket` + dim_person/employee → `fact_vaccine_ticket`) và stream (2 topic status 7/8 → stream fact → agg), chỉ gồm node/cạnh gold ghi; bảng chưa tồn tại (ANALYZING), cách đếm lượt khách còn `[NEEDS CLARIFICATION]`.
- [[lineage-serv-supplier-leadtime-baseline]] — Lineage của `lc_serving.serv_supplier_leadtime_baseline` (GORIC-3378, cập nhật GORIC-4228: chỉ phiếu Đã hoàn tất, bỏ nhóm B, serving 11 cột): 2 fact PO/GRPO → `fact_supplier_delivery_leadtime` → `fact_supplier_leadtime_po` → `fact_supplier_leadtime_level` → serving (overwrite tháng hiện tại) → POMS Booking; rule R1/R2/R3 và bảng dim/config áp ở từng bước.
- [[build-fact-supplier-delivery-leadtime]] — Các bước build `lc_dw.fact_supplier_delivery_leadtime` (GORIC-3378 / GORIC-4228) kèm SQL tượng trưng từng CTE: gộp PO mở lại (PO con 3/4/6), áp R1, chỉ phiếu Đã hoàn tất, gắn cờ phiếu test (chưa loại), ghép phiếu nhập với dòng PO, leadtime ngày lịch thô.
- [[logic-fact-supplier-leadtime-po]] — Logic `lc_dw.fact_supplier_leadtime_po`: tập PO từ bảng PO mọi trạng thái (R1 cặp mở lại 3/4/6), kho tổng + loại NCC nội bộ, phiếu hợp lệ V (không test, trong cửa sổ, SL>0), ngày nhập bình quân gia quyền + CEIL, leadtime trừ CN/lễ, thứ tự `exclusion_reason`, `is_in_sample`.
- [[logic-fact-supplier-leadtime-level]] — Logic `lc_dw.fact_supplier_leadtime_level`: 3 level P75 + CEIL (SKU+NCC+Kho, Ngành+NCC+Kho, NCC+Kho) tính trên `po_sample` đã lọc dim (`vendor_status=2`, 7 mã ngành, kho tổng), `base_keys` chỉ giữ khóa có PO trong mẫu, bỏ nhóm B.
- [[wms-audit-6-luong-nghiep-vu-non-it]] — 6 luồng nghiệp vụ của audit trail WMS (Nhập hàng NCC, LCNB, LCKC, Nhập/xuất khác, Xử lý lệch, Trả hàng NCC) kể bằng lời thường: 57 thao tác theo design 1.4 (LCKC chỉ còn 5 thao tác trạng thái như LCNB), chứng từ gốc, các thao tác chính, điểm còn chờ xác nhận.
- [[wms-audit-root-doc-no]] — `rootDoc.no` = số chứng từ gốc (cột "Số chứng từ gốc"), chứng từ chính gom mọi thao tác của giao dịch; loại chứng từ gốc theo 6 luồng.
- [[wms-audit-root-doc-no-empty]] — `rootDoc.no` rỗng khi thao tác xảy ra trước khi chứng từ được tạo (RISK-03); design dùng `draftId` nhưng chưa ghi `draftId` nằm ở trường nào.
- [[wms-audit-root-doc-vs-subject-doc]] — chứng từ gốc (`rootDoc`) gom cả giao dịch; chứng từ thao tác (`subject`) là chứng từ bị tác động trực tiếp (phiếu xuất/nhập, hóa đơn, mã xử lý); LCNB (REQ-002 NSC-4653) chỉ có một loại chứng từ gốc là Số YĐC; trên Databricks (DRD v11) bảng stg chưa có `subject`, cột "Số chứng từ" tạm lấy `rootDoc.no`.
- [[wms-audit-uat-table-vs-spec]] — Bảng UAT `lc_test.lc_audit_log_audit_log` (18 dòng, chỉ PO_RECEIPT nguồn A) khớp đặc tả ở đa số cột; lệch so với design: `origin.channel` = API thay vì UNKNOWN, `data.skuCount` chưa định nghĩa, mã `no:` lạ trong `keys`; múi giờ chưa xác nhận. Bảng là view UAT của `lc_stg.lc_audit_log_audit_log` (DRD v9).
- [[wms-audit-uat-table-report-readiness]] — Bảng UAT `lc_test.lc_audit_log_audit_log` chưa đủ cho template 7 cột: có field cho 6/7 cột nhưng mới phủ 2/20 bước; Loại giao dịch / Thao tác chỉ cần dim thao tác (đang 0 dòng) seed đủ, tra theo cặp (`flow`, `action`), nhãn cần BA chốt; seed DRD 61 thao tác lệch với design 1.4 (57).
- [[wms-audit-in-lap-lai-nhieu-dong]] — Nhiều dòng cùng thao tác in trên một chứng từ không phải trùng: mỗi lần in một bản ghi và phải hiện trên báo cáo (REQ-03, registry, Excel "Mỗi lần in đều phải show lên"); chỉ barcode được gộp; ví dụ UAT 3 lần in biên bản bàn giao có `_id` và offset khác nhau; gold không ghi lý do in lại.
- [[wms-audit-ydc-ycdc]] — YĐC và YCĐC cùng là "Yêu cầu điều chuyển"; YCDC (chứng từ gốc của Xử lý lệch trong design 1.1/1.4 và DRD; ví dụ 1.4 còn dùng `YCDC-0007` cho yêu cầu LCNB) chưa tài liệu nào định nghĩa, gold chưa đủ căn cứ coi là đồng nghĩa, cần hỏi BA.

## knowledge-graphs

- [[graphrag-retrievers-khi-nao-dung]] — GraphRAG retrieve ra sao: khung 5 thành phần (query processor → retriever → organizer/reranking → generator trên knowledge graph) và bảng chọn retriever theo dạng câu hỏi (basic/parent-child, hypothetical question, graph-enhanced vector, global community summary) kèm reranking.

## rag-retrieval

- [[graphrag-retrievers-khi-nao-dung]] — GraphRAG retrieve ra sao: khung 5 thành phần (query processor → retriever → organizer/reranking → generator trên knowledge graph) và bảng chọn retriever theo dạng câu hỏi (basic/parent-child, hypothetical question, graph-enhanced vector, global community summary) kèm reranking.
