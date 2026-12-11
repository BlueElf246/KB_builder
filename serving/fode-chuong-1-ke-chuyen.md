---
question: "Kể lại chương 1 sách Fundamentals of Data Engineering theo cách kể truyện dễ hiểu, lôi cuốn"
asked: 2026-11-20
topics: [data-engineering-fundamentals]
format: story
artifact: https://claude.ai/code/artifact/bdda0e1b-eaf6-4be2-81b6-f6a94b2c2d87
based_on:
  - data-engineering-fundamentals/data-engineering-described#Bối cảnh và phạm vi cuốn sách  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Data engineering được mô tả thế nào  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Định nghĩa data engineering và data engineer  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Data engineering lifecycle  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Giai đoạn đầu (1980–2000): từ data warehousing tới web  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Đầu những năm 2000: data engineering hiện đại ra đời  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Những năm 2000–2010: big data engineering  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Những năm 2020: engineering cho data lifecycle  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Data engineering và data science  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Data maturity  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Ba giai đoạn data maturity  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Trách nhiệm business  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Trách nhiệm kỹ thuật và ngôn ngữ chính  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Sức mạnh bất ngờ của SQL  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Theo kịp một lĩnh vực thay đổi nhanh  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Type A và Type B data engineer  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Internal-facing và external-facing data engineer  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Các vai trò kỹ thuật upstream  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Các bên liên quan downstream  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Data engineer và lãnh đạo business (C-suite)  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Project manager, product manager và các quản lý khác  (2026-12-02)
  - data-engineering-fundamentals/data-engineering-described#Kết luận chương 1  (2026-12-02)
---

# Người dựng đường ống — Chương 1 kể lại

