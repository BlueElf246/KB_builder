---
question: "Ôn Module 2 khoá Data Engineering with Databricks: Deploy Workloads with Lakeflow Jobs — lý thuyết và checkpoint"
asked: 2026-12-04
topics: [de-learning-resources, databricks-docs]
based_on:
  - de-learning-resources/khoa-hoc-data-engineering-with-databricks  (2026-11-30)
  - databricks-docs/dbx-lakeflow-jobs  (2026-11-30)
  - databricks-docs/dbx-control-the-flow-of-tasks-within-lakeflow-jobs  (2026-11-30)
  - databricks-docs/dbx-configure-task-dependencies#Run if condition options  (2026-11-30)
  - databricks-docs/dbx-configure-task-dependencies#Example job with task dependencies  (2026-11-30)
  - databricks-docs/dbx-add-branching-logic-to-a-job-with-the-ifelse-task#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-add-branching-logic-to-a-job-with-the-ifelse-task#Configure dependencies on an If/else condition  (2026-11-30)
  - databricks-docs/dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Parameter types for the For each task  (2026-11-30)
  - databricks-docs/dbx-use-task-values-to-pass-information-between-tasks#Set task values  (2026-11-30)
  - databricks-docs/dbx-use-task-values-to-pass-information-between-tasks#Reference task values  (2026-11-30)
  - databricks-docs/dbx-parameterize-jobs#Job parameters vs. task parameters  (2026-11-30)
  - databricks-docs/dbx-configure-compute-for-jobs#Recommended compute for each task  (2026-11-30)
  - databricks-docs/dbx-configure-compute-for-jobs#Share compute across tasks  (2026-11-30)
  - databricks-docs/dbx-run-jobs-on-a-schedule  (2026-11-30)
  - databricks-docs/dbx-trigger-jobs-when-new-files-arrive  (2026-11-30)
  - databricks-docs/dbx-trigger-jobs-when-source-tables-are-updated#Add a table update trigger  (2026-11-30)
  - databricks-docs/dbx-trigger-jobs-when-source-tables-are-updated#Requirements  (2026-11-30)
  - databricks-docs/dbx-run-jobs-continuously#Configure job to run in continuous mode  (2026-11-30)
  - databricks-docs/dbx-run-jobs-continuously#Failure handling for continuous jobs  (2026-11-30)
  - databricks-docs/dbx-configure-and-edit-lakeflow-jobs#Enable queueing of job runs  (2026-11-30)
  - databricks-docs/dbx-configure-and-edit-lakeflow-jobs#Configure maximum concurrent runs  (2026-11-30)
  - databricks-docs/dbx-configure-and-edit-lakeflow-jobs#Add tags to a job  (2026-11-30)
  - databricks-docs/dbx-configure-and-edit-tasks-in-lakeflow-jobs#Set a retry policy  (2026-11-30)
  - databricks-docs/dbx-configure-and-edit-tasks-in-lakeflow-jobs#Configure thresholds for task run duration or streaming backlog metrics  (2026-11-30)
  - databricks-docs/dbx-troubleshoot-and-repair-job-failures#Fix the cause of failure  (2026-11-30)
  - databricks-docs/dbx-troubleshoot-and-repair-job-failures#Re-run failed and skipped tasks  (2026-11-30)
  - databricks-docs/dbx-monitor-lakeflow-jobs#How Databricks determines job run status  (2026-11-30)
  - databricks-docs/dbx-monitor-lakeflow-jobs#View runs for a single job  (2026-11-30)
  - databricks-docs/dbx-monitor-job-health#How job health works  (2026-11-30)
  - databricks-docs/dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Compare the performance modes  (2026-11-30)
---

# Ôn Module 2 — Deploy Workloads with Lakeflow Jobs

Lakeflow Jobs là bộ điều phối của Databricks. Một **job** gồm nhiều **task** (notebook, SQL, pipeline, Python script…). Các task nối với nhau thành **DAG** (đồ thị có hướng, không có vòng lặp). **Trigger** quyết định khi nào job chạy. **Repair, retries và monitoring** giúp xử lý khi job lỗi.

