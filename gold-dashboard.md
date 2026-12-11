---
generated: 2026-12-11 09:12
---

![[assets/gold-dashboard/hero.svg]]

# 📚 Kho kiến thức đang biết gì?

> [!abstract] Năm phút để biết thư viện này có gì
> Một cuốn sách gối đầu giường về data engineering được ghi chép đủ từng chương, hai cẩm nang của Databricks, trọn bộ tài liệu ôn chứng chỉ Databricks Data Engineer Associate, gần hai trăm trang docs chính thức, một loạt bài về cách làm việc cùng AI coding agent, cách viết skill cho agent, một góc kỹ thuật retrieval đang lớn rất nhanh — từ retriever của LangChain tới các hướng GraphRAG mới nhất — một công cụ biến văn bản thành knowledge graph, vài bài nhập môn đầu tư, một bài về tự học trong kỷ nguyên AI, và một góc khá thực tế: kiếm thêm thu nhập từ kỹ năng dữ liệu.

## 🗺️ Bản đồ kho kiến thức

```mermaid
mindmap
  root((Kho kiến thức))
    Data engineering
      Vòng đời 5 giai đoạn
      Kiến trúc dữ liệu
      Lưu trữ và ingestion
      Tương lai nghề
    Quản trị và vận hành
      Data governance
      DataOps
    Học và thi chứng chỉ
      Exam guide Databricks
      Khoá học 4 module
      15 kỹ năng 2026
    Docs Databricks
      Nạp dữ liệu
      Connector cơ sở dữ liệu
      Điều phối job
      Quản trị quyền
    AI coding agent
      Spec-driven development
      Viết skill
      Tháp niềm tin
      Ontology cho agent
    Knowledge graph
      Văn bản thành graph
      Pattern lexical graph
    Retrieval cho RAG
      Bốn retriever
      GraphRAG
      Cây tài liệu và FTS5
    Dữ liệu thành insight
      Mười mẹo rút insight
    Kiếm thêm từ data
      Mười lăm side hustle
      Dự án pipeline
    Đầu tư
      Thị trường nhập môn
      Đọc bảng giá
    Học trong kỷ nguyên AI
      Sáu chặng tự học
    Dữ liệu thời tiết
      API thời tiết
```

---

![[assets/gold-dashboard/data-engineering-fundamentals.svg]]

## 🏗️ Data engineering từ gốc rễ

> [!question] Muốn hiểu vì sao một hệ thống dữ liệu "chạy được" khác với một hệ thống "chạy bền"?
> Bắt đầu từ vòng đời của dữ liệu.

> [!tip] [[gold/data-engineering-fundamentals/de-lifecycle-stages|Vòng đời data engineering: năm giai đoạn]]
> Khung xương của cả cuốn *Fundamentals of Data Engineering*: dữ liệu đi từ lúc sinh ra, được lưu, được nạp, biến đổi rồi phục vụ người dùng. Mỗi giai đoạn đi kèm bộ câu hỏi tác giả dùng để tự đánh giá.

> [!tip] [[gold/data-engineering-fundamentals/data-architecture-concepts-and-types|Các loại data architecture]]
> Một chuyến đi qua warehouse, lake, lakehouse, modern data stack, Lambda, Kappa và data mesh, để khi nghe các từ này trong cuộc họp, bạn biết mỗi cái giải bài toán gì.

> [!tip] [[gold/data-engineering-fundamentals/storage-abstractions-and-trends|Lưu trữ: các lớp trừu tượng và xu hướng lớn]]
> Warehouse, lake, lakehouse, data platform khác nhau ở đâu; vì sao ngành tách phần tính toán khỏi phần lưu trữ, rồi lại lai hai cách; và cách "nhiệt độ" dữ liệu (nóng, ấm, lạnh) quyết định chi phí.

> [!tip] [[gold/data-engineering-fundamentals/serialization-compression-network|Định dạng file, nén và mạng trên cloud]]
> Vì sao đổi từ CSV sang Parquet có thể làm job nhanh gấp trăm lần, nén nào dùng cho việc gì, và vì sao phí truyền dữ liệu ra khỏi cloud lại là câu chuyện kinh tế chứ không chỉ kỹ thuật.

