---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s586-s619]
updated: 2026-12-09
---

# Serving data cho analytics, ML và reverse ETL

Serving là giai đoạn cuối của data engineering lifecycle: đưa dữ liệu tới ba nhóm use case chính — analytics/BI, machine learning và reverse ETL. Chương 9 đi từ các cân nhắc chung (trust, use case và người dùng, data product, self-service, data definitions, data mesh) sang từng cách serving (file, database, streaming, federation, data sharing, semantic layer, notebook), rồi tới reverse ETL, những người data engineer làm việc cùng và vai trò của các undercurrents ở giai đoạn này.

## Ba use case của serving data   ^[fundamentals-of-data-engineering#s586]

Chương này mở đầu bằng một cột mốc: bạn đã đi tới giai đoạn cuối của data engineering lifecycle — serving dữ liệu cho các use case phía sau (Figure 9-1). Ở giai đoạn này data engineer gặp ba nhóm use case lớn.

| Use case | Nội dung |
| --- | --- |
| Analytics và BI | Chuẩn bị dữ liệu cho phân tích thống kê, report, dashboard — mảng serving lâu đời nhất, có trước cả IT và database nhưng vẫn quan trọng để stakeholder nhìn thấy quy trình kinh doanh, tổ chức, tài chính. |
| Machine learning | ML không thể có nếu thiếu dữ liệu chất lượng được chuẩn bị đúng; data engineer cùng data scientist và ML engineer thu thập, biến đổi, giao dữ liệu cho model training. |
| Reverse ETL | Gửi dữ liệu ngược về hệ thống nguồn. Ví dụ: lấy dữ liệu từ nền tảng ad tech, chạy xử lý thống kê để ra bid cost-per-click, rồi nạp ngược vào nền tảng đó. Gắn chặt với BI và ML. |

Thứ nhất là serving cho analytics và BI: bạn chuẩn bị dữ liệu để dùng trong phân tích thống kê, report và dashboard. Đây là mảng serving truyền thống nhất, có thể nói là có trước cả IT và database, nhưng vẫn quan trọng như xưa để stakeholder có cái nhìn vào các quy trình kinh doanh, tổ chức và tài chính.

Thứ hai là serving cho ứng dụng ML. ML không thể có nếu thiếu dữ liệu chất lượng cao và được chuẩn bị phù hợp. Data engineer làm việc cùng data scientist và ML engineer để thu thập, biến đổi và giao dữ liệu cần thiết cho việc train model.

Thứ ba là serving qua reverse ETL — quá trình gửi dữ liệu ngược về các data source. Ví dụ sách nêu: lấy dữ liệu từ một nền tảng ad tech, chạy một quy trình thống kê trên dữ liệu đó để xác định bid cost-per-click, rồi nạp kết quả trở lại nền tảng ad tech. Reverse ETL gắn chặt với BI và ML.

Trước khi đi vào ba cách serving này, chương dành phần đầu cho các cân nhắc chung.

## Trust: data quality, SLA và SLO   ^[fundamentals-of-data-engineering#s587-s588]

Các cân nhắc chung áp dụng cho cả ba cách serving: trust, use case và người dùng, data product, self-service hay không, data definitions và logic, data mesh. Trong đó **trust là cân nhắc gốc**.

Sách dẫn câu nói của Warren Buffett: mất 20 năm để xây một danh tiếng và 5 phút để phá nó; nếu nghĩ tới điều đó, bạn sẽ làm mọi việc khác đi. Trên hết, người dùng cuối phải tin dữ liệu họ nhận được. Kiến trúc dữ liệu và serving layer tinh vi đến đâu cũng vô nghĩa nếu người dùng không tin dữ liệu phản ánh đúng doanh nghiệp của họ.

Mất trust thường là "án tử thầm lặng" cho một dự án dữ liệu — kể cả khi dự án chỉ chính thức bị huỷ vài tháng hay vài năm sau đó. Công việc của data engineer là serve dữ liệu tốt nhất có thể, nên data product phải luôn chứa dữ liệu chất lượng cao và đáng tin. Sách nói thấy quá nhiều trường hợp team dữ liệu chỉ chăm chăm đẩy dữ liệu ra mà không hỏi stakeholder có tin nó hay không; thường thì stakeholder mất trust, và một khi trust đã mất thì lấy lại cực kỳ khó. Hệ quả tất yếu: doanh nghiệp không khai thác hết tiềm năng của dữ liệu, còn team dữ liệu mất uy tín — thậm chí có thể bị giải tán.

Cách xây trust về chất lượng:
- **Data validation**: phân tích dữ liệu để đảm bảo nó phản ánh đúng thông tin tài chính, tương tác khách hàng, doanh số.
- **Data observability**: cái nhìn liên tục về dữ liệu và các process dữ liệu.
- Kết hợp kiểm tra trực quan và xác nhận tính hợp lệ cùng stakeholder. Các process này phải áp dụng **xuyên suốt lifecycle**, không chỉ ở cuối, thì mới có kết quả tốt khi tới đích.

**Trust vào SLA/SLO**: khi người dùng đã phụ thuộc dữ liệu để làm quy trình kinh doanh, họ sẽ yêu cầu dữ liệu sẵn sàng và cập nhật đúng như cam kết của data engineer. Dữ liệu chất lượng cao mà không có mặt lúc cần ra một quyết định quan trọng thì ít giá trị. SLA/SLO cũng có thể mang dạng data contract (chương 5), chính thức hay không chính thức.

SLA có nhiều hình thức, nhưng dù hình thức nào, SLA cũng cho người dùng biết họ được kỳ vọng gì từ data product — đó là hợp đồng giữa bạn và stakeholder. SLO là phần then chốt của SLA: nó mô tả cách bạn đo hiệu năng so với điều đã cam kết.

| Khái niệm | Ý nghĩa | Ví dụ trong sách |
| --- | --- | --- |
| SLA | Hợp đồng giữa bạn và stakeholder, cho biết họ được kỳ vọng gì từ data product | "Dữ liệu luôn sẵn sàng và chất lượng cao" |
| SLO | Phần then chốt của SLA: cách đo hiệu năng so với cam kết | Pipeline tới dashboard/ML workflow uptime 99%, 95% dữ liệu không lỗi |

Cần có kỳ vọng rõ ràng và khả năng kiểm chứng mình đang vận hành trong ngưỡng SLA/SLO đã thoả thuận. Nhưng chỉ thoả thuận SLA là chưa đủ: giao tiếp liên tục là đặc tính trung tâm của một SLA tốt. Bạn đã báo trước các vấn đề có thể ảnh hưởng tới kỳ vọng SLA/SLO chưa? Quy trình khắc phục và cải tiến của bạn là gì?

Trust là tất cả: mất rất lâu để giành và rất dễ để mất.

## Use case và người dùng   ^[fundamentals-of-data-engineering#s589]

Giai đoạn serving là về "dữ liệu hành động". Nhưng thế nào là dùng dữ liệu *hiệu quả*? Trả lời câu này cần xét hai thứ: use case là gì, và người dùng là ai.

Use case của dữ liệu vượt xa việc xem report và dashboard. Dữ liệu tốt nhất khi nó dẫn tới **hành động**: một giám đốc ra quyết định chiến lược từ một report; một người dùng app giao đồ ăn trên điện thoại nhận được coupon thúc họ mua trong hai phút tới. Dữ liệu thường phục vụ nhiều hơn một use case — ví dụ vừa train model lead scoring, vừa đổ kết quả vào CRM (reverse ETL). Dữ liệu chất lượng cao, tác động lớn tự nhiên sẽ thu hút nhiều use case thú vị. Nhưng khi tìm use case, luôn hỏi: dữ liệu này sẽ kích hoạt *hành động* gì, *ai* sẽ thực hiện hành động đó, và câu hỏi tiếp theo: hành động đó có tự động hoá được không?

Nên ưu tiên use case có ROI cao nhất. Data engineer thích mải mê chi tiết kỹ thuật của hệ thống mình xây mà quên mất câu hỏi cơ bản về mục đích: kỹ sư muốn làm điều mình giỏi nhất là "engineer mọi thứ". Khi một kỹ sư nhận ra cần tập trung vào giá trị và use case, người đó trở nên giá trị và hiệu quả hơn nhiều.

Khi bắt đầu một dự án dữ liệu mới, **làm ngược (work backward)** là hữu ích. Thay vì lao vào tool, hãy bắt đầu từ use case và người dùng:
- Ai sẽ dùng dữ liệu, và họ dùng thế nào?
- Stakeholder kỳ vọng gì?
- Làm sao cộng tác với các stakeholder dữ liệu (data scientist, analyst, business user) để hiểu dữ liệu mình đang xử lý sẽ được dùng ra sao?

Luôn tiếp cận data engineering từ góc nhìn của người dùng và use case. Hiểu kỳ vọng và mục tiêu của họ thì mới dễ làm ngược lại để tạo ra data product tốt.

## Data products   ^[fundamentals-of-data-engineering#s590]

Định nghĩa (D. J. Patil): data product là sản phẩm giúp đạt mục tiêu cuối thông qua việc dùng dữ liệu.

Data product không được tạo ra trong chân không. Như nhiều quy trình tổ chức khác, làm data product là "môn thể thao đối kháng" trộn lẫn product, business và công nghệ; cần đưa stakeholder chủ chốt vào khi phát triển. Ở hầu hết công ty, data engineer cách người dùng cuối của data product vài bước; một data engineer giỏi sẽ cố hiểu đầy đủ kết quả mong đợi của những người dùng trực tiếp như data analyst, data scientist hoặc khách hàng bên ngoài công ty.