---

## Phần 1 — Thành phần cốt lõi và DAG

- **Job** gồm các thuộc tính: trigger, parameters, notifications, Git, tags, compute, performance mode, số lần chạy đồng thời tối đa (max concurrent runs) và hàng đợi (queue).
- **Task** là một bước của job: notebook, Python script, SQL, pipeline, dbt, JAR, If/else, For each, Run Job…
- **DAG**: task phía trước (upstream) chạy trước task phía sau (downstream), và các task chạy song song nhiều nhất có thể. Ví dụ trong gold:
  - Task 1 là gốc.
  - Task 2 và Task 3 cùng chờ Task 1.
  - Task 4 chờ cả Task 2 và Task 3.
- **Trạng thái lần chạy** được tính theo các **task lá**, tức task không có task nào phụ thuộc vào nó:

| Kết quả | Khi nào |
| --- | --- |
| Succeeded | Mọi task thành công |
| Succeeded with failures | Có task lỗi nhưng mọi task lá đều thành công |
| Failed | Có ít nhất một task lá lỗi |
| Skipped | Vượt giới hạn số lần chạy đồng thời |
| Timed Out / Canceled | Chạy quá giờ hoặc bị huỷ |

- **Giới hạn**:
  - 2000 task run chạy đồng thời (vượt thì báo lỗi 429).
  - Tạo tối đa 10.000 job mỗi giờ.
  - Lưu tối đa 12.000 job.
  - Tối đa 1000 task mỗi job.
- **Compute khuyến nghị theo loại task**:

| Task | Khuyến nghị |
| --- | --- |
| Notebook, Python script, wheel, JAR | Serverless jobs |
| SQL, dbt | Serverless SQL warehouse |
| Pipeline | Serverless pipeline |
| Spark Submit | Chỉ chạy trên classic jobs |

  - Không khuyến nghị dùng all-purpose compute cho production.
  - Nếu nhiều task dùng chung một job compute, compute bật khi task đầu tiên chạy và tắt sau task cuối, nhờ đó giảm thời gian khởi động.

> [!question] Checkpoint 1
> 1. Job gồm A → B, A → C, (B, C) → D. B lỗi nên D bị đánh `Upstream failed`. Job ra kết quả gì?
> 2. Task SQL nên chạy trên compute nào?
>
> **Đáp án:**
> 1. **Failed**, vì D là task lá duy nhất và không thành công.
> 2. Serverless SQL warehouse (pro warehouse cũng được hỗ trợ).

---

## Phần 2 — Tạo và lên lịch job (trigger)

| Trigger | Dùng khi | Điểm cần nhớ |
| --- | --- | --- |
| **Scheduled** | Chạy theo giờ cố định | Chọn Simple, hoặc Advanced (Quartz cron, có múi giờ). Hai lần chạy cách nhau tối thiểu 10 giây. Nếu chọn múi giờ có giờ mùa hè (DST), job chạy theo giờ có thể bị bỏ qua hoặc trễ. |
| **File arrival** | Có file mới đến | *Minimum time between triggers* là thời gian chờ giữa hai lần chạy (cooldown). *Wait after last change* chờ cho tới khi file ngừng đến, mỗi file mới thì đếm lại từ đầu (debounce). Khi chưa bật file events: tối đa 10.000 file trong vị trí theo dõi và 50 job dùng trigger này. |
| **Table update** | Bảng nguồn có thay đổi (update, merge, delete) | Chọn chạy khi *Any table* hay *All tables* cập nhật. Có cooldown và debounce như trên. Principal trong **Run as** phải có quyền `SELECT` trên bảng. Theo dõi hơn 10 bảng thì cần file events. |
| **Continuous** | Streaming chạy liên tục | Chỉ một lần chạy tại một thời điểm, giữa hai lần chạy cách nhau dưới 60 giây. **Không dùng được** task dependencies và retry policy; khi lỗi, job tự chạy lại với khoảng chờ tăng dần (exponential backoff). Trên serverless chỉ dùng được trigger có điểm dừng như `AvailableNow`. |