> [!tip] [[gold/data-engineering-fundamentals/source-systems-main-ideas|Source systems: nơi dữ liệu bắt đầu]]
> Trước khi nạp được dữ liệu, phải hiểu nó sinh ra thế nào: file và API, database giao dịch với ACID, OLAP, change data capture, log và write-ahead log, CRUD so với insert-only, message so với stream — cùng bốn loại thời gian cần gắn vào mọi event.

> [!tip] [[gold/data-engineering-fundamentals/serving-data|Phục vụ dữ liệu: analytics, machine learning và reverse ETL]]
> Giai đoạn cuối của vòng đời: đưa dữ liệu tới người ra quyết định, tới model và ngược về hệ thống nguồn. Điều đáng nhớ nhất là trust — mất niềm tin thì kiến trúc tinh vi đến đâu cũng vô nghĩa.

📖 Toàn bộ 22 bài theo thứ tự chương nằm ở [[gold/data-engineering-fundamentals/_index|mục lục chủ đề]], từ chọn công nghệ, lưu trữ, ingestion, modeling tới bảo mật.

---

![[assets/gold-dashboard/data-governance-dataops.svg]]

## 🛡️ Quản trị và vận hành dữ liệu theo góc nhìn Databricks

> [!question] Dữ liệu nhiều rồi, giờ ai chịu trách nhiệm, và làm sao để pipeline hỏng thì biết ngay?

> [!tip] [[gold/data-engineering-fundamentals/databricks-data-governance-guide|Data governance theo Databricks]]
> Data governance gồm những mảnh nào, chia vai trò ra sao, triển khai theo những bước nào.

> [!tip] [[gold/data-engineering-fundamentals/databricks-dataops-guide|Chiến lược DataOps]]
> Đưa tinh thần DevOps vào dữ liệu: test tự động, cổng kiểm soát chất lượng, chỉ số thời gian phát hiện và khắc phục sự cố, cùng lộ trình bắt đầu từ một dự án thí điểm.

> [!note] Lưu ý khi đọc
> Đây là góc nhìn của một vendor, có phần giới thiệu sản phẩm; các con số trong bài là số bài viết dẫn, chưa kèm nguồn kiểm chứng.

---

![[assets/gold-dashboard/fallback.svg]]

## 🎓 Lộ trình học và chứng chỉ Databricks

> [!question] Định thi chứng chỉ Databricks Data Engineer Associate nhưng chưa biết bắt đầu từ đâu?
> Bốn bài này trả lời: thi gì, học gì, đọc gì.

> [!tip] [[gold/de-learning-resources/databricks-de-associate-exam-guide|Exam guide Data Engineer Associate]]
> Đề thi trông thế nào, đề cương bảy phần nặng nhẹ ra sao, kèm mười câu hỏi mẫu có đáp án và giải thích. Guide còn dặn kiểm tra lại bản mới trên web hai tuần trước ngày thi.

> [!tip] [[gold/de-learning-resources/khoa-hoc-data-engineering-with-databricks|Khoá Data Engineering with Databricks]]
> Khoá có giảng viên mà exam guide khuyến nghị: bốn module, từ nạp dữ liệu, điều phối job, dựng pipeline tới DevOps cho data engineer.

> [!tip] [[gold/de-learning-resources/databricks-de-associate-doc-links|Danh sách docs chọn lọc theo đề cương]]
> Bản đồ đọc tài liệu: mỗi mục tiêu của đề có sẵn các trang docs nên đọc, chọn ra từ hơn sáu nghìn trang sau khi bỏ phần cũ và phần quá ngách.

> [!tip] [[gold/de-learning-resources/15-ky-nang-data-engineer-2026|15 kỹ năng data engineer năm 2026]]
> Ngoài chứng chỉ, nghề cần gì? Bài chia kỹ năng thành ba tầng nền tảng, cốt lõi và mới nổi, kèm lộ trình học và kỹ năng mềm.