Khi tạo data product, nên nghĩ theo **jobs to be done**: người dùng "thuê" một sản phẩm cho một "việc cần làm". Nghĩa là bạn phải biết người dùng muốn gì — động cơ "thuê" sản phẩm của bạn. Lỗi kỹ thuật kinh điển là cứ xây mà không hiểu yêu cầu, nhu cầu của người dùng cuối hay product/market fit; thảm hoạ xảy ra đúng khi bạn xây data product không ai muốn dùng.

Một data product tốt có **positive feedback loop**: càng nhiều người dùng thì càng sinh ra nhiều dữ liệu hữu ích, dữ liệu đó lại được dùng để cải thiện sản phẩm. Lặp đi lặp lại.

Những điều cần nhớ khi xây data product:
- Khi ai đó dùng data product, họ hy vọng đạt được gì? Rất thường thấy data product được làm mà không hiểu rõ kết quả người dùng mong đợi.
- Data product phục vụ người dùng nội bộ hay bên ngoài (internal/external-facing, chương 2)? Biết khách hàng nội bộ hay bên ngoài sẽ thay đổi cách serve dữ liệu.
- Outcome và ROI của data product bạn đang xây là gì?

Xây data product mà người ta dùng và thích là điều quyết định. Không gì phá adoption của data product nhanh hơn một tính năng không ai cần và mất trust vào output dữ liệu. Hãy để ý tới adoption và mức dùng, và sẵn lòng điều chỉnh để làm người dùng hài lòng.

## Self-service hay không   ^[fundamentals-of-data-engineering#s591]

Người dùng sẽ tiếp cận data product của bạn thế nào? Một giám đốc kinh doanh sẽ yêu cầu team dữ liệu làm report, hay tự làm được report đó? Self-service data product — trao cho người dùng khả năng tự xây data product — là khát vọng lâu năm của người dùng dữ liệu: còn gì tốt hơn là đưa thẳng cho người dùng cuối khả năng tự tạo report, phân tích và model ML?

Thực tế hôm nay, self-service BI và data science phần lớn vẫn chỉ là **kỳ vọng**. Thỉnh thoảng có công ty làm self-service với dữ liệu thành công, nhưng hiếm. Đa số nỗ lực self-service bắt đầu với ý định tốt rồi thất bại; self-service dữ liệu khó triển khai trong thực tế. Kết cục là analyst hoặc data scientist phải gánh phần việc nặng: làm report ad hoc và bảo trì dashboard.

Vì sao self-service dữ liệu khó? Câu trả lời có nhiều sắc thái, nhưng thường xoay quanh việc hiểu người dùng cuối:
- Nếu người dùng là **executive** cần biết doanh nghiệp đang làm ăn thế nào, người đó có lẽ chỉ muốn một dashboard định sẵn với vài metric rõ ràng và hành động được. Executive sẽ bỏ qua mọi tool tự tạo view dữ liệu tuỳ biến. Nếu report làm nảy ra câu hỏi sâu hơn, họ có analyst để giao điều tra.
- Nếu người dùng là **analyst**, người đó có thể đã tự phục vụ bằng những tool mạnh hơn như SQL; self-service analytics qua một BI layer là không có ích với họ.
- Cùng logic đó với data science: trao self-service ML cho "citizen data scientist" là mục tiêu của nhiều vendor automated ML, nhưng adoption vẫn còn non trẻ vì đúng những lý do như self-service analytics.

Ở hai thái cực này, self-service data product là **sai tool cho công việc**.

Dự án self-service thành công quy về việc có **đúng đối tượng**. Xác định người dùng self-service và "job" họ muốn làm: họ muốn đạt gì khi dùng self-service thay vì hợp tác với data analyst? Một nhóm executive có nền tảng dữ liệu là đối tượng lý tưởng: họ có lẽ muốn tự slice and dice dữ liệu mà không phải "phủi bụi" kỹ năng SQL đã lâu không dùng. Những business leader sẵn lòng đầu tư thời gian học kỹ năng dữ liệu qua một chương trình đào tạo của công ty cũng có thể thu giá trị lớn từ self-service.

Cần xác định cách cung cấp dữ liệu cho nhóm này: yêu cầu thời gian của họ với dữ liệu mới là gì? Chuyện gì xảy ra khi họ (chắc chắn) muốn thêm dữ liệu hoặc đổi phạm vi yêu cầu từ self-service? Thêm dữ liệu thường sinh thêm câu hỏi, mà thêm câu hỏi lại cần thêm dữ liệu — phải lường trước nhu cầu tăng của người dùng self-service. Đồng thời phải hiểu sự cân bằng tinh tế giữa linh hoạt và guardrail, để đối tượng này tìm được giá trị và insight mà không ra kết quả sai và nhầm lẫn.

## Data definitions và data logic   ^[fundamentals-of-data-engineering#s592]

Như đã nhấn mạnh, giá trị của dữ liệu trong tổ chức cuối cùng đến từ tính đúng và đáng tin của nó. Điều quan trọng: tính đúng của dữ liệu không chỉ là tái tạo trung thực giá trị sự kiện từ hệ thống nguồn. Nó còn bao gồm **data definitions và logic** đúng, và những thứ này phải được "nung" vào dữ liệu qua mọi giai đoạn lifecycle — từ source system tới pipeline, tới BI tool và hơn nữa.

**Data definition** là ý nghĩa của dữ liệu như được hiểu trong toàn tổ chức. Ví dụ "customer" có một nghĩa chính xác trong công ty và giữa các phòng ban. Khi định nghĩa customer khác nhau, những khác biệt đó phải được tài liệu hoá và công bố cho mọi người dùng dữ liệu.

**Data logic** quy định công thức suy ra metric từ dữ liệu — ví dụ gross sales hay customer lifetime value. Data logic đúng phải mã hoá cả data definitions lẫn chi tiết của phép tính thống kê: muốn tính churn thì cần định nghĩa ai là customer; muốn tính net profit thì cần một bộ quy tắc logic xác định chi phí nào được trừ khỏi gross revenue.

Rất thường thấy data definitions và logic bị coi là hiển nhiên, được truyền miệng trong tổ chức dưới dạng **institutional knowledge**. Institutional knowledge có đời sống riêng của nó, thường với cái giá là giai thoại thay thế cho insight, quyết định và hành động dựa trên dữ liệu. Thay vào đó, khai báo chính thức definitions và logic cả trong **data catalog** lẫn trong các hệ thống của lifecycle giúp rất nhiều cho tính đúng, nhất quán và đáng tin của dữ liệu.

Definitions được serve theo nhiều cách, đôi khi tường minh nhưng phần lớn là **ngầm định**. Ngầm định nghĩa là mỗi khi bạn serve dữ liệu cho một query, một dashboard hay một ML model, dữ liệu và metric suy ra đều được trình bày nhất quán và đúng. Khi viết một câu SQL, bạn đang ngầm giả định input của query đúng — kể cả logic pipeline và definitions ở upstream. Đây là chỗ data modeling (chương 8) cực kỳ hữu ích: nó nắm bắt definitions và logic theo cách nhiều người dùng cuối hiểu và dùng được.

Với **semantic layer**, bạn gom business definitions và logic lại theo cách tái sử dụng được: "write once, use anywhere". Đây là cách tiếp cận hướng đối tượng cho metric, phép tính và logic — sẽ bàn kỹ ở mục semantic và metrics layer.

## Data mesh khi serving   ^[fundamentals-of-data-engineering#s593]

Data mesh sẽ ngày càng là một cân nhắc khi serve dữ liệu. Nó thay đổi căn bản cách dữ liệu được serve trong tổ chức: thay vì các team dữ liệu tách biệt phục vụ nội bộ, mỗi domain team đảm nhận hai mặt của serving phi tập trung, peer-to-peer.

1. Team chịu trách nhiệm serve dữ liệu **cho team khác** bằng cách chuẩn bị dữ liệu cho việc tiêu thụ. Dữ liệu phải đủ tốt để dùng trong data app, dashboard, analytics và BI tool khắp tổ chức.
2. Mỗi team có thể tự chạy dashboard và analytics **self-service**. Team tiêu thụ dữ liệu từ khắp tổ chức theo nhu cầu riêng của domain mình. Dữ liệu lấy từ team khác cũng có thể đi vào phần mềm do chính domain team thiết kế, qua embedded analytics hoặc một ML feature.

Điều này thay đổi mạnh chi tiết và cấu trúc của serving.

## Business analytics   ^[fundamentals-of-data-engineering#s594-s595]

**Analytics** là khám phá, tìm, nhận diện và làm hiện rõ những insight và pattern then chốt trong dữ liệu. Analytics có nhiều mặt; như một thực hành, nó được làm bằng phương pháp thống kê, report, BI tool và hơn thế. Với data engineer, biết các loại và kỹ thuật analytics là chìa khoá để làm việc.

Trước khi serve dữ liệu cho analytics, việc đầu tiên là xác định **end use case**: người dùng đang xem xu hướng lịch sử? Người dùng có cần được thông báo ngay và tự động khi có bất thường, ví dụ một fraud alert? Hay ai đó đang dùng một dashboard real-time trên mobile? Những ví dụ này cho thấy khác biệt giữa business analytics (thường là BI), operational analytics và embedded analytics. Mỗi loại có mục tiêu và yêu cầu serving riêng.

**Business analytics** dùng dữ liệu lịch sử và hiện tại để ra quyết định chiến lược và hành động được. Loại quyết định này thường thiên về xu hướng dài hạn, pha trộn phân tích thống kê và xu hướng với chuyên môn domain và phán đoán con người. Business analysis vừa là nghệ thuật vừa là khoa học.

Business analytics thường rơi vào vài mảng lớn — dashboard, report và ad hoc analysis. Một business analyst có thể tập trung vào một hoặc cả ba. Hiểu workflow của analyst sẽ giúp data engineer biết cách serve dữ liệu.