**Queue và số lần chạy đồng thời**:
- Mặc định mỗi job chỉ có 1 lần chạy đồng thời.
- Job tạo bằng UI sau ngày 15/4/2024 bật queue sẵn: khi chạm giới hạn, lần chạy mới vào hàng đợi tối đa 48 giờ thay vì bị bỏ qua (skip).

> [!question] Checkpoint 2
> 1. File CSV đến theo đợt, mỗi đợt khoảng 20 file cách nhau vài giây. Muốn mỗi đợt chỉ chạy một lần thì cấu hình gì?
> 2. Vì sao job continuous không gắn retry policy?
>
> **Đáp án:**
> 1. Đặt *Wait after last change* ngắn hơn khoảng cách giữa hai đợt nhưng dài hơn khoảng cách giữa các file trong một đợt. Ví dụ trong gold là 60 giây.
> 2. Job continuous tự chạy lại cả job bằng exponential backoff, không giới hạn số lần. Ở mức task chỉ có thể chọn **Task retry mode = On failure**.

---

## Phần 3 — Task có điều kiện và task lặp

**Run if** quyết định một task có chạy hay không, dựa trên kết quả các task phía trước:

| Điều kiện | Task chạy khi | Không thoả thì task bị đánh |
| --- | --- | --- |
| All succeeded *(mặc định)* | Mọi task phía trước thành công | `Upstream failed` |
| At least one succeeded | Có ít nhất một task thành công | `Upstream failed` |
| None failed | Không task nào lỗi và có ít nhất một task đã chạy | `Upstream failed` |
| All done | Mọi task phía trước đã chạy xong, bất kể kết quả | — |
| At least one failed | Có ít nhất một task lỗi | `Excluded` (bỏ qua) |
| All failed | Mọi task đều lỗi | `Excluded` |

Cách các trạng thái được tính:
- Task phía trước ở trạng thái `Excluded` được coi là **thành công**.
- `Upstream failed` và `Upstream canceled` được coi là **lỗi**.
- `Excluded` lan theo chuỗi: A excluded thì B excluded, rồi C cũng excluded.
- Khi huỷ một lần chạy, task có điều kiện bắt lỗi (ví dụ task cleanup) vẫn chạy.

**If/else condition**:
- Biểu thức gồm hai toán hạng và một toán tử, ví dụ `{{tasks.process_records.values.bad_records}} > 0`.
- Toán hạng có thể là job parameter, task parameter hoặc task value.
- `==` và `!=` so sánh **chuỗi**, nên `12.0 == 12` là false.
- `>`, `>=`, `<`, `<=` so sánh **số**, nên `12.0 >= 12` là true.
- Task phía sau chọn nhánh `<task> (true)` hoặc `<task> (false)`.
- Task If/else lỗi nếu task phía trước cung cấp giá trị cho nó bị disable.

**For each**:
- Chạy một task lồng bên trong cho từng phần tử của mảng input. Không được lồng For each trong For each.
- **Concurrency** mặc định là 1.
- Input có thể là:
  - JSON gõ trực tiếp, tối đa 5.000 ký tự;
  - task value, tối đa 48 KB;
  - job parameter, tối đa 10.000 ký tự.
- Task lồng đọc giá trị từng vòng bằng `{{input}}` hoặc `{{input.table}}`.

**Task values**:
- Ghi bằng `dbutils.jobs.taskValues.set(key, value)`, chỉ trong notebook Python. Giá trị phải là JSON hợp lệ và không quá 48 KiB.
- Nên đọc bằng dynamic value reference `{{tasks.<task>.values.<key>}}`.
- Không nên dùng `get()` có giá trị mặc định: tên task bị ghi cứng trong code, và giá trị mặc định che mất lỗi thật.