> [!note] Lưu ý khi đọc
> Bài 15 kỹ năng có phần quảng bá lộ trình học của chính Dataquest.

---

![[assets/gold-dashboard/fallback.svg]]

## 📘 Tủ sách docs chính thức của Databricks

> [!question] Đọc thẳng tài liệu gốc thay vì tóm tắt lại qua người khác?
> 189 trang docs (tiếng Anh, giữ nguyên nội dung gốc), mỗi trang một bài; phần lớn xếp theo bảy phần của đề thi, cùng một nhóm riêng về connector cơ sở dữ liệu, giới hạn bản Free Edition và các chủ đề cộng đồng.

> [!tip] [[gold/databricks-docs/dbx-what-is-auto-loader|Auto Loader là gì?]]
> Nạp dữ liệu chiếm hơn một phần năm số điểm của đề; Auto Loader là công cụ xử lý dần các file mới ngay khi chúng xuất hiện trên cloud storage.

> [!tip] [[gold/databricks-docs/dbx-read-files-table-valued-function|Đọc file như một bảng trong SQL]]
> Một hàm cho phép đọc các file nằm trong một thư mục rồi trả về dữ liệu dưới dạng bảng, để query tiếp bằng SQL mà không cần dựng pipeline trước.

> [!tip] [[gold/databricks-docs/dbx-query-based-connectors|Connector hỏi thẳng nguồn]]
> Một cách nạp dữ liệu từ cơ sở dữ liệu bằng cách hỏi nguồn theo một cột đánh dấu thay đổi, không cần CDC hay gateway. Đọc kèm loạt trang về connector PostgreSQL để thấy hai lối đi khác nhau ra sao.

> [!example] [[gold/databricks-docs/mv-vs-job-maintained-delta-table|Materialized view hay bảng do job tự duy trì?]]
> Một câu hỏi rất thực tế từ cộng đồng: một view join năm nguồn, chạy khoảng ba phút, bị nhiều query khác tham chiếu. Hai người trả lời cùng khuyên bắt đầu bằng materialized view rồi đo hành vi cập nhật trước khi tự viết logic incremental.

📖 Cả 189 trang, xếp theo phần và mục tiêu đề thi, nằm ở [[gold/databricks-docs/_index|mục lục chủ đề]].

> [!note] Lưu ý khi đọc
> Phần lớn là tài liệu chính thức của Databricks; riêng bài về materialized view là ý kiến người dùng trên diễn đàn cộng đồng, không phải tài liệu chính thức.

---

![[assets/gold-dashboard/ai-coding-agents.svg]]

## 🤖 Làm việc cùng AI coding agent

> [!question] Khi agent viết code nhanh hơn người đọc, câu hỏi không còn là "viết thế nào" mà là "tin nó đến đâu" — và "dạy nó ở đâu".

> [!tip] [[gold/ai-coding-agents/spec-driven-development|Spec-driven development]]
> Viết bản đặc tả trước, coi nó là nguồn sự thật, để code được sinh ra từ đó. Bài so phương pháp này với vibe coding, TDD, BDD và giải thích vòng lặp bốn pha.

> [!tip] [[gold/ai-coding-agents/sdd-tools-and-workflows|Công cụ SDD và quy trình]]
> Tám công cụ phổ biến (Spec Kit, Kiro, Cursor…), cách chọn, và quy trình khi làm với Claude Code, GitHub Copilot hay Cursor.

> [!tip] [[gold/ai-coding-agents/claude-md-va-skill-md-best-practices|Hai file Markdown dạy agent cách làm việc]]
> Một file là bộ nhớ dự án bền vững, một file là quy trình tái sử dụng cho từng tác vụ. Ý chính: không phải viết nhiều chỉ dẫn hơn, mà viết đúng chỉ dẫn ở đúng chỗ.

> [!tip] [[gold/ai-coding-agents/skill-authoring-nguyen-tac-va-cau-truc|Viết skill: nguyên tắc và cấu trúc]]
> Ba nguyên tắc cốt lõi — ngắn gọn, đặt mức tự do phù hợp, thử với mọi model — cộng quy ước đặt tên, mô tả và cách chia nhỏ nội dung cho file dài. Hai bài tiếp theo đi vào workflow, mẫu thường gặp và checklist trước khi chia sẻ skill.