| Mảng | Mô tả | Tool |
| --- | --- | --- |
| Dashboard | Cho người ra quyết định thấy hiệu quả theo vài metric cốt lõi (sales, retention) qua biểu đồ, heatmap, summary statistic hoặc một con số — như bảng đồng hồ xe. C-level có dashboard tổng, cấp dưới có dashboard KPI/OKR riêng; analyst tạo, bảo trì, xử lý yêu cầu thêm/điều tra metric. | Tableau, Looker, Sisense, Power BI, Apache Superset/Preset |
| Report | Dùng dữ liệu để thúc đẩy insight và hành động | Như dashboard, thêm Excel, Python, notebook R, SQL |
| Ad hoc analysis | Đào vào một vấn đề tiềm ẩn rồi trả insight; report thường khởi đầu là ad hoc, nếu có tác động sẽ thành report/dashboard | Như trên |

**Dashboard** cho người ra quyết định thấy gọn gàng tổ chức đang hoạt động thế nào theo một nhúm metric cốt lõi, như sales và customer retention. Các metric này được trình bày dưới dạng visualization (biểu đồ, heatmap), summary statistic hoặc thậm chí một con số duy nhất — giống bảng đồng hồ xe, cho bạn một đầu đọc những thứ quan trọng khi đang lái. Một tổ chức có thể có nhiều dashboard: C-level dùng dashboard tổng, các báo cáo trực tiếp dùng dashboard với metric, KPI hoặc objective and key result (OKR) riêng. Analyst tạo và bảo trì các dashboard này; một khi business stakeholder đã tin và dựa vào dashboard, analyst thường nhận yêu cầu điều tra một metric khả nghi hoặc thêm metric mới vào dashboard. Hiện nay có thể dùng các BI platform để tạo dashboard như Tableau, Looker, Sisense, Power BI hoặc Apache Superset/Preset.

**Report** thường do stakeholder kinh doanh giao cho analyst; mục tiêu của report là dùng dữ liệu để thúc đẩy insight và hành động. Ví dụ trong sách: một analyst ở công ty bán lẻ online được yêu cầu điều tra vì sao tỷ lệ trả hàng quần chạy bộ nữ cao hơn kỳ vọng. Analyst chạy vài query SQL trên data warehouse, gom các return code khách hàng đưa làm lý do trả hàng, và phát hiện vải của quần chạy bộ kém chất lượng, thường mòn chỉ sau vài lần dùng. Các stakeholder như sản xuất và kiểm soát chất lượng được thông báo; phát hiện được tóm tắt trong một report và phân phối trong chính BI tool nơi có dashboard.

Việc analyst được giao đào vào một vấn đề tiềm ẩn rồi trả về insight chính là **ad hoc analysis**. Report thường bắt đầu như một yêu cầu ad hoc; nếu kết quả có tác động, chúng thường được đưa vào report hoặc dashboard. Công nghệ dùng cho report và ad hoc analysis tương tự dashboard nhưng có thể gồm Excel, Python, notebook R, query SQL và hơn nữa.

Analyst giỏi liên tục làm việc với business và lặn vào dữ liệu để trả lời câu hỏi, khám phá xu hướng và insight ẩn, phản trực giác. Họ cũng làm việc với data engineer để phản hồi về chất lượng dữ liệu, vấn đề độ tin cậy và yêu cầu dataset mới. Data engineer chịu trách nhiệm tiếp nhận phản hồi đó và cung cấp dataset mới cho analyst.

Tiếp ví dụ quần chạy bộ: sau khi báo cáo phát hiện, analyst biết sản xuất có thể cung cấp nhiều chi tiết supply chain về nguyên liệu dùng cho quần. Data engineer nhận một dự án ingest dữ liệu này vào data warehouse. Khi dữ liệu supply chain đã có, analyst nối serial number của từng sản phẩm may mặc với nhà cung cấp vải của món đó. Họ phát hiện phần lớn lỗi gắn với một trong ba nhà cung cấp, và nhà máy ngừng dùng vải của nhà cung cấp này.

Về cách serve, dữ liệu cho business analytics thường được serve **theo batch** từ data warehouse hoặc data lake. Tần suất khác nhau rất nhiều giữa các công ty, phòng ban, thậm chí giữa các team dữ liệu trong cùng công ty: dữ liệu mới có thể có mỗi giây, mỗi phút, mỗi 30 phút, mỗi ngày hoặc mỗi tuần. Tần suất batch có thể khác nhau vì nhiều lý do. Điều quan trọng cần nhớ: kỹ sư làm bài toán analytics nên xét nhiều ứng dụng tiềm năng của dữ liệu — hiện tại và tương lai. Việc trộn nhiều tần suất cập nhật để phục vụ use case là chuyện thường, nhưng **tần suất ingest đặt trần cho tần suất downstream**. Nếu có ứng dụng streaming cho dữ liệu đó thì nó nên được ingest dạng stream, kể cả khi một số bước xử lý và serving phía sau chạy batch.

Tất nhiên data engineer phải xử lý nhiều cân nhắc kỹ thuật backend khi serve business analytics. Có BI tool lưu dữ liệu ở một storage layer nội bộ; tool khác chạy query thẳng trên data lake hoặc data warehouse của bạn — điều này có lợi vì bạn tận dụng được toàn bộ sức mạnh của OLAP database. Mặt trái, như các chương trước đã nói, là chi phí, access control và latency.

## Operational analytics và sự hội tụ với business analytics   ^[fundamentals-of-data-engineering#s596-s597]

Nếu business analytics dùng dữ liệu để khám phá actionable insight thì operational analytics dùng dữ liệu để có **hành động tức thì**:

*Operational analytics so với business analytics = hành động tức thì so với actionable insight.*

Khác biệt lớn giữa hai loại là **thời gian**. Dữ liệu dùng trong business analytics nhìn câu hỏi với tầm dài hơn; cập nhật từng giây là "nice to know" nhưng không ảnh hưởng vật chất tới chất lượng hay kết quả. Operational analytics ngược lại: cập nhật real-time có thể tạo tác động khi xử lý một vấn đề ngay lúc nó xảy ra.

Ví dụ về operational analytics là **giám sát ứng dụng real-time**. Nhiều team software engineering muốn biết ứng dụng đang chạy thế nào và muốn được thông báo ngay khi có sự cố. Team có thể có dashboard (Figure 9-2) hiển thị các metric quan trọng như requests mỗi giây, database I/O hay bất cứ metric nào quan trọng. Một số điều kiện có thể kích hoạt sự kiện scaling, thêm năng lực khi server quá tải. Nếu vượt một số ngưỡng, hệ thống giám sát cũng có thể gửi cảnh báo qua tin nhắn, group chat và email.

Ranh giới giữa business và operational analytics đã bắt đầu mờ. Khi streaming và dữ liệu low-latency trở nên phổ biến, việc áp cách làm operational cho bài toán business analytics là lẽ tự nhiên: ngoài giám sát hiệu năng website ngày Black Friday, một nhà bán lẻ online còn có thể phân tích và trình bày sales, doanh thu và tác động của chiến dịch quảng cáo theo thời gian thực.

Kiến trúc dữ liệu sẽ thay đổi để phù hợp với thế giới nơi dữ liệu "red hot" và dữ liệu "warm" cùng nằm một chỗ. Câu hỏi trung tâm luôn phải hỏi mình và stakeholder: nếu có streaming data thì sẽ làm gì với nó? Cần hành động gì? Hành động đúng tạo tác động và giá trị. Dữ liệu real-time mà không có hành động là "một sự xao nhãng không ngừng".

Về dài hạn, sách dự đoán streaming sẽ thay batch. Data product trong 10 năm tới nhiều khả năng sẽ streaming-first, với khả năng hoà trộn mượt dữ liệu lịch sử; sau khi thu real-time, dữ liệu vẫn có thể được tiêu thụ và xử lý theo batch khi cần.

Quay lại ví dụ quần chạy bộ: dùng analytics phát hiện vải kém trong supply chain là một thành công lớn, business leader và data engineer muốn tìm thêm cơ hội dùng dữ liệu để cải thiện chất lượng sản phẩm. Data engineer đề xuất triển khai real-time analytics ở nhà máy. Nhà máy đã dùng nhiều loại máy có khả năng stream dữ liệu real-time, và có camera quay video trên dây chuyền sản xuất. Hiện tại kỹ thuật viên xem footage theo thời gian thực, tìm sản phẩm lỗi và báo cho người vận hành dây chuyền khi thấy tỷ lệ "snag" cao.

Data engineer nhận ra có thể dùng một tool machine vision trên cloud có sẵn để tự động phát hiện lỗi real-time. Dữ liệu lỗi được gắn với serial number của từng sản phẩm và được stream. Từ đó, một quy trình real-time analytics có thể nối sản phẩm lỗi với các sự kiện streaming từ những máy phía trước trên dây chuyền lắp ráp.

Bằng cách này, analyst ở xưởng phát hiện chất lượng vải thô thay đổi đáng kể theo từng thùng. Khi hệ thống giám sát cho thấy tỷ lệ lỗi snag cao, công nhân có thể loại thùng lỗi và tính lại tiền cho nhà cung cấp. Thấy thành công của dự án cải thiện chất lượng này, nhà cung cấp quyết định áp dụng quy trình kiểm soát chất lượng tương tự; data engineer bên nhà bán lẻ làm việc với nhà cung cấp để triển khai real-time data analytics của họ, cải thiện mạnh chất lượng vải thô.

## Embedded analytics   ^[fundamentals-of-data-engineering#s598]

Trong khi business và operational analytics hướng nội bộ, một xu hướng gần đây là analytics hướng ra ngoài, hay **embedded analytics**. Với quá nhiều dữ liệu đang vận hành ứng dụng, các công ty ngày càng cung cấp analytics cho người dùng cuối. Những thứ này thường được gọi là **data application**, thường có dashboard analytics nhúng ngay trong ứng dụng. Còn gọi là **embedded analytics**, các dashboard hướng người dùng cuối này cho người dùng những metric then chốt về mối quan hệ của họ với ứng dụng.

