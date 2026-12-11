---
question: "Khi nào refresh materialized view là incremental hay complete, và materialized view khác bảng Delta Lake ở đâu?"
asked: 2026-12-08
topics: [databricks-docs]
based_on:
  - databricks-docs/mv-vs-job-maintained-delta-table#Câu hỏi và bốn hướng đang cân nhắc  (2026-12-08)
  - databricks-docs/mv-vs-job-maintained-delta-table#Trả lời 1: MV không phải "tính lại toàn bộ theo lịch"  (2026-12-08)
  - databricks-docs/mv-vs-job-maintained-delta-table#Trả lời 2 (Aayush Sharma): kiểm điều kiện incremental trước khi quyết  (2026-12-08)
  - databricks-docs/dbx-materialized-views#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-materialized-views#Automatic incremental updates  (2026-11-30)
  - databricks-docs/dbx-materialized-views#Materialized view limitations  (2026-11-30)
  - databricks-docs/dbx-create-materialized-view#Parameters  (2026-11-30)
  - databricks-docs/dbx-create-materialized-view#Limitations  (2026-11-30)
  - databricks-docs/dbx-tables-and-views-in-databricks#Materialized view  (2026-11-30)
  - databricks-docs/dbx-tables-and-views-in-databricks#Materialized view vs. streaming table  (2026-11-30)
  - databricks-docs/dbx-tables-and-views-in-databricks#Table  (2026-11-30)
  - databricks-docs/dbx-tables-and-views-in-databricks#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-what-is-delta-lake-in-databricks#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-what-is-delta-lake-in-databricks#Incremental and streaming workloads on Delta Lake  (2026-11-30)
---

# Khi nào refresh materialized view là incremental hay complete, và materialized view khác bảng Delta Lake ở đâu?

Materialized view (MV) **không phải một định dạng lưu trữ đối lập với bảng Delta Lake**: MV được lưu bằng Delta (`USING DELTA` là mặc định trong `CREATE MATERIALIZED VIEW`), và câu trả lời cộng đồng trong vault cũng nói MV của Databricks được lưu bằng Delta. Khác biệt thật là **ai duy trì nội dung bảng**, và mỗi lần refresh thì Databricks **tự** chọn `Incremental` hay `Complete` — bạn không chọn trực tiếp.

## MV khác bảng Delta Lake ở đâu

| | Materialized view | Bảng Delta Lake |
| --- | --- | --- |
| Định nghĩa | Được định nghĩa bằng một query, precompute và **lưu kết quả**; đọc nhanh hơn view thường nhưng tốn thêm dung lượng | Dataset có cấu trúc lưu ở một vị trí cụ thể; mặc định là Unity Catalog managed table |
| Ai ghi | Một **pipeline** sở hữu; pipeline khác không được sửa/ghi vào | Bạn ghi bằng SQL/DataFrame: `INSERT`, `UPDATE`, `DELETE`, `MERGE INTO` |
| Cập nhật | Theo refresh interval; pipeline theo dõi nguồn đổi rồi cập nhật, thường incremental | Bạn tự quyết: job dựng lại (CTAS) hoặc `MERGE`/`INSERT` từng phần |
| Định dạng | Delta (`USING DELTA` mặc định) | Mặc định Delta Lake; mọi bảng trên Databricks là Delta Lake table trừ khi nói khác |
| Tính năng đi kèm | Không hỗ trợ `OPTIMIZE`/`VACUUM` (maintenance tự động), không `CLONE`, không identity column | Đầy đủ: ACID qua transaction log, làm source/sink cho Structured Streaming, change data feed (CDF) |
| Độ trễ | Giây đến phút, không dùng cho low-latency | Tuỳ cách bạn ghi và job của bạn |
| Ngữ nghĩa xử lý | Batch semantics (streaming table mới là streaming semantics) | Tuỳ workload; hỗ trợ cả batch lẫn streaming trên cùng một bản dữ liệu |

## Khi nào dùng loại nào

MV hợp khi:
- Có **transform, join, aggregate** và kết quả được nhiều query/dataset downstream dùng lại.
- Cần kết quả **luôn đúng tại thời điểm update**, kể cả dữ liệu đến trễ hoặc sai thứ tự.
- Muốn "suy luận trên kết quả đã cache thay vì trên từng dòng" — chỉ viết query, không viết logic cập nhật.

Delta table tự duy trì chỉ đáng chuyển sang sau khi đã thử MV:

| Quan sát | Quyết định |
| --- | --- |
| MV refresh incremental phần lớn các lần | Giữ MV |
| MV liên tục rơi về full refresh và chi phí refresh đáng kể | Cân nhắc tự viết logic incremental Delta/`MERGE` |

Delta + `MERGE` là hướng rẻ nhất mỗi lần refresh ở quy mô lớn, nhưng bạn phải tự viết logic "cái gì đã thay đổi"; logic này phức tạp nhanh khi có aggregation vì sửa một đơn có thể buộc tính lại cả nhóm.

