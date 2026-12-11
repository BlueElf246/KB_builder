---
topic: databricks-docs
sources: [choosing-between-a-materialized-view-and-a-job-maintained-delta-table-for-an-expensive-sql-query#s0]
updated: 2026-12-08
---

# Chọn materialized view hay Delta table do job duy trì cho một query SQL tốn kém

Thread hỏi đáp trên Databricks Community (người hỏi Hans Mueller, đăng 2026-09-16). Đây là ý kiến của người dùng cộng đồng, không phải trang tài liệu chính thức. Người hỏi có một view chạy khoảng 3 phút và cần chọn giữa view thường, materialized view (MV), Delta table dựng lại bằng job, hoặc Delta table cập nhật incremental bằng INSERT/MERGE. Hai câu trả lời cùng đề xuất bắt đầu bằng MV, rồi đo hành vi refresh trước khi tự viết logic incremental.

## Câu hỏi và bốn hướng đang cân nhắc   ^[choosing-between-a-materialized-view-and-a-job-maintained-delta-table-for-an-expensive-sql-query#s0]

Hoàn cảnh người hỏi nêu:
- Người hỏi còn mới với Databricks, chưa có nhiều kinh nghiệm về MV, Delta table, xử lý incremental và chi phí tính lại kết quả đã lưu.
- Có một Databricks SQL view gộp **5 nguồn dữ liệu** bằng join, aggregation và các phép biến đổi khác. Query view mất khoảng **3 phút**.
- Nhiều query downstream join vào view này. View thường chỉ lưu định nghĩa query, nên mỗi lần được tham chiếu thì query bên dưới chạy lại, và thời gian chạy của các query downstream tăng đáng kể.
- Dữ liệu gốc là đơn hàng. Đơn mới được thêm suốt ngày, và đơn vừa tạo cũng có thể bị sửa. Kết quả cần refresh đều đặn, ước chừng **1 đến 3 lần mỗi ngày**.

Bốn hướng người hỏi tìm được:

| # | Hướng | Ghi chú của người hỏi |
| --- | --- | --- |
| 1 | Giữ view thường | Luôn trả dữ liệu hiện tại nhưng chậm |
| 2 | Tạo MV và refresh theo lịch | Đọc nhanh hơn, chỉ chứa dữ liệu tới lần refresh gần nhất |
| 3 | Tạo Delta table, job định kỳ dựng lại | Đọc nhanh hơn, chỉ chứa dữ liệu tới lần refresh gần nhất |
| 4 | Tạo Delta table cập nhật incremental bằng INSERT hoặc MERGE | — |

Người hỏi hiểu rằng MV và Delta table do job duy trì đều đọc nhanh hơn nhưng chỉ chứa dữ liệu tới lần refresh gần nhất, nên phải cân giữa độ mới của dữ liệu và chi phí tính lại. Câu hỏi: hướng nào nhìn chung hợp nhất với loại workload này, và vì sao. Người hỏi muốn hiểu khái niệm và đánh đổi vì tình huống này sẽ gặp thường xuyên.

## Trả lời 1: MV không phải "tính lại toàn bộ theo lịch"   ^[choosing-between-a-materialized-view-and-a-job-maintained-delta-table-for-an-expensive-sql-query#s0]

Câu trả lời đầu (không ghi tên tác giả trong bài clip) nêu bốn ý:

1. **MV chạy trên Delta và refresh có tối ưu incremental.** Theo câu trả lời này, MV của Databricks được lưu bằng Delta, và việc refresh dùng bộ tối ưu incremental tên "Enzyme", cố cập nhật chỉ các dòng thay đổi trong kết quả thay vì tính lại tất cả. Sau khi tạo, xem **refresh history**: mỗi lần chạy ghi là **Incremental** hay **Complete**.
2. **Nút thắt hiện tại là view thường.** Mỗi lần query downstream đọc view thì cả query 3 phút chạy lại. Chuyển sang MV hoặc sang Delta table dựng bằng CTAS theo lịch đều giải quyết được chỗ đau này. Với 3 phút và 1-3 lần mỗi ngày thì chi phí tuyệt đối thấp; vấn đề chỉ là hiện đang phải trả quá thường xuyên.
3. **MV so với CTAS theo lịch.** MV có refresh incremental sẵn nếu hình dạng join/aggregation đủ điều kiện, và tự chuyển sang refresh toàn bộ nếu không đủ. Vì vậy, theo câu trả lời, MV "không tệ hơn" hướng CTAS và ít code phải bảo trì hơn.
4. **Delta table incremental bằng MERGE: để sau.**
   - Về chi phí mỗi lần refresh ở quy mô lớn thì đây là hướng rẻ nhất.
   - Nhưng bạn phải tự viết logic "cái gì đã thay đổi".
   - Logic này nhanh chóng phức tạp khi có aggregation: một đơn được sửa có thể ảnh hưởng aggregate trải qua các đơn khác trong cùng nhóm, nên thường phải tính lại cả nhóm chứ không chỉ dòng bị đụng tới.
   - Chỉ đáng làm khi refresh history cho thấy MV liên tục rơi về Complete và chi phí đó thực sự là vấn đề.

## Trả lời 2 (Aayush Sharma): kiểm điều kiện incremental trước khi quyết   ^[choosing-between-a-materialized-view-and-a-job-maintained-delta-table-for-an-expensive-sql-query#s0]

Aayush Sharma bổ sung một bước kiểm tra nhỏ trước khi chọn giữa MV và giải pháp Delta/MERGE tự viết.

**Kiểm query có đủ điều kiện refresh incremental không.** Databricks cho phép kiểm bằng `EXPLAIN CREATE MATERIALIZED VIEW`; kết quả cho biết query có refresh incremental được không và phần nào của query cản trở. Bài viết dẫn trang tài liệu `sql-ref-syntax-qry-explain-materialized-view`.

```sql
EXPLAIN CREATE MATERIALIZED VIEW mv_orders AS
SELECT ...
```

**Kiểm các bảng Delta nguồn.** Để refresh incremental hoạt động tốt nhất, trả lời này nói Databricks khuyến nghị bật row tracking, deletion vectors và change data feed khi áp dụng được (kèm link tới trang docs về incremental refresh). Ví dụ:

```sql
ALTER TABLE orders SET TBLPROPERTIES (
  delta.enableDeletionVectors = true,
  delta.enableRowTracking = true,
  delta.enableChangeDataFeed = true
)
```

**Thử vài lần refresh thực tế sau khi tạo MV:**
- một lô nhỏ đơn mới;
- cập nhật các đơn gần đây;
- một lô thay đổi lớn hơn.

**Lưu ý chính sách refresh.** Với chính sách AUTO mặc định, không có gì đảm bảo mọi lần refresh đều incremental. Hệ thống vẫn có thể chọn tính lại toàn bộ nếu mô hình chi phí của nó cho rằng cách đó rẻ hơn.

**Kế hoạch sau khi kiểm:**

| Kết quả quan sát | Quyết định |
| --- | --- |
| MV refresh incremental phần lớn các lần | Có thể giữ MV |
| MV liên tục rơi về full refresh và chi phí refresh đáng kể | Cân nhắc logic incremental Delta/MERGE tự viết |

Với workload này (cùng một phép biến đổi tốn kém được nhiều query downstream dùng lại, và chấp nhận độ mới 1-3 lần mỗi ngày), trả lời này đánh giá MV là ứng viên tốt để bắt đầu. Nên đo hành vi refresh thực tế trước khi đi vào việc tự bảo trì logic incremental.

## Liên kết
- [[#Trả lời 1: MV không phải "tính lại toàn bộ theo lịch"]] **DETAILS** → [[#Câu hỏi và bốn hướng đang cân nhắc]] — trả lời từng hướng trong bốn hướng người hỏi nêu
- [[#Trả lời 2 (Aayush Sharma): kiểm điều kiện incremental trước khi quyết]] **DETAILS** → [[#Trả lời 1: MV không phải "tính lại toàn bộ theo lịch"]] — bổ sung cách kiểm Incremental vs Complete và điều kiện bảng nguồn

## Key Takeaways
- Nút thắt là view thường chạy lại 3 phút mỗi lần đọc; MV hoặc CTAS theo lịch đều xử lý được.
- Cả hai câu trả lời đề xuất bắt đầu bằng MV, vì có refresh incremental sẵn và ít code phải bảo trì.
- Chỉ chuyển sang Delta/MERGE tự viết khi refresh history cho thấy MV liên tục full refresh và chi phí là vấn đề.
- Kiểm bằng `EXPLAIN CREATE MATERIALIZED VIEW`, bật row tracking, deletion vectors, change data feed ở bảng nguồn, thử ba kiểu lô thay đổi.
- AUTO không đảm bảo mọi lần refresh là incremental.

## Liên quan
- [[dbx-materialized-views]] — trang docs về MV: refresh incremental tự động, giới hạn, serverless
- [[dbx-tables-and-views-in-databricks]] — so sánh table, view, MV, streaming table

## Nguồn
- [[choosing-between-a-materialized-view-and-a-job-maintained-delta-table-for-an-expensive-sql-query]] (silver) — https://community.databricks.com/t5/data-engineering/choosing-between-a-materialized-view-and-a-job-maintained-delta/td-p/168752