Chương 1 của *Fundamentals of Data Engineering* trả lời ba câu hỏi: data engineering là gì, nó từ đâu ra, và data engineer làm việc với ai. Dưới đây là chương đó được kể lại thành truyện. Bản trình bày đẹp (có sơ đồ) ở [artifact](https://claude.ai/code/artifact/bdda0e1b-eaf6-4be2-81b6-f6a94b2c2d87).

> [!note] Nhân vật hư cấu
> Linh (data scientist mới vào một công ty bán lẻ) và anh Khoa (data engineer lâu năm) là nhân vật hư cấu để dẫn chuyện. Mọi kiến thức, con số và mốc thời gian lấy từ bài gold [[data-engineering-described]].

## Cảnh 1 — Ba tuần không có mô hình nào

Ba tuần sau ngày nhận việc, Linh vẫn chưa train được mô hình nào. Cô đã xin quyền vào bốn cơ sở dữ liệu, tải về một đống file CSV có tên cột khác nhau, và viết hàng trăm dòng code chỉ để làm sạch ngày tháng. Laptop của cô không chứa nổi toàn bộ dữ liệu, nên cô phải lấy mẫu một phần nhỏ.

**Linh:** Em được tuyển để làm AI mà toàn đi dọn dữ liệu. Em có làm sai gì không anh?

**Khoa:** Không sai đâu, chuyện này rất phổ biến. Người ta hay nói data scientist mất khoảng 70–80% thời gian cho việc thu thập, làm sạch và xử lý dữ liệu. Con số đó còn đang bị tranh luận. Nhưng theo hai tác giả, nó thường cho thấy công ty chưa có nền tảng dữ liệu tốt, chứ không phải do em kém.

Anh lấy tờ giấy ăn, vẽ một kim tự tháp (giản lược theo *Data Science Hierarchy of Needs* của Monica Rogati, 2017):

```
            AI / ML
       Làm sạch, xử lý
  Di chuyển, lưu trữ, hạ tầng
       Thu thập dữ liệu
```

**Khoa:** Em đang muốn làm tầng trên cùng, nhưng ba tầng dưới chưa ai xây. Rogati nói phải có nền dữ liệu vững trước rồi mới làm AI. Lý tưởng là data scientist dành hơn 90% thời gian cho analytics, thí nghiệm và ML. Ba tầng dưới là việc của data engineer.

## Cảnh 2 — Vậy data engineer làm gì?

**Linh:** Em search "data engineering là gì" mà mỗi trang nói một kiểu.

**Khoa:** Đúng vậy. Đầu năm 2022, tìm đúng cụm từ đó trên Google ra hơn 91.000 kết quả. Người thì nói đó là xây hạ tầng cho analyst. Người thì chia thành hai kiểu, một kiểu thiên về SQL, một kiểu thiên về big data. Có người nói gọn: di chuyển, thao tác và quản lý dữ liệu. Nhưng điểm chung thì giống nhau: lấy dữ liệu về, cất giữ nó, và chuẩn bị cho người khác dùng.

> [!info] Định nghĩa của sách
> **Data engineering** là phát triển, triển khai và bảo trì các hệ thống và quy trình nhận dữ liệu thô rồi tạo ra thông tin chất lượng cao, nhất quán, phục vụ các nhu cầu phía sau như phân tích và machine learning.
> **Data engineer** là người quản lý cả vòng đời đó, từ lúc lấy dữ liệu ở hệ thống nguồn cho tới lúc đưa dữ liệu tới người dùng.

Anh Khoa vẽ tiếp một dòng chảy năm chặng, bên dưới có sáu lớp "dòng ngầm":

```mermaid
flowchart LR
  G[Generation] --> S[Storage] --> I[Ingestion] --> T[Transformation] --> V[Serving]
```

Undercurrents (xuyên suốt mọi chặng): security · data management · DataOps · data architecture · orchestration · software engineering.

**Khoa:** Công nghệ thì lên xuống liên tục, nhưng năm chặng này hầu như không đổi. Nên sách không dạy một tool cụ thể, vì loại sách đó nhanh lỗi thời. Nó dạy cách nhìn cả dòng chảy dữ liệu, từ đầu tới cuối.

## Cảnh 3 — Bốn mươi năm trong một cốc cà phê

"Lịch sử của nghề này có một điệp khúc: cái cũ lại thành cái mới."

| Thời kỳ | Chuyện gì xảy ra |
| --- | --- |
| 1980s | Doanh nghiệp dựng **data warehouse** cho báo cáo và BI. IBM phát triển cơ sở dữ liệu quan hệ và SQL, Oracle phổ biến chúng. |
| 1989 | **Bill Inmon** đặt thuật ngữ *data warehouse*. Inmon và **Ralph Kimball** tạo ra hai trường phái mô hình hoá dữ liệu vẫn dùng tới nay. Cơ sở dữ liệu **MPP** mở ra thời analytics có thể mở rộng. BI engineer, ETL developer là tổ tiên của data engineer. |
| 1990s | Internet bùng nổ: AOL, Yahoo, Amazon. Hạ tầng backend đắt, nguyên khối, giấy phép nặng nề. Vendor không lường được web sẽ sinh ra nhiều dữ liệu đến thế. |
| 2003–04 | Sau khi bong bóng dot-com vỡ, Google công bố hai bài báo về **Google File System** và **MapReduce**, được sách gọi là "big bang" của công nghệ dữ liệu. Phần cứng phổ thông đã rẻ, nên dữ liệu có thể chia ra lưu và tính trên cả cụm máy. |
| 2006 | Kỹ sư Yahoo mở mã nguồn **Apache Hadoop**. Amazon tung ra EC2, S3, DynamoDB qua **AWS**, dùng bao nhiêu trả bấy nhiêu. Nghề *big data engineer* ra đời. |
| 2010s | Thời hoàng kim của Hadoop, Hive, HBase, Spark, Cassandra…, cùng sự chuyển dịch từ batch sang event streaming. Rồi hype quá đà: có công ty dựng cả cụm Hadoop chỉ để xử lý vài gigabyte. Nuôi một đội chỉ để "trông" platform tốn hàng triệu USD mỗi năm. |
| 2020s | Công cụ được **đơn giản hoá**, chạy dạng managed và ghép như LEGO (modern data stack). "Big data" không cần tên riêng nữa. Sách gọi nghề này là **data lifecycle engineer**: lo security, quản trị dữ liệu, DataOps, kiến trúc, orchestration, và quen GDPR, CCPA. |

**Linh:** Vậy "cái cũ lại thành mới" là gì ạ?

**Khoa:** Là data management. Chất lượng dữ liệu, governance… những thứ ngày xưa chỉ tập đoàn lớn mới làm. Giờ chúng quay lại, nhưng theo kiểu phi tập trung và linh hoạt, chứ không còn ra lệnh từ trên xuống. Tác giả gọi bây giờ là thời kỳ vàng của quản lý vòng đời dữ liệu.

## Cảnh 4 — Công ty mình đang ở đâu?

Linh hỏi sao công ty không có sẵn những thứ đó. Anh Khoa bảo câu trả lời nằm ở **data maturity**, tức mức độ trưởng thành dữ liệu của tổ chức. Nó không phụ thuộc tuổi đời hay doanh thu. Một startup vẫn có thể trưởng thành hơn một công ty trăm năm tuổi, nếu họ dùng dữ liệu như lợi thế cạnh tranh.

| Giai đoạn | Tình trạng | Data engineer |
| --- | --- | --- |
| 1 · Starting with data *(công ty của Linh)* | Mục tiêu mơ hồ, đội vài người, yêu cầu ad hoc | Làm đủ thứ, đôi khi kiêm data scientist |
| 2 · Scaling with data | Đã có quy trình dữ liệu chính thức; bài toán là kiến trúc mở rộng được | Bắt đầu chuyên sâu từng phần |
| 3 · Leading with data | Pipeline tự động, ai cũng tự phục vụ analytics và ML, thêm nguồn mới trơn tru | Chuyên môn hoá sâu hơn nữa |

**Khoa:** Mình đang ở giai đoạn 1. Sách khuyên *đừng* nhảy vào ML quá sớm. Nhiều đội mắc kẹt vì không có dữ liệu đủ tốt để train và không có cách deploy lặp lại được. Thắng nhờ ML ở giai đoạn này hiếm, dù không phải không có.

> [!tip] Lời khuyên cho giai đoạn 1
> - Có được sự ủng hộ của các bên chính, kể cả ban lãnh đạo.
> - Kiếm vài *quick win* để giữ đà, nhưng nhớ chúng sinh ra nợ kỹ thuật, nên phải có kế hoạch trả nợ.
> - Ra ngoài nói chuyện với mọi người, đừng làm việc trong silo.
> - Tránh tự làm những việc nặng nhọc mà ai cũng làm như nhau. Dùng giải pháp có sẵn, chỉ tự xây khi điều đó tạo lợi thế cạnh tranh.

Ở giai đoạn 2, cái bẫy là chạy theo công nghệ mới nhất chỉ vì "Silicon Valley dùng". Thứ nghẽn khi scale thường là chính đội data engineering, chứ không phải máy chủ hay ổ đĩa. Ở giai đoạn 3, cái bẫy là tự mãn: không liên tục cải tiến thì công ty sẽ tụt lại giai đoạn trước. Ngoài ra còn những dự án "sở thích" tốn kém mà không tạo ra giá trị.

## Cảnh 5 — Hộp đồ nghề

**Linh:** Data engineer có cần code nhiều không anh?

**Khoa:** Có. Giờ đã có nhiều dịch vụ managed lo phần cấp thấp, nhưng data engineer vẫn là software engineer, và phải viết được code chạy production. Người không làm được việc đó sẽ bị giới hạn rất nhiều.

| Ngôn ngữ | Vì sao cần |
| --- | --- |
| SQL | Cách phổ biến nhất để làm việc với database và data lake. Từng bị MapReduce lấn át, nay lại là "ngôn ngữ chung" của dữ liệu. |
| Python | Cầu nối giữa data engineering và data science, là "keo" dán các thành phần với nhau: pandas, Airflow, PySpark, scikit-learn… |
| Java / Scala | Nhiều dự án Apache như Spark, Hive, Druid chạy trên JVM. Thường nhanh hơn Python và mở được nhiều tính năng cấp thấp hơn. |
| bash | Viết script, thao tác hệ điều hành, xử lý file trong pipeline. Trên Windows có thể dùng PowerShell. |

"Phải rất giỏi SQL. Spark SQL, BigQuery, Snowflake đều xử lý dữ liệu khổng lồ bằng SQL. Nhưng cũng phải biết lúc nào SQL không hợp. Ví dụ tách từ, chuẩn hoá từ cho pipeline xử lý ngôn ngữ thì viết thẳng bằng Spark tốt hơn nhiều."

Về kỹ năng mềm: theo sách, data team thành hay bại hiếm khi do công nghệ, mà do giao tiếp với các bên liên quan. Data engineer cần nói chuyện được với cả người kỹ thuật lẫn không kỹ thuật, làm rõ yêu cầu, kiểm soát chi phí, và học liên tục. Muốn theo kịp một lĩnh vực đổi nhanh như vậy thì phải bám vào những nền tảng không đổi, rồi mới tới cái mới.

## Cảnh 6 — Kiểu A, kiểu B

Linh mở một tin tuyển dụng data engineer: hàng chục công nghệ, như thể tìm kỳ lân. Sách chia nghề này làm hai kiểu, và không ai phải biết hết mọi thứ.

| Kiểu | Làm gì | Gặp ở đâu |
| --- | --- | --- |
| A · Abstraction | Giữ kiến trúc đơn giản, dùng sản phẩm có sẵn và dịch vụ managed, không phát minh lại bánh xe | Mọi ngành, mọi giai đoạn trưởng thành |
| B · Build | Tự xây công cụ và hệ thống dữ liệu, tận dụng năng lực cốt lõi để tạo lợi thế | Thường ở giai đoạn 2–3, hoặc khi nhu cầu quá đặc thù |

**Khoa:** Một người có thể là cả hai. Thường công ty tuyển kiểu A trước để đặt nền, kỹ năng kiểu B học dần hoặc tuyển sau.

## Cảnh 7 — Bản đồ những người xung quanh

Data engineer giống một **trạm trung chuyển**: phía trên là những người tạo ra dữ liệu, phía dưới là những người dùng nó. Danh sách không đầy đủ, vì các vai trò mới như analytics engineer vẫn liên tục xuất hiện.

```mermaid
flowchart TB
  A[Data architect] --> DE[Data engineer]
  SE[Software engineer] --> DE
  OPS[DevOps / SRE] --> DE
  DE --> DS[Data scientist]
  DE --> DA[Data analyst]
  DE --> MLE[ML engineer]
  DE --> AIR[AI researcher]
```

- Phía trên, **software engineer** viết ứng dụng, và chính ứng dụng sinh ra log và sự kiện. Data engineer cần hỏi họ dữ liệu nhiều tới đâu, sinh ra thường xuyên thế nào, định dạng ra sao. **Data architect** vẽ bản thiết kế tổng thể. Ở công ty nhỏ, data engineer có thể kiêm vai này. **DevOps/SRE** sinh dữ liệu vận hành, và cũng có thể là người dùng phía dưới.
- Phía dưới, **data analyst** nhìn quá khứ và hiện tại bằng SQL và các dashboard Power BI, Looker, Tableau. **Data scientist** nhìn về tương lai. **ML engineer** đưa mô hình vào chạy thật, ngày càng thiên về MLOps. **AI researcher** nghiên cứu kỹ thuật ML mới.
- Lãnh đạo: CTO lo công nghệ cho các ứng dụng hướng ra ngoài, nên nhiều data engineer báo cáo lên CTO. CDO là chức danh được Capital One lập ra lần đầu năm 2002 để chịu trách nhiệm tài sản dữ liệu. Ngoài ra còn project manager điều phối sprint và product manager phụ trách các *data product*.

> [!info] Hướng vào trong hay hướng ra ngoài
> Data engineer **internal-facing** phục vụ nội bộ: dashboard, báo cáo, mô hình ML. Data engineer **external-facing** xây hệ thống dữ liệu cho người dùng bên ngoài, như app thương mại điện tử. Hệ thống đó phải chịu lượng truy vấn đồng thời lớn hơn nhiều, và bảo mật khó hơn khi dữ liệu nhiều khách hàng nằm chung một bảng (multitenant). Thực tế thường pha trộn cả hai.

## Cảnh 8 — Những thứ không đổi

Cuối tháng, Linh vẫn chưa có mô hình gợi ý nào. Nhưng cô và anh Khoa đã có một kế hoạch: liệt kê những dữ liệu cần cho dự án, kiếm một quick win nhỏ, và chọn dịch vụ có sẵn thay vì tự dựng hạ tầng.

"Tool sẽ thay hết trong vài năm tới," anh Khoa nói. "Nhưng năm chặng của vòng đời, các dòng ngầm, và những con người xung quanh thì vẫn ở đó. Cuốn sách gọi chúng là *immutables*, những thứ bất biến. Học chúng trước đi."

Chương sau, hai người sẽ đi qua từng chặng của vòng đời đó ([[de-lifecycle-stages]]).

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Doanh nghiệp muốn dùng dữ liệu để ra quyết định hoặc làm AI, nhưng dữ liệu nằm rải rác, bẩn và khó lấy. Chương 1 giải thích vai trò của người dựng "đường ống" đưa dữ liệu từ nơi sinh ra tới nơi được dùng, và vì sao phải có họ trước khi làm AI.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Data engineer | Người dựng và vận hành hệ thống đưa dữ liệu thô thành thông tin sạch, đáng tin cho người khác dùng |
| Data scientist | Người dùng dữ liệu để dự báo, gợi ý, xây mô hình (nhìn về tương lai) |
| Data analyst | Người dùng dữ liệu để hiểu tình hình kinh doanh quá khứ và hiện tại |
| Data warehouse | Kho dữ liệu tập trung phục vụ báo cáo và phân tích; thuật ngữ do Bill Inmon đặt năm 1989 |
| MPP | Nhiều bộ xử lý cùng xử lý một lượng lớn dữ liệu song song |
| ETL | Lấy dữ liệu ra (extract), biến đổi (transform), nạp vào nơi đích (load) |
| Big data · 3V | Dữ liệu cực lớn, mô tả bằng tốc độ (velocity), đa dạng (variety), khối lượng (volume) |
| Lifecycle | Năm chặng: sinh dữ liệu → lưu trữ → nạp vào → biến đổi → phục vụ |
| Undercurrents | Sáu mối quan tâm xuyên suốt mọi chặng: bảo mật, quản trị dữ liệu, DataOps, kiến trúc, điều phối, kỹ thuật phần mềm |
| Data maturity | Mức độ tổ chức dùng và tích hợp dữ liệu; ba giai đoạn: mới bắt đầu, đang mở rộng, dẫn đầu bằng dữ liệu |
| Upstream / downstream | Phía tạo ra dữ liệu / phía dùng dữ liệu |
| Multitenant | Dữ liệu của nhiều khách hàng nằm chung một hệ thống hoặc một bảng |

### Từng bước bằng lời thường

1. Làm AI cần một nền dữ liệu vững: thu thập, lưu trữ, làm sạch. Nếu thiếu nền này, người làm AI sẽ mất phần lớn thời gian đi dọn dữ liệu.
2. Data engineer là người xây và giữ cho nền đó chạy, theo năm chặng từ lúc dữ liệu sinh ra tới lúc được dùng.
3. Nghề này đi từ kho dữ liệu cho báo cáo (thập niên 1980), qua thời "big data" (2000s–2010s), tới nay khi công cụ đã đơn giản và người làm tập trung vào quản lý cả vòng đời dữ liệu.
4. Việc cần làm trước tiên phụ thuộc công ty đang ở mức trưởng thành dữ liệu nào. Công ty mới bắt đầu nên lấy vài kết quả nhanh, dùng giải pháp có sẵn, và chưa vội làm AI.
5. Data engineer cần cả kỹ năng lập trình (SQL, Python…) lẫn giao tiếp, vì thành bại của đội dữ liệu thường nằm ở con người hơn là công nghệ.
6. Họ đứng giữa người tạo dữ liệu và người dùng dữ liệu, và làm việc với cả lãnh đạo cùng các quản lý dự án, sản phẩm.

## Dựa trên
- [[data-engineering-described#Data engineering và data science]] — 70–80%, kim tự tháp Rogati, >90% (cảnh 1)
- [[data-engineering-described#Các bên liên quan downstream]] — 70–80% là con số tranh luận, phản ánh practice non nớt (cảnh 1)
- [[data-engineering-described#Data engineering được mô tả thế nào]] — 91.000 kết quả, các định nghĩa chuyên gia (cảnh 2)
- [[data-engineering-described#Định nghĩa data engineering và data engineer]] — định nghĩa của sách (cảnh 2)
- [[data-engineering-described#Data engineering lifecycle]] — 5 chặng, 6 undercurrents (cảnh 2)
- [[data-engineering-described#Bối cảnh và phạm vi cuốn sách]] — sách không dạy tool cụ thể (cảnh 2)
- [[data-engineering-described#Giai đoạn đầu (1980–2000): từ data warehousing tới web]] — 1980s, 1989, 1990s (cảnh 3)
- [[data-engineering-described#Đầu những năm 2000: data engineering hiện đại ra đời]] — GFS, MapReduce, Hadoop, AWS (cảnh 3)
- [[data-engineering-described#Những năm 2000–2010: big data engineering]] — hype, chi phí, đơn giản hoá (cảnh 3)
- [[data-engineering-described#Những năm 2020: engineering cho data lifecycle]] — data lifecycle engineer, "cái cũ lại mới" (cảnh 3)
- [[data-engineering-described#Data maturity]] và [[data-engineering-described#Ba giai đoạn data maturity]] — ba giai đoạn, lời khuyên, cạm bẫy (cảnh 4)
- [[data-engineering-described#Trách nhiệm kỹ thuật và ngôn ngữ chính]], [[data-engineering-described#Sức mạnh bất ngờ của SQL]] — ngôn ngữ, SQL (cảnh 5)
- [[data-engineering-described#Trách nhiệm business]], [[data-engineering-described#Theo kịp một lĩnh vực thay đổi nhanh]] — giao tiếp, học liên tục (cảnh 5)
- [[data-engineering-described#Type A và Type B data engineer]] — kiểu A/B (cảnh 6)
- [[data-engineering-described#Các vai trò kỹ thuật upstream]], [[data-engineering-described#Các bên liên quan downstream]] — bản đồ vai trò (cảnh 7)
- [[data-engineering-described#Data engineer và lãnh đạo business (C-suite)]], [[data-engineering-described#Project manager, product manager và các quản lý khác]] — CTO, CDO, PM (cảnh 7)
- [[data-engineering-described#Internal-facing và external-facing data engineer]] — internal/external, multitenant (cảnh 7)
- [[data-engineering-described#Kết luận chương 1]] — immutables (cảnh 8)

Phần hư cấu (nhân vật Linh, anh Khoa, công ty bán lẻ, các tình huống) chỉ để dẫn chuyện, không phải dữ kiện từ gold.

## Câu hỏi liên quan
- (chưa có)