> [!example] [[gold/ai-coding-agents/trusted-agent-environment|Môi trường đáng tin cho coding agent]]
> Bài nói của Lauren Tan về "tháp niềm tin": biến mỗi lần sửa lỗi agent thành một kiểm tra tự động. Theo diễn giả, đội của cô đạt **khoảng 11.000 pull request một tháng**, chỉ **khoảng 0,5%** bị hoàn tác.

📖 Còn bài hỏi đáp tiếp nối với Lauren Tan và các bài SDD khác ở [[gold/ai-coding-agents/_index|mục lục chủ đề]].

---

![[assets/gold-dashboard/knowledge-graphs.svg]]

## 🕸️ Biến văn bản thành knowledge graph

> [!question] Một đống tài liệu chữ có thể trở thành mạng lưới khái niệm mà bạn hỏi đáp được không?

> [!tip] [[gold/knowledge-graphs/graphrag-tong-quan|GraphRAG: khi RAG biết đến quan hệ]]
> RAG thường chỉ tìm đoạn văn giống nhất với câu hỏi; GraphRAG tìm thêm các thực thể và quan hệ xung quanh chúng, nên hợp với câu hỏi cần suy luận nhiều bước và trả lời dễ giải thích hơn.

> [!tip] [[gold/knowledge-graphs/lexical-graph-patterns|Bốn pattern của lexical graph]]
> Cùng một mạng gồm tài liệu và các đoạn cắt, nhưng thêm cấu trúc chương mục, thêm nút cha cho ngữ cảnh, nối các đoạn kề nhau, hay gắn thực thể trích xuất — mỗi cách vá một điểm yếu khác nhau của việc chỉ tìm theo độ giống.

> [!tip] [[gold/knowledge-graphs/text-chunking|Chia nhỏ văn bản trước khi nhúng]]
> Bốn chiến lược chia nhỏ tài liệu — theo dấu phân cách, theo phân cấp, theo câu, theo ngữ nghĩa — kèm đánh đổi giữa độ chính xác khi tìm và lượng ngữ cảnh giữ lại.

> [!tip] [[gold/knowledge-graphs/ai-knowledge-graph-generator|AI Knowledge Graph Generator]]
> Công cụ mã nguồn mở dùng LLM rút các bộ ba "chủ thể, quan hệ, đối tượng" từ văn bản, chuẩn hoá thực thể, suy luận thêm liên kết rồi vẽ thành graph tương tác, kèm chế độ hỏi đáp có trích dẫn.

> [!tip] [[gold/knowledge-graphs/ai-knowledge-graph-setup-config|Cài đặt và cấu hình]]
> Phần "bắt tay vào làm" của cùng công cụ: cách cài, chọn nhà cung cấp mô hình, lưu ý với reasoning model và các lỗi thường gặp.

> [!example] [[gold/knowledge-graphs/why-agentic-systems-need-ontologies|Vì sao hệ thống agent cần ontology]]
> Bài nói của Frank Coyle: refund hai lần, payout sai người, trạng thái "probably shipped" — nhiều lỗi agent là triệu chứng của một lớp còn thiếu, đó là ontology hình thức nằm ngoài model để làm rào logic.

---

![[assets/gold-dashboard/fallback.svg]]

## 🔎 Retrieval: chỗ quyết định RAG hay hay dở

> [!question] Cùng một mô hình, cùng một kho tài liệu — vì sao có hệ trả lời đúng và có hệ trả lời lạc?

> [!tip] [[gold/rag-retrieval/advanced-retriever-techniques|Bốn retriever của LangChain]]
> Từ cách tìm cơ bản tới tìm theo đoạn cha, lọc theo điều kiện người dùng hỏi, rồi xếp hạng lại kết quả — bốn nấc cải thiện bước tìm kiếm, minh hoạ trên một trợ lý hỏi đáp về phim.