Ví dụ trong vault: một view join 5 nguồn chạy khoảng 3 phút, bị nhiều query downstream gọi lại, cần độ mới 1–3 lần/ngày → cả hai câu trả lời đều khuyên **bắt đầu bằng MV**, vì "không tệ hơn" Delta table dựng bằng CTAS theo lịch và ít code phải bảo trì hơn.

## Khi nào refresh là Incremental, khi nào là Complete

Mỗi lần refresh, Databricks cố chỉ xử lý phần dữ liệu cần thiết nhưng **luôn đảm bảo MV đúng** — kể cả khi phải tính lại toàn bộ. Mỗi lần chạy được ghi vào **refresh history** là `Incremental` hay `Complete`.

**Incremental khi:**

| Điều kiện | Ghi chú |
| --- | --- |
| Chạy trên **serverless compute** | Bắt buộc; trên classic compute MV **luôn** bị tính lại toàn bộ mỗi lần update |
| Query đủ điều kiện | Kiểm trước bằng `EXPLAIN CREATE MATERIALIZED VIEW` |
| Bảng Delta nguồn được bật hỗ trợ | `delta.enableRowTracking`, `delta.enableDeletionVectors`, `delta.enableChangeDataFeed` |
| MV có expectations | Vẫn incremental "in most cases" |

Ví dụ: MV `sales_report` join hai bảng rồi group by country; nguồn thêm 200 dòng thuộc 3 nước và cập nhật 5.000 dòng tương ứng → **chỉ 3 dòng** trong MV được cập nhật thay vì cả báo cáo.

**Complete khi:**

| Nguyên nhân | Chi tiết |
| --- | --- |
| Chính sách `AUTO` mặc định | Không đảm bảo mọi lần đều incremental — hệ thống có thể chọn tính lại toàn bộ nếu thấy rẻ hơn |
| Một số thay đổi ở input buộc tính lại toàn bộ | Gold chỉ nói "một số", không liệt kê |
| Phép tính không incremental được | "Not all computations can be incrementally computed" |
| UDF đổi hành vi | Databricks cố phát hiện và full refresh; UDF gọi hàm/thư viện khác có thể đổi mà nó không nhận ra (ví dụ nâng cấp thư viện) → bạn phải tự full refresh |
| Classic compute | Full recompute mỗi lần update |

**Cách kiểm:** chạy `EXPLAIN CREATE MATERIALIZED VIEW`, tạo MV, xem refresh history, rồi thử ba kiểu lô — một lô nhỏ đơn mới, cập nhật đơn gần đây, một lô thay đổi lớn hơn.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Báo cáo phải ghép dữ liệu từ nhiều nguồn; mỗi lần chạy mất vài phút. Câu hỏi đặt ra là nên để hệ thống tự làm sẵn và tự làm mới báo cáo, hay tự viết quy trình ghi ra bảng — và mỗi lần làm mới thì hệ thống sửa phần thay đổi hay làm lại từ đầu.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Materialized view (MV) | "View đã hiện thực hoá": báo cáo được tính sẵn và lưu lại, khác view thường chỉ lưu công thức nên lần nào đọc cũng phải tính lại |
| Bảng Delta Lake | Bảng có nhật ký giao dịch, cho phép sửa/thêm/xoá từng dòng và xem lại phiên bản cũ |
| Incremental refresh | Chỉ tính lại phần dữ liệu đã thay đổi |
| Complete / full refresh | Xoá kết quả cũ và tính lại toàn bộ từ đầu |
| Refresh history | Lịch sử các lần làm mới, ghi rõ lần đó là incremental hay complete |
| Serverless compute | Hạ tầng do Databricks quản lý, không phải tự dựng cụm máy |
| Upsert / MERGE | Một lệnh vừa thêm dòng mới vừa cập nhật dòng đã có |

### Từng bước bằng lời thường