**Parameters**:
- **Job parameter** đặt ở mức job, được đẩy xuống các task, và có thể ghi đè khi bấm *Run now with different parameters*. Giá trị mặc định **không phải** cơ chế bảo mật.
- **Task parameter** đặt ở từng task. Notebook đọc qua `dbutils.widgets`; Python script nhận như tham số dòng lệnh.

> [!question] Checkpoint 3
> 1. Muốn task `cleanup` luôn chạy dù các task trước thành công hay lỗi thì chọn Run if nào?
> 2. Task `ingest` đếm `bad_records`. Muốn chỉ chạy `quarantine` khi có bản ghi lỗi thì làm sao?
> 3. Muốn chạy cùng một phép biến đổi cho 30 bảng, 5 bảng song song, thì làm sao?
>
> **Đáp án:**
> 1. **All done**.
> 2. Thêm task If/else với điều kiện `{{tasks.ingest.values.bad_records}} > 0`, rồi cho `quarantine` phụ thuộc vào nhánh `(true)`.
> 3. Dùng For each: input là mảng tên bảng (JSON hoặc task value), Concurrency = 5, notebook lồng bên trong đọc `{{input}}`.

---

## Phần 4 — Xử lý lỗi và theo dõi

**Retries (mức task)**:
- Với hầu hết cấu hình, mặc định task lỗi **không** được chạy lại.
- Job serverless tự tối ưu việc retry.
- Nếu đặt cả Timeout và Retries, timeout áp dụng cho **từng** lần retry.

**Repair run**:
- Chỉ chạy lại các task lỗi hoặc bị skip và các task phụ thuộc vào chúng; task đã thành công không chạy lại.
- Repair dùng **cấu hình hiện tại**, nên có thể sửa notebook hay cluster trước khi repair.
- Chỉ áp dụng cho job có từ 2 task trở lên. Job một task thì bấm *Run now*.
- ⚠️ Lakeflow Jobs không tự làm task idempotent: task đã ghi được một phần rồi mới lỗi thì khi repair có thể ghi trùng dữ liệu.

**Nguyên nhân lỗi thường gặp và cách sửa**:
- Sai cấu hình: sửa task.
- Thiếu tài nguyên: đổi cluster, hoặc nhờ admin tăng quota.
- Vượt max concurrent runs: chờ các lần chạy khác xong, hoặc tăng giới hạn.

**Theo dõi**:
- *Matrix view*: mỗi ô có màu theo trạng thái — xanh lá là thành công, đỏ là lỗi, hồng là bị skip, vàng là đang chờ retry.
- Ngoài ra có *Graph view*, *Timeline view* (job serverless có kèm query profile) và *List view*.
- *Metric thresholds* cảnh báo khi chạy lâu hơn thời gian dự kiến hoặc khi streaming backlog vượt ngưỡng.
- Bảng hệ thống `system.lakeflow` cho xem lịch sử chạy trên toàn account.

**Job health** gộp thành một trạng thái Healthy / Warning / Unhealthy:
- **Unhealthy**: lần chạy cuối lỗi sau khi đã hết retry.
- **Warning**: vượt ngưỡng do người dùng đặt, hoặc thời gian chạy lệch quá 2 độ lệch chuẩn so với 25 lần chạy thành công gần nhất.
- Không áp dụng cho job continuous; với job này, xem các lần chạy gần đây.

> [!question] Checkpoint 4
> 1. Job 5 task lỗi ở task 4 vì thiếu quota. Sau khi tăng quota, làm sao để không phải chạy lại task 1–3?
> 2. Task 4 là `INSERT INTO` và đã ghi được một nửa thì lỗi. Repair có an toàn không?
>
> **Đáp án:**
> 1. Dùng **Repair run**: chỉ task 4 và các task phía sau nó được chạy lại.
> 2. Không chắc an toàn. Repair chạy lại task từ đầu nên có thể nhân đôi dữ liệu; cần thiết kế task idempotent (MERGE hoặc overwrite).