> [!tip] [[gold/rag-retrieval/graphrag-retrievers|Ba cách tìm trên đồ thị]]
> Sinh câu hỏi giả định cho từng đoạn rồi so khớp; tìm theo vector rồi đi thêm trên đồ thị để lấy ngữ cảnh; và trả về bản tóm tắt cộng đồng khi câu hỏi mang tính tổng hợp.

> [!tip] [[gold/rag-retrieval/graphrag-global-questions|Khi câu trả lời nằm rải khắp tài liệu]]
> Hai tình huống tìm kiếm cục bộ thường thất bại: câu hỏi về toàn bộ tập dữ liệu và thông tin hữu ích bị phân tán. Ba bài nghiên cứu đề xuất dựng cấu trúc (cộng đồng kèm tóm tắt, cấu trúc theo tác vụ, đồ thị hai cấp) rồi truy xuất theo cấu trúc đó.

> [!tip] [[gold/rag-retrieval/graphrag-reranking|Chấm lại thứ hạng sau khi tìm]]
> Hai hướng xếp hạng lại kết quả: một mạng nơ-ron đồ thị đặt giữa bước tìm và bước trả lời, và một cách nhìn truy xuất trên đồ thị chữ như bài toán chọn cây con tối ưu.

> [!tip] [[gold/rag-retrieval/graphrag-surveys|Hai bài khảo sát GraphRAG]]
> Một bài định nghĩa quy trình ba bước (lập chỉ mục đồ thị, truy xuất dẫn dắt bởi đồ thị, sinh câu trả lời có đồ thị), một bài lập khung theo thành phần và rà theo từng lĩnh vực ứng dụng.

> [!tip] [[gold/rag-retrieval/treesearch-overview|TreeSearch: tìm bằng cây tài liệu thay vì embedding]]
> Một hướng đi ngược dòng: index tài liệu thành cây phân cấp theo cấu trúc tự nhiên rồi truy xuất bằng chỉ mục từ khoá của SQLite, không cần vector database. Bài dẫn benchmark cho thấy recall trên tài liệu cao hơn embedding, query nhanh hơn hàng trăm lần, và giải thích vì sao cái giá là độ chính xác trên câu hỏi ngôn ngữ tự nhiên.

📖 Cả loạt bài nằm ở [[gold/rag-retrieval/_index|mục lục chủ đề]].

> [!note] Lưu ý khi đọc
> Phần lớn là bài nghiên cứu (arXiv) và bài hướng dẫn thực hành; số liệu là của tác giả từng bài, chưa được kiểm chứng độc lập ở đây.

---

![[assets/gold-dashboard/data-science-use-cases.svg]]

## 🔍 Từ dữ liệu tới insight

> [!question] Có dashboard chưa chắc đã có câu trả lời.

> [!tip] [[gold/data-science-use-cases/rut-insight-tu-du-lieu|Rút insight từ dữ liệu: 10 mẹo]]
> Phân biệt dữ liệu thô, analytics và insight, rồi gom mười lời khuyên từ người làm thực tế: bắt đầu từ câu hỏi, đừng nhầm tương quan với nhân quả, xem lại lịch sử.

---

![[assets/gold-dashboard/data-side-income.svg]]

## 💰 Kiếm thêm từ kỹ năng dữ liệu

> [!question] Kỹ năng data có thể mang về thêm tiền ngoài giờ không, và thực tế được bao nhiêu?

> [!tip] [[gold/data-side-income/side-hustles-for-data-engineers|15 side hustle cho data engineer]]
> Từ làm dịch vụ dữ liệu, viết nội dung, giảng dạy tới AI/ML và thi đấu, mỗi việc kèm vốn khởi đầu và mức thu nhập ước tính.

> [!tip] [[gold/data-side-income/du-an-pipeline-kiem-tien|Dự án pipeline chi phí gần như bằng không]]
> Bảy ý tưởng bán dịch vụ hoặc bán dữ liệu: thu thập dữ liệu web, làm sạch dữ liệu, báo cáo tự động, phân tích cảm xúc, pipeline crypto… kèm công cụ và đoạn code mẫu. Bài không hứa con số thu nhập cho từng ý tưởng.

