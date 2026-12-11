# Topic registry

Danh sách topic dùng để classify tài liệu ở tầng silver. Mỗi topic tương ứng một thư mục `gold/<slug>/`
(thư mục gold được tạo khi topic có bài đầu tiên). Slug lấy lại từ `wiki_bk/_master-index.md`.

| slug | phạm vi |
| --- | --- |
| drd-fpt-retail | DRD/BRD (Data/Business Requirement Document) của FPT Retail: data flow, schema, logic transform, rule nghiệp vụ, load, đối soát của từng pipeline Databricks. |
| databricks-job-migration | Kế hoạch và checklist chuyển LC_MASTER_JOBS (ADF) từ DatabricksNotebook sang DatabricksJob. |
| ai-coding-agents | Phát triển phần mềm với AI coding agent: spec-driven development, vibe coding, công cụ và quy trình (Claude Code, Kiro, Spec Kit, Cursor). |
| knowledge-graphs | Dựng knowledge graph từ văn bản (lexical/domain graph, GraphRAG), công cụ và kỹ thuật liên quan. |
| rag-retrieval | Kỹ thuật retrieval trong RAG/LLM: vector store, các retriever (naive, parent document, self query, contextual compression/reranking), đánh giá RAG. |
| table-extraction | Trích xuất bảng từ tài liệu thành dữ liệu có cấu trúc (rule-based, LLM/VLM). |
| ner-transformers | Named-Entity Recognition bằng Transformer: IOB, CoNLL, fine-tune vs train từ đầu. |
| spark-nlp | Thư viện Spark NLP (John Snow Labs): annotator, pipeline, model. |
| semantic-layer | Semantic layer, metric view, grounding LLM/agent bằng metric. |
| data-engineering-fundamentals | Lý thuyết data engineering: lifecycle, kiến trúc, ingestion, modeling, serving. |
| de-learning-resources | Tài nguyên học data engineering: sách, tool, chứng chỉ. |
| data-science-use-cases | Use case data science / AI / analytics trong doanh nghiệp. |
| career-ai-era | Tự học và định hướng sự nghiệp trong kỷ nguyên AI: học cách học, thái độ trung dung với AI, chọn nơi học khi bằng cấp mất giá, học đa ngành (polymath), năng lực bền vững trước AI, định nghĩa lại công việc. |
| databricks-research | Bài Databricks Research blog. |
| obsidian-claude-workflow | Dùng Obsidian + Claude Code làm knowledge base / RAG nhẹ. |
| jensen-huang-nvidia | Jensen Huang, Nvidia và tác động tới AI. |
| kinh-te-viet-nam | Kinh tế Việt Nam: thương mại, FDI, ngân hàng, lao động. |
| data-side-income | Kiếm thu nhập từ dữ liệu và kỹ năng data: side hustle, freelance, dự án pipeline kiếm tiền, tăng thu nhập cho data engineer/analyst, bán dữ liệu cá nhân. |
| investing-basics | Kiến thức nhập môn đầu tư chứng khoán: thị trường vận hành thế nào, đọc bảng giá cổ phiếu, đầu tư dài hạn, đa dạng hoá. |
| databricks-docs | Tài liệu chính thức Databricks (docs.databricks.com): trang khái niệm, hướng dẫn, cú pháp SQL / API PySpark, chọn lọc theo đề DE Associate. |
| project1-youtube-restaurant | Project 1 cá nhân (tìm quán ăn từ review YouTube) trên Databricks AWS: vận hành, sự cố và cách xử lý (Lakebase, job, quota). |
| openweathermap-api | API OpenWeatherMap (One Call API...): endpoint, tham số, cấu trúc phản hồi, giới hạn, dùng để ingest dữ liệu thời tiết. |
| tin-tuc-viet-nam | Tin tức Việt Nam: thể thao, giao thông đô thị và đời sống trong nước (clipping báo VnExpress...). |