---

## Phần 5 — Production và best practices

**Performance mode (serverless)**:
- *Performance-optimized* (mặc định): khởi động dưới 1 phút, nhưng tốn nhiều DBU hơn.
- *Standard*: khởi động khoảng 4–6 phút, tốn ít DBU hơn với cùng đơn giá.
- Job batch chạy theo lịch nên thử Standard nếu vẫn đáp ứng được yêu cầu về độ mới của dữ liệu (freshness).

**Quản lý job bằng code**: CLI, Declarative Automation Bundles (DABs), SDK, REST API, Airflow. Job deploy bằng DABs chỉ xem được trên UI (read-only).

**Tags**: dùng để lọc job, và được gắn sang job cluster. Không ghi dữ liệu nhạy cảm vào tag.

**Modular orchestration**: task **Run Job** cho phép một job gọi job khác.

> [!question] Checkpoint 5
> Job ETL chạy đêm, không gấp, chỉ cần xong trước 7h sáng. Nên chọn performance mode nào?
>
> **Đáp án:** Chọn Standard nếu các lần chạy thử vẫn xong trước 7h; nếu không kịp thì dùng performance-optimized.

---

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Bài toán là làm cho việc xử lý dữ liệu chạy tự động, đúng giờ, đúng thứ tự, và khi có bước hỏng thì sửa nhanh mà không phải làm lại từ đầu.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Job | Một quy trình tự động, ví dụ "cập nhật báo cáo mỗi sáng" |
| Task | Một bước trong quy trình |
| DAG | Sơ đồ thứ tự các bước: bước nào phải chờ bước nào |
| Trigger | Điều kiện để quy trình bắt đầu: theo giờ, khi có file mới, khi bảng thay đổi, hoặc chạy liên tục |
| Run if | Luật chạy của một bước, ví dụ "chỉ chạy khi các bước trước ổn" hay "luôn chạy" |
| If/else | Rẽ nhánh, ví dụ có bản ghi lỗi thì đi sang nhánh cách ly |
| For each | Làm cùng một việc cho nhiều đối tượng, ví dụ cho 30 bảng |
| Repair | Chỉ chạy lại những bước bị hỏng |
| Retry | Tự động thử lại khi một bước lỗi |
| Job health | Đèn sức khoẻ xanh / vàng / đỏ của mỗi quy trình |
| Performance mode | Chọn giữa khởi động nhanh nhưng tốn hơn, và khởi động chậm hơn nhưng rẻ hơn |

### Từng bước bằng lời thường

1. Chia quy trình thành các bước và vẽ thứ tự: bước nào trước, bước nào chạy song song.
2. Chọn lúc chạy: theo lịch, khi có file hoặc dữ liệu mới, hoặc chạy liên tục cho dữ liệu thời gian thực. Khi file đến theo đợt, có thể cài "chờ hết đợt rồi mới chạy" để mỗi đợt chỉ chạy một lần.
3. Gắn luật cho từng bước: bước dọn dẹp luôn chạy; nhánh cách ly chỉ chạy khi có dữ liệu lỗi; một bước có thể lặp cho nhiều bảng.
4. Khi có lỗi: xem bảng màu để tìm bước hỏng, sửa nguyên nhân, rồi chạy lại riêng bước đó. Bước nào đã ghi được một nửa dữ liệu thì chạy lại có thể bị trùng, nên cần thiết kế để chạy lại vẫn an toàn.
5. Khi đưa vào vận hành thật: chọn chế độ tiết kiệm nếu vẫn kịp giờ, đặt ngưỡng cảnh báo khi chạy chậm, và theo dõi đèn sức khoẻ của quy trình.

## Còn thiếu trong gold

Gold chưa có:
- bài riêng về task **Run Job** và cách chia job thành module (BONUS LAB *Modular Orchestration*);
- bài **Add notifications on a job** (email, Slack, webhook);
- tài liệu tham chiếu **Jobs system table**;
- trang **Python script task**.