> [!tip] [[gold/data-side-income/tang-thu-nhap-data-engineer|Năm cách tăng thu nhập]]
> Tăng thu nhập mà không đổi nghề: chứng chỉ cloud, thương hiệu cá nhân, mạng lưới quan hệ và freelance.

> [!warning] [[gold/data-side-income/ban-du-lieu-ca-nhan|Bán dữ liệu cá nhân]]
> 14 ứng dụng trả tiền để lấy dữ liệu của bạn, và một kết luận thẳng thắn: làm hết cũng chỉ được **khoảng $500 một năm**.

> [!note] Lưu ý khi đọc
> Các bài tổng hợp từ blog và Medium; số thu nhập là ước tính của tác giả nguồn.

---

![[assets/gold-dashboard/investing-basics.svg]]

## 📈 Nhập môn đầu tư

> [!question] Chưa từng mua cổ phiếu, hay đang phân vân để tiền vào đâu? Mấy bài này giúp bạn không bị lạc ngay ở trang đầu tiên.

> [!tip] [[gold/investing-basics/thi-truong-chung-khoan-nhap-mon|Thị trường chứng khoán nhập môn]]
> Thị trường vận hành ra sao, vì sao đầu tư dài hạn thường thắng lướt sóng, và vì sao nên đa dạng hoá.

> [!tip] [[gold/investing-basics/doc-bang-gia-co-phieu|Đọc bảng giá cổ phiếu]]
> Giải nghĩa từng con số trên một trang báo giá, như khối lượng, vốn hoá, P/E hay cổ tức, qua một ví dụ cụ thể.

> [!tip] [[gold/investing-basics/cac-kenh-dau-tu-pho-bien|Các kênh đầu tư phổ biến]]
> Cổ phiếu, quỹ, trái phiếu, tiết kiệm, vàng, bất động sản hay tài sản số: mỗi kênh là gì, và những yếu tố cá nhân nào nên xét trước khi chọn. Tổng hợp từ một bài tiếng Việt và một bài của The Motley Fool.

> [!example] [[gold/investing-basics/gia-vang-ngay-3-12-2026|Bản tin giá vàng ngày 3/12]]
> Một buổi sáng thị trường: vàng thế giới bật tăng sau số liệu việc làm Mỹ, trong khi vàng miếng trong nước lại giảm. Cùng một buổi sáng, hai thị trường đi ngược chiều nhau.

> [!note] Lưu ý khi đọc
> Tài liệu giáo dục theo nguồn (phần lớn là thị trường Mỹ), bản tin giá vàng chỉ là số liệu của một ngày; không phải khuyến nghị đầu tư.

---

![[assets/gold-dashboard/fallback.svg]]

## 🌱 Học gì khi kỹ năng có thể bị thay thế

> [!question] Nếu ngày mai AI làm được đúng thứ mình đang kiếm sống bằng nó, thì nên học gì?

> [!tip] [[gold/career-ai-era/tu-hoc-va-nang-luc-ai-proof|Tự học và năng lực bền vững trong kỷ nguyên AI]]
> Sáu chặng của một bài giảng: học cách học, giữ thế trung dung với AI, chọn nơi học khi bằng cấp mất giá, học đa ngành, và đầu tư vào ba năng lực khó bị thay thế. Bài giữ nguyên số liệu, ví dụ và trích dẫn của tác giả.

> [!note] Lưu ý khi đọc
> Đây là quan sát và phân tích cá nhân của người nói, có dẫn khảo sát và nghiên cứu; video do một nền tảng học trực tuyến tài trợ.

---

![[assets/gold-dashboard/fallback.svg]]

## 🌦️ Dữ liệu thời tiết qua API

> [!question] Cần dữ liệu thời tiết theo toạ độ cho một sản phẩm, thì một API thời tiết cho những gì và giới hạn ở đâu?

> [!tip] [[gold/openweathermap-api/owm-one-call-api-4-0|One Call API 4.0 của OpenWeather]]
> Sáu nhóm dữ liệu cho một toạ độ: thời tiết hiện tại, các mốc một phút, mười lăm phút, một giờ, một ngày và cảnh báo thời tiết. Dữ liệu cập nhật mười phút một lần, bản miễn phí 1.000 lượt gọi mỗi ngày.