Một thermostat thông minh có app mobile hiển thị nhiệt độ real-time và metric tiêu thụ điện cập nhật, cho phép người dùng lập lịch sưởi/làm mát tiết kiệm năng lượng hơn. Một ví dụ khác: nền tảng e-commerce bên thứ ba cung cấp cho seller dashboard real-time về sales, tồn kho và trả hàng; seller có thể dùng thông tin này để tung ưu đãi cho khách gần như tức thì. Ở cả hai trường hợp, ứng dụng cho người dùng ra quyết định real-time (thủ công hoặc tự động) dựa trên dữ liệu.

Bức tranh embedded analytics đang "lăn tuyết", và sách dự đoán loại data application này sẽ ngày càng phổ biến trong vài năm tới. Là data engineer, bạn có lẽ không tạo frontend của embedded analytics — application developer làm việc đó. Nhưng vì bạn chịu trách nhiệm các database phục vụ embedded analytics, bạn cần hiểu yêu cầu về tốc độ và latency của nó.

Hiệu năng cho embedded analytics gồm ba vấn đề:

| Vấn đề | Ý nghĩa |
| --- | --- |
| Data latency thấp | Người dùng app kém chịu batch thưa hơn analyst nội bộ; vd. người dùng SaaS tuyển dụng muốn thấy thống kê đổi ngay khi upload CV |
| Query performance | Đổi tham số dashboard là muốn thấy kết quả trong vài giây |
| Concurrency cao | Query rate cực cao trên nhiều dashboard, nhiều khách hàng |

Thứ nhất, người dùng app không dễ chịu với batch thưa như analyst trong công ty: người dùng một nền tảng SaaS tuyển dụng có thể kỳ vọng thấy thống kê của họ đổi ngay khi vừa upload CV mới. Họ muốn **data latency** thấp. Thứ hai, người dùng data app kỳ vọng **query performance** nhanh: khi chỉnh tham số trong dashboard analytics, họ muốn kết quả làm mới hiện ra trong vài giây. Thứ ba, data app thường phải chịu query rate cực cao trên nhiều dashboard và nhiều khách hàng; **concurrency** cao là then chốt.

Google và những đơn vị đi đầu trong mảng data app từng phát triển công nghệ "exotic" để đối phó. Với startup mới, mặc định là dùng database giao dịch thông thường cho data application; khi cơ sở khách hàng mở rộng, họ vượt qua kiến trúc ban đầu. Họ có thể tiếp cận thế hệ database mới kết hợp hiệu năng cao — query nhanh, concurrency cao, cập nhật gần real-time — với tương đối dễ dùng (ví dụ analytics dựa trên SQL).

## Machine learning: vai trò data engineer   ^[fundamentals-of-data-engineering#s599]

Mảng serving lớn thứ hai là machine learning. ML ngày càng phổ biến nên sách giả định bạn ít nhất đã quen khái niệm. Với sự trỗi dậy của ML engineering (gần như một vũ trụ song song với data engineering), bạn có thể tự hỏi data engineer nằm ở đâu trong bức tranh.

Phải thừa nhận ranh giới giữa ML, data science, data engineering và ML engineering ngày càng mờ, và ranh giới đó khác nhau rất nhiều giữa các tổ chức. Ở một số nơi, ML engineer tiếp quản xử lý dữ liệu cho ứng dụng ML ngay sau khi thu thập, hoặc thậm chí lập một tổ chức dữ liệu hoàn toàn tách biệt và song song, xử lý cả lifecycle cho mọi ứng dụng ML. Ở nơi khác, data engineer xử lý toàn bộ việc xử lý dữ liệu rồi bàn giao cho ML engineer train model. Data engineer thậm chí có thể đảm nhận một số việc rất đặc thù ML, như **featurization** dữ liệu.

Quay lại ví dụ kiểm soát chất lượng quần chạy bộ của nhà bán lẻ online: giả sử streaming đã được triển khai ở nhà máy làm vải thô cho quần. Data scientist phát hiện chất lượng vải sản xuất phụ thuộc vào đặc tính của polyester thô đầu vào, nhiệt độ, độ ẩm và nhiều tham số có thể chỉnh của khung dệt. Data scientist xây một model cơ bản để tối ưu tham số khung dệt. ML engineer tự động hoá việc train model và lập quy trình tự động chỉnh khung dệt theo tham số đầu vào. Data và ML engineer cùng thiết kế một featurization pipeline; data engineer triển khai và bảo trì pipeline đó.

## Kiến thức ML data engineer nên biết   ^[fundamentals-of-data-engineering#s600]

Trước khi bàn serving cho ML, câu hỏi tự nhiên là data engineer cần biết bao nhiêu về ML. ML là chủ đề cực rộng và sách không định dạy bạn cả lĩnh vực; có vô số sách và khoá học để học ML.

Dù không cần hiểu sâu ML, biết cơ bản về cách classical ML hoạt động và nền tảng của deep learning giúp ích rất nhiều, và giúp bạn làm việc cùng data scientist khi xây data product. Những mảng sách cho là data engineer nên quen:
- Khác biệt giữa supervised, unsupervised và semisupervised learning.
- Khác biệt giữa kỹ thuật classification và regression.
- Các kỹ thuật xử lý dữ liệu time-series, gồm phân tích và dự báo time-series.
- Khi nào dùng kỹ thuật "cổ điển" (logistic regression, tree-based learning, support vector machine) thay vì deep learning. Sách nói liên tục thấy data scientist nhảy ngay vào deep learning khi nó là thừa; kiến thức ML cơ bản giúp data engineer nhận ra một kỹ thuật có phù hợp không và quy mô dữ liệu mình cần cung cấp.
- Khi nào dùng automated machine learning (AutoML) thay vì tự xây model, và đánh đổi của mỗi cách về dữ liệu được dùng.
- Các kỹ thuật data wrangling cho dữ liệu có cấu trúc và phi cấu trúc.
- Mọi dữ liệu dùng cho ML đều được chuyển thành số. Nếu serve dữ liệu structured hoặc semistructured, hãy đảm bảo dữ liệu chuyển đổi được đúng trong quá trình feature engineering.
- Cách encode categorical data và embeddings cho các loại dữ liệu khác nhau.
- Khác biệt giữa batch và online learning; cách nào phù hợp với use case của bạn.
- Lifecycle data engineering giao với lifecycle ML ở công ty bạn ở đâu; bạn có chịu trách nhiệm giao tiếp với hay hỗ trợ các công nghệ ML như feature store hay ML observability không.
- Biết khi nào nên train local, trên cluster hay ở edge; khi nào dùng GPU thay vì CPU. Loại phần cứng phần lớn phụ thuộc loại bài toán ML, kỹ thuật dùng và kích thước dataset.
- Khác biệt giữa ứng dụng của batch và streaming data khi train model: dữ liệu batch thường hợp với offline model training, còn streaming data hợp với online training.
- Data cascades là gì và ảnh hưởng thế nào tới ML model.
- Kết quả trả về real-time hay batch. Ví dụ model chuyển giọng nói thành văn bản dạng batch có thể xử lý mẫu giọng nói và trả text sau một lần gọi API; model gợi ý sản phẩm có thể phải chạy real-time khi khách tương tác với site bán lẻ online.
- Dùng structured hay unstructured data: có thể cluster dữ liệu khách hàng dạng bảng (structured) hoặc nhận dạng ảnh (unstructured) bằng neural net.