1. **Hai thứ này không phải hai loại ổn lưu trữ để chọn.** Báo cáo tính sẵn cũng được lưu trên cùng định dạng bảng Delta; khác nhau là **ai chịu trách nhiệm cập nhật** — hệ thống tự lo, hay bạn tự viết quy trình.
2. **Mặc định nên chọn báo cáo tính sẵn.** Hợp khi một phép tính đắt được nhiều báo cáo khác dùng lại và cần số liệu luôn khớp với nguồn, kể cả khi dữ liệu về muộn.
3. **Chỉ tự viết quy trình cập nhật khi có bằng chứng.** Bằng chứng là lịch sử làm mới cho thấy lần nào cũng phải làm lại từ đầu, và chi phí đó thật sự đau. Tự viết thì rẻ hơn mỗi lần chạy nhưng bạn phải tự xác định "cái gì đã đổi", và việc này rất dễ sai khi báo cáo có cộng gộp theo nhóm.
4. **Chuyện sửa phần thay đổi hay làm lại từ đầu là do hệ thống quyết.** Nó ưu tiên sửa phần thay đổi, nhưng nếu thấy làm lại từ đầu rẻ hơn hoặc an toàn hơn thì làm vậy. Kết quả luôn đúng; chỉ khác là tốn bao nhiêu công.
5. **Hai điều dễ bỏ sót.** Phải chạy trên hạ tầng do Databricks quản lý mới có ưu đãi "chỉ sửa phần thay đổi". Và nếu báo cáo dùng một hàm tự viết mà sau đó bạn nâng cấp thư viện bên dưới, hệ thống có thể không biết hàm đã đổi hành vi — bạn phải chủ động làm lại toàn bộ.
6. **Cách theo dõi:** mở lịch sử làm mới, xem mỗi lần ghi "chỉ phần thay đổi" hay "làm lại toàn bộ".

## Dựa trên

- [[mv-vs-job-maintained-delta-table#Câu hỏi và bốn hướng đang cân nhắc]] — view 3 phút bị nhiều query downstream đọc lại; bốn hướng và đánh đổi độ mới vs chi phí
- [[mv-vs-job-maintained-delta-table#Trả lời 1: MV không phải "tính lại toàn bộ theo lịch"]] — MV lưu bằng Delta, refresh history ghi Incremental/Complete; MV không tệ hơn CTAS theo lịch; chỉ chuyển sang MERGE khi chi phí là vấn đề
- [[mv-vs-job-maintained-delta-table#Trả lời 2 (Aayush Sharma): kiểm điều kiện incremental trước khi quyết]] — `EXPLAIN CREATE MATERIALIZED VIEW`, bật row tracking/deletion vectors/CDF, thử ba kiểu lô, `AUTO` không đảm bảo incremental
- [[dbx-materialized-views#Giới thiệu]] — MV là pipeline object (query + flow + cached results); theo dõi thay đổi nguồn; hợp với transform/join/aggregate; luôn đúng tại thời điểm update
- [[dbx-materialized-views#Automatic incremental updates]] — thường incremental nhưng luôn đúng; incremental cần serverless, classic thì full recompute; ví dụ `sales_report` 3 dòng
- [[dbx-materialized-views#Materialized view limitations]] — full recompute có thể đắt; độ trễ giây-phút; không phải phép tính nào cũng incremental; UDF đổi hành vi; không `CLONE`
- [[dbx-create-materialized-view#Parameters]] — `USING DELTA` là mặc định; MV có expectations vẫn incremental "in most cases"
- [[dbx-create-materialized-view#Limitations]] — MV không hỗ trợ `OPTIMIZE`/`VACUUM`, không `CLONE`, không identity column
- [[dbx-tables-and-views-in-databricks#Materialized view]] — MV precompute và lưu kết quả, nhanh hơn view nhưng tốn thêm dung lượng
- [[dbx-tables-and-views-in-databricks#Materialized view vs. streaming table]] — MV dùng batch semantics, streaming table dùng streaming semantics
- [[dbx-tables-and-views-in-databricks#Table]] — table lưu ở một vị trí, mặc định UC managed, ghi bằng `INSERT`/`UPDATE`/`DELETE`/`MERGE INTO`
- [[dbx-tables-and-views-in-databricks#Giới thiệu]] — bốn đối tượng dữ liệu lõi của data engineering trên Databricks
- [[dbx-what-is-delta-lake-in-databricks#Giới thiệu]] — Delta Lake là format mặc định; ACID, transaction log; một bản dữ liệu cho cả batch và streaming
- [[dbx-what-is-delta-lake-in-databricks#Incremental and streaming workloads on Delta Lake]] — Delta table làm source/sink cho Structured Streaming; change data feed

> [!note] Heading thêm bằng tay (C19)
> Bốn heading dưới đây không nằm trong kết quả truy xuất cho câu hỏi của trang và được thêm bằng tay vì đúng nội dung cần trả lời, đọc trực tiếp từ gold:
> - `dbx-materialized-views#Automatic incremental updates` và `dbx-tables-and-views-in-databricks#Materialized view vs. streaming table` — bài *Materialized views* bị coi là hub nên cạnh của nó bị bỏ khi `include_hubs=False`, và phần "khi nào incremental/complete" chỉ có ở heading này.
> - `dbx-tables-and-views-in-databricks#Table` và `dbx-what-is-delta-lake-in-databricks#Giới thiệu` — nửa câu hỏi "MV khác bảng Delta Lake ở đâu" cần mô tả bảng Delta, nhưng truy xuất trả về ít heading phía Delta cho cách diễn đạt này.

## Câu hỏi liên quan

- [[on-tap-module-3-spark-declarative-pipelines]] — ôn Module 3 SDP: streaming table / materialized view / view, checkpoint, serverless vs classic