> [!note] Lưu ý khi đọc
> Đây là bản ghi lại tài liệu của nhà cung cấp, không phải đánh giá độc lập về chất lượng dữ liệu.

---

## 🆕 Mới cập nhật

> [!success] Bảy ngày qua (từ 04/12)
> - **11/12**: viết lại đủ ý bài [[gold/data-engineering-fundamentals/source-systems-main-ideas|source systems: nơi dữ liệu bắt đầu]] — file, API, OLTP/OLAP, CDC, log, insert-only, message và stream.
> - **10/12**: hai bài của cuốn *Fundamentals of Data Engineering* được viết lại đủ ý — [[gold/data-engineering-fundamentals/storage-abstractions-and-trends|lưu trữ: lớp trừu tượng và xu hướng]] và [[gold/data-engineering-fundamentals/serialization-compression-network|định dạng file, nén và mạng trên cloud]]; trong knowledge graph có thêm [[gold/knowledge-graphs/lexical-graph-patterns|pattern lexical graph]], [[gold/knowledge-graphs/graphrag-tong-quan|tìm thông tin trong đồ thị]] và [[gold/knowledge-graphs/why-agentic-systems-need-ontologies|vì sao agent cần ontology]]; ở mảng retrieval có thêm hai bài về [[gold/rag-retrieval/treesearch-overview|TreeSearch]] và [[gold/rag-retrieval/treesearch-fts5-vs-embeddings|so sánh từ khoá với embedding]].
> - **09/12**: mở chủ đề mới về tìm kiếm cho RAG với năm bài — [[gold/rag-retrieval/advanced-retriever-techniques|bốn retriever của LangChain]], [[gold/rag-retrieval/graphrag-retrievers|ba cách tìm trên đồ thị]], [[gold/rag-retrieval/graphrag-global-questions|câu hỏi tổng hợp]], [[gold/rag-retrieval/graphrag-reranking|xếp hạng lại]] và [[gold/rag-retrieval/graphrag-surveys|hai bài khảo sát]]; thêm [[gold/knowledge-graphs/text-chunking|bài về chia nhỏ văn bản]] và hai bài viết lại về [[gold/data-engineering-fundamentals/serving-data|phục vụ dữ liệu]], [[gold/data-engineering-fundamentals/ways-to-ingest-data|nạp dữ liệu]].
> - **08/12**: bốn bài về cách dạy agent làm việc — [[gold/ai-coding-agents/claude-md-va-skill-md-best-practices|hai file Markdown cho agent]] và ba bài [[gold/ai-coding-agents/skill-authoring-nguyen-tac-va-cau-truc|viết]] [[gold/ai-coding-agents/skill-authoring-workflow-mau-va-danh-gia|skill]] [[gold/ai-coding-agents/skill-authoring-skill-co-code-va-checklist|cho đúng]]; cùng một câu hỏi cộng đồng về [[gold/databricks-docs/mv-vs-job-maintained-delta-table|materialized view hay bảng do job duy trì]].
> - **07/12**: [[gold/knowledge-graphs/graphrag-tong-quan|GraphRAG]] và chủ đề mới về [[gold/openweathermap-api/owm-one-call-api-4-0|API thời tiết]]; thêm ba trang docs Databricks về [[gold/databricks-docs/dbx-read-files-table-valued-function|đọc file như bảng]], [[gold/databricks-docs/dbx-rename-and-drop-columns-with-delta-lake-column-mapping|đổi tên và bỏ cột]] và [[gold/databricks-docs/dbx-spark-api-options-reference|tuỳ chọn API của Spark]].
> - **04/12**: các bài còn lại của cuốn *Fundamentals of Data Engineering* được viết lại thành bản diễn giải đủ ý, cùng chùm trang docs mới về connector cơ sở dữ liệu.

---

*Trang này giới thiệu 248 bài kiến thức học tập / nghiên cứu; 22 bài kiến thức nội bộ không được đưa vào.*