ML là chủ đề *rộng lớn* và sách này không dạy những chủ đề đó, kể cả ở mức khái quát. Nếu muốn học thêm ML, sách gợi ý đọc *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* của Aurélien Géron (O'Reilly); ngoài ra có vô số khoá học và sách ML khác trên mạng. Vì sách và khoá học trực tuyến thay đổi rất nhanh, hãy tự tìm hiểu cái gì hợp với mình.

## File exchange   ^[fundamentals-of-data-engineering#s601-s602]

Cũng như với analytics, data engineer cung cấp cho data scientist và ML engineer dữ liệu họ cần để làm việc. Sách xếp serving cho ML cạnh analytics vì pipeline và process cực kỳ giống nhau. Có nhiều cách serve dữ liệu cho analytics và ML; những cách phổ biến gồm file, database, query engine và data sharing.

File exchange có mặt khắp nơi trong serving dữ liệu: ta xử lý dữ liệu và sinh ra file để chuyển cho người tiêu thụ dữ liệu. Một file có thể dùng cho nhiều mục đích:
- Data scientist tải một file text (unstructured) chứa tin nhắn khách hàng để phân tích sentiment của phàn nàn.
- Một business unit nhận dữ liệu hoá đơn từ công ty đối tác dưới dạng tập CSV (structured), và analyst phải làm một số phân tích thống kê trên các file đó.
- Một data vendor cung cấp cho nhà bán lẻ online ảnh sản phẩm trên site của đối thủ (unstructured) để phân loại tự động bằng computer vision.

Cách bạn serve file phụ thuộc vào nhiều yếu tố:
- Use case — business analytics, operational analytics, embedded analytics.
- Quy trình xử lý dữ liệu của người tiêu thụ dữ liệu.
- Kích thước và số lượng từng file trong storage.
- Ai đang truy cập file này.
- Loại dữ liệu — structured, semistructured hay unstructured.

Gạch đầu dòng thứ hai là một trong những cân nhắc chính: thường phải serve dữ liệu qua file thay vì data sharing vì người tiêu thụ không dùng được một nền tảng sharing.

File đơn giản nhất để serve là kiểu email một file Excel. Đây vẫn là workflow phổ biến, kể cả trong thời đại file có thể cộng tác. Vấn đề của email file là mỗi người nhận có phiên bản của riêng mình; nếu một người nhận sửa file, sửa đổi đó chỉ thuộc file của người đó, và sự lệch nhau giữa các file là không tránh khỏi. Và nếu bạn không muốn người nhận có file nữa thì sao? File đã gửi email thì gần như không có cách thu hồi. Nếu cần một phiên bản file nhất quán, sách gợi ý dùng nền tảng cộng tác như Microsoft 365 hoặc Google Docs.

Tất nhiên serving file đơn lẻ khó scale, và nhu cầu của bạn sẽ vượt qua cloud file storage đơn giản. Bạn thường sẽ lớn lên thành một object storage bucket nếu có vài file lớn, hoặc một data lake nếu có nguồn file đều đặn. Object storage chứa được mọi loại blob, và đặc biệt hữu ích với file semistructured hoặc unstructured.

Sách lưu ý: trao đổi file qua object storage (data lake) thường được xếp vào "data sharing" hơn là file exchange, vì quá trình này scale và trơn tru hơn nhiều so với trao đổi file ad hoc.

## Serving từ database   ^[fundamentals-of-data-engineering#s603]

Database là một layer then chốt khi serve dữ liệu cho analytics và ML. Trong mục này sách ngầm tập trung vào serve dữ liệu từ **OLAP database** (data warehouse, data lake). Chương trước đã bàn query database; serving dữ liệu nghĩa là query database rồi tiêu thụ kết quả cho một use case. Analyst hoặc data scientist có thể query database bằng SQL editor rồi export kết quả ra file CSV cho ứng dụng downstream tiêu thụ, hoặc phân tích kết quả trong một notebook.

Serve dữ liệu từ database mang nhiều lợi ích: database áp đặt trật tự và cấu trúc cho dữ liệu qua schema; database cung cấp phân quyền chi tiết ở mức table, column và row, cho phép DBA tạo các access policy phức tạp cho từng role; và database có hiệu năng serving cao cho query lớn, tính toán nặng và concurrency cao.

Hệ thống BI thường chia sẻ khối lượng xử lý dữ liệu với database nguồn, nhưng ranh giới giữa xử lý ở hai hệ thống thay đổi. Ví dụ:
- **Tableau**: server chạy một query ban đầu để kéo dữ liệu từ database và lưu cục bộ; việc slice and dice OLAP/BI cơ bản (lọc và tổng hợp tương tác) chạy trực tiếp trên server từ bản dữ liệu local.
- **Looker** (và BI hiện đại tương tự) dựa trên mô hình tính toán **query pushdown**: Looker mã hoá logic xử lý dữ liệu trong một ngôn ngữ chuyên dụng (LookML), kết hợp với input động của người dùng để sinh query SQL, chạy trên database nguồn rồi hiển thị output.
- Cả Tableau và Looker đều có nhiều tuỳ chọn cấu hình cache kết quả để giảm tải xử lý cho các query chạy thường xuyên.

Data scientist có thể kết nối tới database, trích dữ liệu, làm feature engineering và selection; dataset đã chuyển đổi này được đưa vào model ML, model offline được train và cho ra kết quả dự đoán.

Data engineer khá thường được giao quản lý serving layer từ database, gồm quản lý hiệu năng và chi phí. Với database tách compute và storage, đây là bài toán tối ưu tinh tế hơn thời hạ tầng on-premises cố định. Ví dụ nay có thể dựng một Spark cluster hoặc Snowflake warehouse mới cho từng workload analytics hoặc ML. Khuyến nghị chung là ít nhất tách cluster theo use case lớn, như ETL và serving cho analytics/data science. Nhiều team dữ liệu chọn chia mịn hơn, gán một warehouse cho mỗi mảng lớn; điều này cho phép các team khác nhau tự lập ngân sách chi phí query dưới sự giám sát của team data engineering.

Cũng nhớ lại ba cân nhắc hiệu năng đã nói ở mục embedded analytics: data latency, query performance và concurrency. Một hệ thống ingest trực tiếp từ stream có thể giảm data latency; nhiều kiến trúc database dựa vào SSD hoặc memory cache để tăng query performance và concurrency cho những use case khó của embedded analytics.

Ngày càng nhiều data platform như Snowflake và Databricks cho analyst và data scientist vận hành trong một môi trường duy nhất, cung cấp SQL editor và notebook data science dưới cùng một mái. Vì compute và storage tách nhau, analyst và data scientist có thể tiêu thụ dữ liệu nền theo nhiều cách mà không ảnh hưởng lẫn nhau — cho throughput cao và giao data product nhanh hơn cho stakeholder.

## Streaming systems và query federation   ^[fundamentals-of-data-engineering#s604-s605]

**Streaming analytics** ngày càng quan trọng trong mảng serving. Ở mức cao, cần hiểu kiểu serving này có thể dùng **emitted metrics**, khác với query truyền thống.

Sách cũng thấy **operational analytics database** đóng vai trò ngày càng lớn ở mảng này. Các database này cho query chạy trên một dải lớn dữ liệu lịch sử, bao gồm cả dữ liệu hiện tại tới từng giây — về cơ bản chúng kết hợp các mặt của OLAP database với hệ thống stream processing. Bạn sẽ ngày càng làm việc với streaming system để serve dữ liệu cho analytics và ML, nên hãy quen với mô hình này. Hướng phát triển của nó là **live data stack** ở chương 11.

**Query federation** kéo dữ liệu từ nhiều nguồn như data lake, RDBMS và data warehouse. Federation ngày càng phổ biến khi các distributed query virtualization engine được công nhận là cách serve query mà không phải khổ sở tập trung dữ liệu vào một hệ OLAP. Hiện có lựa chọn open source như Trino và Presto, và managed service như Starburst; một số sản phẩm tự mô tả là cách hiện thực **data mesh** — thời gian sẽ trả lời.

Khi serve dữ liệu cho federated query, cần biết người dùng cuối có thể đang query nhiều hệ thống — OLTP, OLAP, API, filesystem… (Figure 9-3). Thay vì serve từ một hệ thống, bạn serve từ nhiều hệ thống, mỗi hệ có usage pattern, quirk và sắc thái riêng; điều này đặt ra thách thức cho serving. Nếu federated query chạm vào hệ thống production đang chạy, phải đảm bảo query không ngốn tài nguyên quá mức ở nguồn.

Theo kinh nghiệm của sách, federated query phù hợp nhất khi bạn muốn linh hoạt trong phân tích dữ liệu hoặc khi dữ liệu nguồn cần được kiểm soát chặt. Federation cho phép query ad hoc để phân tích khám phá, trộn dữ liệu từ nhiều hệ thống mà không phải dựng pipeline hay ETL phức tạp; từ đó bạn xác định được hiệu năng federated query có đủ cho nhu cầu lâu dài hay cần ingest một phần/toàn bộ nguồn và tập trung dữ liệu về một OLAP database hoặc data lake.

Federated query cũng cung cấp quyền truy cập **read-only** tới hệ thống nguồn — rất tốt khi bạn không muốn serve file, quyền truy cập database hay data dump. Người dùng cuối chỉ đọc đúng phiên bản dữ liệu họ được phép, không hơn. Query federation là lựa chọn đáng xem xét cho những tình huống access và compliance là then chốt.

## Data sharing   ^[fundamentals-of-data-engineering#s606]

Chương 5 có phần thảo luận sâu về data sharing. Mọi trao đổi dữ liệu giữa các tổ chức, hoặc giữa các đơn vị trong một tổ chức lớn, đều có thể xem là data sharing; nhưng ở đây sách nói cụ thể về chia sẻ qua hệ thống storage đa tenant quy mô lớn trong môi trường cloud. Data sharing nhìn chung biến việc serve dữ liệu thành bài toán **security và access control**.

Các query thực tế giờ do người tiêu thụ dữ liệu (analyst, data scientist) xử lý thay vì kỹ sư cung cấp dữ liệu. Dù là serve dữ liệu trong một data mesh nội bộ, cung cấp dữ liệu công khai, hay serve cho doanh nghiệp đối tác, data sharing là một mô hình serving hấp dẫn. Data sharing ngày càng là tính năng lõi của các data platform lớn như Snowflake, Redshift và BigQuery, cho phép công ty chia sẻ dữ liệu an toàn với nhau.

## Semantic layer và metrics layer   ^[fundamentals-of-data-engineering#s607]

Khi nghĩ về serving, data engineer thường bị hút về công nghệ xử lý và lưu trữ — dùng Spark hay cloud data warehouse? Dữ liệu nằm trong object storage hay cache trên một cụm SSD? Nhưng engine xử lý mạnh, trả query nhanh trên dataset khổng lồ, không tự động tạo ra business analytics chất lượng. Khi bị nạp dữ liệu kém hoặc query kém, engine mạnh trả kết quả sai rất nhanh.

**Data quality** tập trung vào đặc tính của bản thân dữ liệu và các kỹ thuật lọc hay cải thiện dữ liệu kém. **Query quality** lại là câu hỏi xây một query với logic phù hợp để trả lời đúng câu hỏi kinh doanh. Viết query ETL và report chất lượng cao là công việc tốn thời gian, tỉ mỉ; nhiều tool có thể giúp tự động hoá quá trình này, đồng thời tạo điều kiện cho tính nhất quán, bảo trì và cải tiến liên tục.

Về cơ bản, **metrics layer** là một tool duy trì và tính business logic. **Semantic layer** gần như tương đương về khái niệm, và **headless BI** là một thuật ngữ liên quan chặt. Layer này có thể nằm trong BI tool hoặc trong phần mềm sinh query transform. Hai ví dụ cụ thể là Looker và Data Build Tool (dbt).

| Tool | Cách hoạt động |
| --- | --- |
| Looker (LookML) | Định nghĩa business logic ảo; report/dashboard trỏ tới LookML để tính metric; metric chuẩn tham chiếu ở nhiều query, giải quyết lặp và thiếu nhất quán của script ETL; sinh SQL pushdown xuống DB; kết quả lưu ở Looker server hoặc trong DB nếu lớn. Tập trung vào serving query và reporting. |
| dbt | Định nghĩa luồng SQL phức tạp gồm nhiều query và định nghĩa metric chuẩn; chỉ chạy ở transform layer (có thể đẩy query vào view tính lúc query); là công cụ orchestration pipeline mạnh cho analytics engineer. |

LookML của Looker cho phép người dùng định nghĩa business logic ảo, phức tạp. Report và dashboard trỏ tới LookML cụ thể để tính metric. Looker cho phép định nghĩa metric chuẩn và tham chiếu chúng ở nhiều query downstream — nhằm giải bài toán truyền thống về lặp lại và thiếu nhất quán trong script ETL. Looker dùng LookML để sinh query SQL, đẩy xuống database; kết quả có thể được lưu bền trong Looker server, hoặc trong chính database với result set lớn.

dbt cho phép người dùng định nghĩa luồng dữ liệu SQL phức tạp gồm nhiều query và định nghĩa chuẩn của business metric, rất giống Looker. Khác Looker, dbt chạy hoàn toàn ở transform layer, dù việc này có thể gồm đẩy query vào các view được tính lúc query. Nếu Looker tập trung vào serving query và reporting thì dbt có thể đóng vai một công cụ orchestration data pipeline mạnh cho analytics engineer.

Sách tin rằng metrics layer sẽ ngày càng phổ biến khi được dùng rộng hơn và có thêm nhiều bên tham gia, đồng thời dịch chuyển lên phía application. Metrics layer giúp giải một câu hỏi trung tâm của analytics đã ám ảnh các tổ chức từ khi người ta phân tích dữ liệu: "Những con số này có đúng không?". Có nhiều bên mới tham gia mảng này bên cạnh những cái tên đã nêu.

## Serving data trong notebook và credential handling   ^[fundamentals-of-data-engineering#s608-s609]

Data scientist thường dùng notebook trong công việc hằng ngày: khám phá dữ liệu, engineer feature hay train model đều có thể dùng notebook. Ở thời điểm viết sách, nền tảng notebook phổ biến nhất là **Jupyter Notebook**, cùng thế hệ sau là **JupyterLab**. Jupyter là open source và có thể chạy local trên laptop, trên server hoặc qua nhiều dịch vụ cloud-managed. *Jupyter* là viết tắt của *Julia, Python và R* — hai ngôn ngữ sau phổ biến cho ứng dụng data science, nhất là notebook. Dù dùng ngôn ngữ nào, việc đầu tiên cần xét là dữ liệu được truy cập từ notebook thế nào.

Data scientist sẽ kết nối lập trình tới một data source như API, database, data warehouse hay data lake (Figure 9-4). Trong notebook, mọi kết nối được tạo bằng thư viện có sẵn hoặc import để tải file theo filepath, gọi một API endpoint, hoặc tạo kết nối ODBC tới database. Một kết nối từ xa có thể cần credential và privilege đúng để thiết lập. Sau khi kết nối, người dùng có thể cần quyền đúng tới table (và row/column) hoặc file trong object storage. Data engineer thường hỗ trợ data scientist tìm đúng dữ liệu rồi đảm bảo họ có quyền truy cập đúng row và column cần dùng.

Một workflow cực kỳ phổ biến của data scientist: chạy notebook local và load dữ liệu vào pandas dataframe. **Pandas** là thư viện Python phổ biến dùng cho thao tác và phân tích dữ liệu, thường được dùng để load dữ liệu (ví dụ một file CSV) vào Jupyter notebook. Khi pandas load một dataset, nó lưu dataset đó **trong bộ nhớ**.

**Credential handling**: credential bị xử lý sai trong notebook và code data science là rủi ro bảo mật lớn; sách nói liên tục thấy credential bị xử lý sai trong mảng này. Chuyện thường gặp là nhúng credential thẳng vào code, rồi chúng lọt vào repo version control; credential cũng thường được gửi qua tin nhắn và email.

Sách khuyến khích data engineer audit thực hành bảo mật của data science và cộng tác cải thiện. Data scientist rất sẵn lòng với những cuộc trao đổi này nếu được đưa phương án thay thế. Data engineer nên đặt chuẩn xử lý credential: credential **không bao giờ** được nhúng trong code; lý tưởng là data scientist dùng credential manager hoặc CLI tool để quản lý truy cập.

Chuyện gì xảy ra khi dataset vượt quá bộ nhớ còn trống của máy local? Điều này chắc chắn xảy ra vì laptop và workstation có bộ nhớ hữu hạn: nó làm dự án data science dừng ngay tại chỗ. Đó là lúc phải tính các lựa chọn scale hơn:
1. Chuyển sang notebook trên cloud, nơi storage và bộ nhớ nền có thể scale linh hoạt.
2. Vượt qua lựa chọn đó thì xem hệ thực thi phân tán; các lựa chọn Python phổ biến gồm Dask, Ray và Spark.
3. Nếu muốn một offering cloud-managed đầy đủ, cân nhắc dựng workflow data science bằng Amazon SageMaker, Google Cloud Vertex AI hoặc Microsoft Azure Machine Learning.
4. Cuối cùng, các lựa chọn workflow ML end-to-end open source như Kubeflow và MLflow giúp dễ scale workload ML trên Kubernetes và Spark.

Mục tiêu là đưa data scientist ra khỏi laptop để tận dụng sức mạnh và khả năng scale của cloud. Data engineer và ML engineer đóng vai trò then chốt trong việc thúc đẩy chuyển sang hạ tầng cloud scale được; phân chia công việc chính xác phụ thuộc nhiều vào chi tiết tổ chức của bạn. Họ nên dẫn dắt việc dựng hạ tầng cloud, giám sát quản lý môi trường và đào tạo data scientist dùng tool trên cloud.

Môi trường cloud đòi hỏi công việc vận hành đáng kể: quản lý phiên bản và cập nhật, kiểm soát truy cập và duy trì SLA. Như với công việc vận hành khác, "data science ops" làm tốt có thể mang lại lợi ích lớn.

Notebook thậm chí có thể trở thành một phần của production data science; notebook được triển khai rộng rãi ở Netflix. Đây là cách tiếp cận thú vị với ưu và nhược điểm: notebook đưa vào production cho data scientist đưa việc của mình lên production nhanh hơn nhiều, nhưng chúng vốn là một dạng production kém chuẩn. Phương án khác là để ML và data engineer chuyển đổi notebook cho production — gánh nặng lớn cho các team này. Một cách hybrid có thể là lý tưởng: notebook dùng cho production "nhẹ", còn quy trình productionize đầy đủ cho các dự án giá trị cao.

## Reverse ETL   ^[fundamentals-of-data-engineering#s610]

Ngày nay **reverse ETL** là một buzzword mô tả việc serve dữ liệu bằng cách nạp nó từ OLAP database ngược về một hệ thống nguồn. Dù vậy, bất kỳ data engineer nào đã làm nghề vài năm cũng từng làm một biến thể của reverse ETL. Reverse ETL tăng độ phổ biến vào cuối những năm 2010/đầu những năm 2020 và ngày càng được công nhận là trách nhiệm chính thức của data engineering.

Ví dụ: một data engineer kéo dữ liệu customer và order từ CRM, lưu vào data warehouse. Dữ liệu này được dùng để train một model lead scoring, kết quả trả về data warehouse. Team sales của công ty muốn truy cập các lead đã chấm điểm để cố tạo thêm doanh số. Có vài lựa chọn để đưa kết quả model lead scoring tới tay team sales: đặt kết quả vào một dashboard cho họ xem, hoặc email kết quả dưới dạng file Excel.

Vấn đề của các cách này là chúng không gắn với CRM — nơi nhân viên sales làm việc. Vậy tại sao không đưa lead đã chấm điểm trở lại CRM? Như đã nói, data product thành công giảm ma sát với người dùng cuối; ở đây người dùng cuối là team sales. Dùng reverse ETL và nạp lead đã chấm điểm trở lại CRM là cách dễ nhất và tốt nhất cho data product này. Reverse ETL lấy dữ liệu đã xử lý ở phía output của data engineering lifecycle và nạp ngược về hệ thống nguồn (Figure 9-5).

Thay vì reverse ETL, hai tác giả nửa đùa gọi nó là **bidirectional load and transform (BLT)**, vì thuật ngữ *reverse ETL* không mô tả chính xác điều đang diễn ra. Dù vậy, thuật ngữ đã bám vào trí tưởng tượng đại chúng và báo chí nên sách dùng xuyên suốt. Rộng hơn, thuật ngữ *reverse ETL* có tồn tại lâu hay không thì không ai đoán được, nhưng thực hành nạp dữ liệu từ hệ OLAP về hệ thống nguồn sẽ vẫn quan trọng.

Bắt đầu serve dữ liệu bằng reverse ETL thế nào? Bạn có thể tự xây giải pháp reverse ETL, nhưng có nhiều lựa chọn dùng ngay. Sách gợi ý dùng open source hoặc một commercial managed service. Tuy vậy, mảng reverse ETL đang thay đổi cực nhanh: chưa có người thắng rõ ràng, và nhiều sản phẩm reverse ETL sẽ bị các cloud lớn hoặc vendor data product khác thâu tóm. Hãy chọn cẩn thận.

Sách có vài lời cảnh báo về reverse ETL: nó vốn tạo ra **feedback loop**. Ví dụ, giả sử ta tải dữ liệu Google Ads về, dùng model tính bid mới, nạp bid trở lại Google Ads rồi bắt đầu lại quy trình. Nếu model bid có lỗi khiến bid ngày càng cao và quảng cáo nhận ngày càng nhiều click, bạn có thể nhanh chóng đốt một khoản tiền khổng lồ. Hãy cẩn thận, và xây sẵn monitoring cùng guardrail.

## Làm việc với ai   ^[fundamentals-of-data-engineering#s611]

Ở giai đoạn serving, data engineer giao tiếp với rất nhiều stakeholder, gồm (nhưng không giới hạn):
- Data analyst
- Data scientist
- MLOps/ML engineer
- Business — stakeholder phi dữ liệu hoặc phi kỹ thuật, manager và executive

Nhắc lại: data engineer vận hành ở vai trò **hỗ trợ** cho các stakeholder này và không nhất thiết chịu trách nhiệm về cách dùng dữ liệu cuối cùng. Ví dụ, data engineer cung cấp dữ liệu cho một report mà analyst diễn giải, nhưng không chịu trách nhiệm về những diễn giải đó; thay vào đó, data engineer chịu trách nhiệm tạo ra data product chất lượng cao nhất có thể.

Data engineer nên ý thức về feedback loop giữa data engineering lifecycle và việc dùng dữ liệu rộng hơn khi dữ liệu đã tới tay stakeholder. Dữ liệu hiếm khi tĩnh, và thế giới bên ngoài sẽ ảnh hưởng tới dữ liệu được ingest, serve rồi ingest lại và serve lại.

Một cân nhắc lớn cho data engineer ở giai đoạn serving là **tách bạch nhiệm vụ và mối quan tâm**. Ở một công ty giai đoạn đầu, data engineer có thể kiêm luôn ML engineer hoặc data scientist; điều này không bền vững. Khi công ty lớn lên, cần thiết lập phân chia nhiệm vụ rõ ràng với các thành viên khác của team dữ liệu.

Áp dụng data mesh tái tổ chức mạnh trách nhiệm của team: mỗi domain team đảm nhận các mặt của serving. Để data mesh thành công, mỗi team phải làm tốt trách nhiệm serving dữ liệu của mình, và các team cũng phải cộng tác hiệu quả để tổ chức thành công.

## Undercurrents: security   ^[fundamentals-of-data-engineering#s612-s613]

Các undercurrents đi tới điểm kết ở serving. Nhớ rằng data engineering lifecycle đúng nghĩa là một *lifecycle*: cái gì đi rồi cũng quay lại. Sách thấy nhiều trường hợp serving làm lộ ra điều gì đó bị bỏ sót ở giai đoạn trước trong lifecycle; hãy luôn để ý xem các undercurrents có thể giúp nhận ra cách cải thiện data product không.

Sách hay nói "Data is a silent killer", và các undercurrents dồn tới đỉnh ở giai đoạn serving. Serving là **cơ hội cuối** để đảm bảo dữ liệu ở trạng thái tốt trước khi tới tay người dùng cuối.

**Security**: nguyên tắc bảo mật như nhau dù chia sẻ dữ liệu với người hay hệ thống. Sách thường thấy dữ liệu được chia sẻ bừa bãi, gần như không có access control và không nghĩ dữ liệu sẽ được dùng làm gì. Đây là sai lầm lớn có thể gây hậu quả thảm khốc, như data breach kéo theo phạt, báo chí xấu và mất việc. Hãy xem bảo mật nghiêm túc, nhất là ở giai đoạn này; trong các giai đoạn của lifecycle, **serving có bề mặt bảo mật lớn nhất**.

Luôn thực hành nguyên tắc **least privilege** cho cả người và hệ thống, chỉ cấp quyền cần thiết cho mục đích và công việc trước mắt: executive cần dữ liệu gì so với analyst hay data scientist? Còn ML pipeline hay quy trình reverse ETL? Những người dùng và đích này có nhu cầu dữ liệu khác nhau, nên cấp quyền tương ứng. Tránh cấp quyền "carte blanche" cho mọi người và mọi thứ.

Serve dữ liệu thường là **read-only**, trừ khi một người hoặc process cần cập nhật dữ liệu trong hệ thống mà họ query. Mọi người nên được cấp quyền read-only tới database và dataset cụ thể, trừ khi vai trò cần cao hơn như write hay update. Có thể làm bằng cách kết hợp nhóm người dùng với những IAM role nhất định (nhóm analyst, nhóm data scientist) hoặc custom IAM role nếu hợp lý. Với hệ thống, cấp service account và role tương tự. Với cả người và hệ thống, thu hẹp quyền tới field, row, column và cell của dataset khi cần; access control càng chi tiết càng tốt và phải thu hồi khi không còn cần.

Access control là then chốt khi serve dữ liệu trong môi trường **multitenant**: đảm bảo người dùng chỉ truy cập được dữ liệu *của mình*, không hơn. Cách tốt là trung gian hoá truy cập qua **filtered view**, qua đó giảm rủi ro bảo mật vốn có khi chia sẻ quyền vào một bảng chung. Một gợi ý khác là dùng data sharing trong workflow, cho phép kiểm soát read-only chi tiết giữa bạn và người tiêu thụ dữ liệu.

Hãy kiểm tra data product được dùng thường thế nào và có còn hợp lý để tiếp tục chia sẻ không. Rất thường thấy: một executive yêu cầu analyst gấp rút làm một report, rồi report đó rất nhanh bị bỏ không dùng. Nếu data product không được dùng, hỏi người dùng xem có còn cần không; nếu không, khai tử nó — bớt đi một lỗ hổng bảo mật đang lơ lửng.

Cuối cùng, nên xem access control và security **không phải là cản trở** mà là yếu tố cho phép then chốt. Sách biết nhiều trường hợp hệ thống dữ liệu phức tạp, tiên tiến được xây, có thể tác động lớn tới công ty, nhưng vì bảo mật không được làm đúng nên ít người được phép truy cập và dữ liệu bị bỏ phí. Access control chi tiết và vững cho phép làm nhiều analytics và ML thú vị hơn mà vẫn bảo vệ doanh nghiệp và khách hàng.

## Undercurrents: data management và DataOps   ^[fundamentals-of-data-engineering#s614-s615]

**Data management** đã được đưa vào suốt data engineering lifecycle, và tác động của nó sớm lộ ra khi người ta dùng data product của bạn. Ở giai đoạn serving, mối quan tâm chính là đảm bảo người ta truy cập được dữ liệu chất lượng cao và đáng tin.

Như đã nói ở đầu chương, trust có lẽ là biến quan trọng nhất trong serving dữ liệu: nếu người ta tin dữ liệu, họ sẽ dùng; dữ liệu không được tin sẽ bị bỏ. Hãy biến trust và cải thiện dữ liệu thành một quá trình chủ động bằng feedback loop: khi người dùng tương tác với dữ liệu, họ có thể báo vấn đề và yêu cầu cải tiến; chủ động thông báo lại cho người dùng khi có thay đổi.

Người ta cần dữ liệu gì để làm việc? Nhất là khi các mối lo quy định và compliance đè lên team dữ liệu, việc cấp cho người ta dữ liệu thô — kể cả đã giới hạn field và row — đặt ra vấn đề truy ngược dữ liệu tới một thực thể như một người hay một nhóm người. May mắn thay, tiến bộ trong **data obfuscation** cho phép serve dữ liệu synthetic, scrambled hoặc anonymized cho người dùng cuối. Những dataset "giả" này đủ để analyst hoặc data scientist lấy được tín hiệu cần thiết từ dữ liệu, nhưng theo cách làm cho việc nhận diện thông tin được bảo vệ trở nên khó. Đây không phải quá trình hoàn hảo — với đủ công sức, nhiều dataset có thể bị de-anonymize hoặc reverse-engineer — nhưng ít nhất nó giảm rủi ro rò rỉ dữ liệu.

Cũng nên đưa semantic layer và metrics layer vào serving layer, cùng với data modeling chặt chẽ thể hiện đúng business logic và definitions. Điều này tạo ra một **single source of truth**, dù cho analytics, ML, reverse ETL hay các cách serving khác.

**DataOps**: những bước bạn làm trong data management — data quality, governance và security — được giám sát trong DataOps. Về cơ bản, DataOps vận hành hoá data management. Những thứ cần monitor:
- Data health và data downtime
- Latency của các hệ thống serve dữ liệu — dashboard, database…
- Data quality
- Bảo mật và truy cập dữ liệu, hệ thống
- Phiên bản dữ liệu và model đang được serve
- Uptime để đạt SLO

Nhiều tool mới ra đời để giải quyết các mặt monitoring khác nhau. Ví dụ, nhiều **data observability** tool phổ biến nhắm giảm **data downtime** và tối đa hoá data quality; tool observability có thể vượt từ data sang ML, hỗ trợ monitor model và hiệu năng model. Monitoring kiểu DevOps quen thuộc cũng then chốt với DataOps — ví dụ bạn cần monitor xem các kết nối giữa storage, transformation và serving có ổn định không.

Như ở mọi giai đoạn của data engineering lifecycle, hãy version-control code và vận hành hoá deployment; điều này áp dụng cho code phân tích, code logic dữ liệu, script ML và orchestration job. Dùng nhiều stage triển khai (dev, test, prod) cho report và model.

## Undercurrents: architecture, orchestration, software engineering   ^[fundamentals-of-data-engineering#s616-s618]

**Data architecture**: serving dữ liệu cần có cùng những cân nhắc kiến trúc như các giai đoạn khác của lifecycle. Ở giai đoạn serving, feedback loop phải nhanh và chặt; người dùng phải truy cập được dữ liệu họ cần càng nhanh càng tốt khi họ cần.

Data scientist nổi tiếng là làm phần lớn việc phát triển trên máy local. Như đã bàn, hãy khuyến khích họ chuyển các workflow này lên hệ thống chung trong môi trường cloud, nơi team dữ liệu có thể cộng tác trong môi trường dev, test, production và tạo kiến trúc production đúng. Hãy tạo điều kiện cho analyst và data scientist bằng cách hỗ trợ các tool publish insight với ít trở ngại.

**Orchestration**: serving là giai đoạn cuối của data engineering lifecycle. Vì serving nằm downstream của rất nhiều process, đây là khu vực chồng lấn cực kỳ phức tạp. Orchestration không chỉ là cách tổ chức và tự động hoá công việc phức tạp, mà còn là phương tiện điều phối luồng dữ liệu giữa các team để dữ liệu có mặt cho người tiêu thụ đúng thời điểm đã hứa.

Quyền sở hữu orchestration là một quyết định tổ chức then chốt: orchestration sẽ tập trung hay phi tập trung?

| Cách | Ưu | Nhược |
| --- | --- | --- |
| Phi tập trung | Team nhỏ tự quản luồng dữ liệu | Tăng gánh nặng phối hợp liên team; phải truyền message/query giữa hệ thống thay vì trigger trực tiếp DAG/task của team khác |
| Tập trung | Dễ phối hợp | Cần gatekeeping mạnh để bảo vệ một tài sản production duy nhất — một DAG viết tồi có thể làm Airflow dừng, kéo sập process và serving toàn tổ chức; cần chuẩn cao, test DAG tự động |

Cách phi tập trung cho phép các team nhỏ quản lý luồng dữ liệu của mình, nhưng có thể tăng gánh nặng phối hợp liên team: thay vì chỉ quản lý luồng trong một hệ thống và kích hoạt trực tiếp việc hoàn thành DAG hay task của team khác, các team phải truyền message hoặc query giữa các hệ thống.

Cách tập trung nghĩa là công việc dễ phối hợp hơn, nhưng phải có gatekeeping đáng kể để bảo vệ một tài sản production duy nhất. Ví dụ một DAG viết tồi có thể làm Airflow dừng; cách tập trung sẽ kéo sập process dữ liệu và serving trên toàn tổ chức. Quản lý orchestration tập trung đòi hỏi chuẩn cao, test DAG tự động và gatekeeping.

Nếu orchestration tập trung, ai sẽ sở hữu? Khi công ty có team DataOps thì orchestration thường về đây. Thường một team tham gia serving là lựa chọn tự nhiên vì có cái nhìn khá toàn diện về mọi giai đoạn của data engineering lifecycle — có thể là DBA, analytics engineer, data engineer hoặc ML engineer. ML engineer điều phối các quá trình train model phức tạp nhưng có thể không muốn thêm độ phức tạp vận hành của việc quản lý orchestration vào danh sách trách nhiệm vốn đã dày.

**Software engineering**: so với vài năm trước, serve dữ liệu đã trở nên đơn giản hơn. Nhu cầu viết code được đơn giản hoá mạnh; dữ liệu cũng trở nên code-first hơn với sự bùng nổ của framework open source tập trung vào việc đơn giản hoá serving dữ liệu. Có nhiều cách serve dữ liệu cho người dùng cuối, và trọng tâm của data engineer nên là biết các hệ thống này hoạt động thế nào và dữ liệu được giao ra sao.

Dù serving dữ liệu đơn giản hơn, nếu có code thì data engineer vẫn nên hiểu các interface serving chính hoạt động thế nào. Ví dụ data engineer có thể phải chuyển code một data scientist đang chạy local trong notebook thành một report hoặc một ML model cơ bản vận hành được.

Một mảng khác data engineer sẽ hữu ích là hiểu tác động của việc code và query chạy trên hệ thống storage. Analyst có thể sinh SQL theo nhiều cách lập trình, gồm LookML, Jinja qua dbt, các tool object-relational mapping (ORM) và metrics layer. Khi các layer lập trình này compile ra SQL, SQL đó sẽ chạy thế nào? Data engineer có thể đề xuất tối ưu ở chỗ SQL có thể không chạy tốt bằng SQL viết tay.

Sự trỗi dậy của analytics và ML IaC nghĩa là vai trò viết code đang dịch sang việc xây các hệ thống hỗ trợ data scientist và analyst. Data engineer có thể chịu trách nhiệm dựng pipeline CI/CD và xây process cho team dữ liệu của mình; họ cũng nên đào tạo và hỗ trợ team dùng hạ tầng Data/MLOps mình đã dựng để team tự chủ nhất có thể.

Với embedded analytics, data engineer có thể phải làm việc với application developer để đảm bảo query trả về nhanh và tiết kiệm chi phí. Application developer kiểm soát code frontend mà người dùng tương tác; data engineer ở đó để đảm bảo developer nhận đúng payload khi được yêu cầu.

## Kết luận chương 9   ^[fundamentals-of-data-engineering#s619]

Data engineering lifecycle có một điểm kết logic ở giai đoạn serving. Như mọi lifecycle, có một feedback loop (Figure 9-6): hãy xem giai đoạn serving là cơ hội học điều gì đang hiệu quả và điều gì có thể cải thiện. Hãy lắng nghe stakeholder; nếu họ nêu vấn đề — và chắc chắn họ sẽ nêu — cố đừng phật ý, mà dùng đó làm cơ hội cải thiện thứ bạn đã xây.

Một data engineer giỏi luôn đón nhận phản hồi mới và không ngừng tìm cách cải thiện tay nghề. Giờ đây, sau khi đã đi qua data engineering lifecycle, bạn biết cách thiết kế, kiến trúc, xây, bảo trì và cải thiện hệ thống và data product của mình. Sách chuyển sang Part III, bàn một số mặt của data engineering mà người ta hay hỏi và, thẳng thắn mà nói, đáng được chú ý hơn.

## Liên kết
- [[#Trust: data quality, SLA và SLO]] **PREREQUISITE_OF** → [[#Data products]] — mất trust vào output là thứ phá adoption của data product nhanh nhất
- [[#Use case và người dùng]] **PREREQUISITE_OF** → [[#Data products]] — làm ngược từ use case và người dùng để tạo data product
- [[#Self-service hay không]] **DETAILS** → [[#Data products]] — cách người dùng tương tác với data product
- [[#Data definitions và data logic]] **USES** → [[#Semantic layer và metrics layer]] — semantic layer gom definitions và logic để tái sử dụng
- [[#Operational analytics và sự hội tụ với business analytics]] **CONTRASTS_WITH** → [[#Business analytics]] — hành động tức thì vs actionable insight, khác nhau ở thời gian
- [[#Embedded analytics]] **CONTRASTS_WITH** → [[#Business analytics]] — hướng ra người dùng ngoài thay vì nội bộ
- [[#Serving từ database]] **APPLIES_RULE** → [[#Embedded analytics]] — áp dụng ba yếu tố hiệu năng data latency, query performance, concurrency
- [[#Serving từ database]] **USES** → [[#Semantic layer và metrics layer]] — Looker query pushdown dùng LookML
- [[#Machine learning: vai trò data engineer]] **EXAMPLE_OF** → [[#Operational analytics và sự hội tụ với business analytics]] — tiếp nối ví dụ quần chạy bộ với streaming ở nhà máy
- [[#Kiến thức ML data engineer nên biết]] **PREREQUISITE_OF** → [[#Machine learning: vai trò data engineer]] — kiến thức nền để làm việc với data scientist
- [[#File exchange]] **CONTRASTS_WITH** → [[#Data sharing]] — trao đổi file qua object storage được xếp vào data sharing vì scalable hơn
- [[#Data sharing]] **APPLIES_RULE** → [[#Undercurrents: security]] — data sharing biến serving thành bài toán access control, cho kiểm soát read-only chi tiết
- [[#Serving data trong notebook và credential handling]] **APPLIES_RULE** → [[#Undercurrents: security]] — không nhúng credential trong code
- [[#Reverse ETL]] **EXAMPLE_OF** → [[#Use case và người dùng]] — model lead scoring đổ kết quả vào CRM là ví dụ một dữ liệu phục vụ nhiều use case
- [[#Undercurrents: data management và DataOps]] **VERIFIES** → [[#Trust: data quality, SLA và SLO]] — DataOps monitor data quality, downtime, uptime để đạt SLO
- [[#Undercurrents: data management và DataOps]] **USES** → [[#Semantic layer và metrics layer]] — semantic/metrics layer tạo single source of truth
- [[#Undercurrents: architecture, orchestration, software engineering]] **DETAILS** → [[#Serving data trong notebook và credential handling]] — chuyển workflow data scientist từ máy local lên cloud
- [[#Làm việc với ai]] **USES** → [[#Data mesh khi serving]] — data mesh tái tổ chức trách nhiệm serving của các domain team

## Key Takeaways
- Trust là cân nhắc gốc của serving: xây bằng data validation, data observability xuyên lifecycle và SLA/SLO rõ ràng, giao tiếp liên tục.
- Bắt đầu từ use case, người dùng và hành động dữ liệu kích hoạt; ưu tiên ROI cao; data product tốt có positive feedback loop.
- Self-service chỉ thành công khi đúng đối tượng; executive và analyst ở hai thái cực thường không cần nó.
- Ba loại analytics: business (batch, insight dài hạn), operational (real-time, hành động tức thì), embedded (người dùng ngoài; latency, query performance, concurrency).
- Cách serving cho analytics/ML: file exchange, database, streaming, query federation, data sharing, semantic/metrics layer, notebook.
- Reverse ETL đưa kết quả về hệ thống nguồn để giảm ma sát với người dùng, nhưng tạo feedback loop cần monitoring và guardrail.
- Serving có bề mặt bảo mật lớn nhất: least privilege, read-only, filtered view, khai tử data product không dùng.

## Liên quan
- [[source-systems-practical-details]] — chương 5 bàn data contracts, SLA và data sharing được nhắc lại ở chương này
- [[data-architecture-concepts-and-types]] — khái niệm data mesh được giới thiệu ở chương 3
- [[data-modeling]] — data modeling (chương 8) giúp nắm bắt data definitions và logic
- [[queries]] — chương 8 về query database và query federation là nền cho serving
- [[future-of-data-engineering]] — live data stack ở chương 11 là hướng phát triển của streaming serving

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 9