Bronze nên clip thêm các trang docs: `jobs/tasks/run-job`, `jobs/notifications`, `admin/system-tables/jobs`, `jobs/tasks/python-script`.

## Dựa trên

- [[khoa-hoc-data-engineering-with-databricks]] — dàn bài Module 2
- [[dbx-lakeflow-jobs]] — khái niệm job/task/trigger, giới hạn, cách quản lý bằng code
- [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs]] — retries, Run if, If/else, For each, disabled task
- [[dbx-configure-task-dependencies#Run if condition options]] — 6 điều kiện, Excluded / Upstream failed
- [[dbx-configure-task-dependencies#Example job with task dependencies]] — ví dụ DAG 4 task
- [[dbx-add-branching-logic-to-a-job-with-the-ifelse-task#Giới thiệu]] — biểu thức, so sánh chuỗi và so sánh số
- [[dbx-add-branching-logic-to-a-job-with-the-ifelse-task#Configure dependencies on an If/else condition]] — nhánh true/false
- [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Parameter types for the For each task]] — các loại input và giới hạn 5.000 ký tự / 48 KB / 10.000 ký tự
- [[dbx-use-task-values-to-pass-information-between-tasks#Set task values]] — `taskValues.set`, 48 KiB
- [[dbx-use-task-values-to-pass-information-between-tasks#Reference task values]] — dynamic value reference
- [[dbx-parameterize-jobs#Job parameters vs. task parameters]] — ghi đè tham số, mặc định không phải cơ chế bảo mật
- [[dbx-configure-compute-for-jobs#Recommended compute for each task]] — bảng compute theo task
- [[dbx-configure-compute-for-jobs#Share compute across tasks]] — compute dùng chung giữa các task
- [[dbx-run-jobs-on-a-schedule]] — cron, tối thiểu 10 giây, DST
- [[dbx-trigger-jobs-when-new-files-arrive]] — cooldown/debounce, 10.000 file / 50 job
- [[dbx-trigger-jobs-when-source-tables-are-updated#Add a table update trigger]] — Any/All, tuỳ chọn nâng cao
- [[dbx-trigger-jobs-when-source-tables-are-updated#Requirements]] — quyền SELECT của Run as
- [[dbx-run-jobs-continuously#Configure job to run in continuous mode]] — giới hạn của job continuous
- [[dbx-run-jobs-continuously#Failure handling for continuous jobs]] — exponential backoff
- [[dbx-configure-and-edit-lakeflow-jobs#Enable queueing of job runs]] — queue 48 giờ
- [[dbx-configure-and-edit-lakeflow-jobs#Configure maximum concurrent runs]] — mặc định 1 lần chạy đồng thời
- [[dbx-configure-and-edit-lakeflow-jobs#Add tags to a job]] — tag
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Set a retry policy]] — retry mặc định, timeout áp dụng cho từng lần retry
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Configure thresholds for task run duration or streaming backlog metrics]] — ngưỡng cảnh báo
- [[dbx-troubleshoot-and-repair-job-failures#Fix the cause of failure]] — nguyên nhân lỗi và cách sửa
- [[dbx-troubleshoot-and-repair-job-failures#Re-run failed and skipped tasks]] — repair, cảnh báo idempotent
- [[dbx-monitor-lakeflow-jobs#How Databricks determines job run status]] — task lá
- [[dbx-monitor-lakeflow-jobs#View runs for a single job]] — matrix view, màu trạng thái
- [[dbx-monitor-job-health#How job health works]] — Healthy / Warning / Unhealthy
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines#Compare the performance modes]] — Standard vs performance-optimized

## Câu hỏi liên quan

- [[on-tap-module-1-lakeflow-connect]] — Module 1 (ingest), bước trước Module 2
- [[use-case-ingest-object-storage-copy-into-auto-loader]] — schedule COPY INTO / Auto Loader / streaming table bằng job
