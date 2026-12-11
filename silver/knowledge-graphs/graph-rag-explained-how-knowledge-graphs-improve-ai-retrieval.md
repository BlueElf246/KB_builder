---
doc_id: graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval
title: "Graph RAG Explained: How Knowledge Graphs Improve AI Retrieval"
bronze: "bronze/Graph RAG Explained How Knowledge Graphs Improve AI Retrieval.md"
bronze_sha1: beb104427ecb
source_url: https://www.coursera.org/articles/graph-rag
doc_type: article
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-12-07
---

# Graph RAG Explained: How Knowledge Graphs Improve AI Retrieval

Bài giới thiệu của Coursera Staff về GraphRAG: RAG dùng knowledge graph để nắm quan hệ giữa các thực thể. Bài so sánh GraphRAG với baseline RAG và agentic RAG, mô tả 4 bước xử lý truy vấn, lợi ích (có số liệu độ chính xác từ AWS), ví dụ theo lĩnh vực và các hạn chế.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Key takeaways | L13-22 | list, prose | Ba ý chính: GraphRAG dựa trên knowledge graph, dựng graph từ thực thể và quan hệ rồi lấy subgraph đưa vào prompt, kết hợp vector search với graph; đoạn mở đầu về lợi ích và quảng cáo khoá IBM AI Foundations for Everyone. | [[graphrag-tong-quan#Ý chính]] |
| s2 | What is GraphRAG? | L23-28 | prose | Định nghĩa GraphRAG; RAG vector truyền thống bỏ sót quan hệ giữa thực thể nên yếu với câu hỏi suy luận nhiều bước; knowledge graph gồm nodes, edges, properties; ví dụ so sánh với việc đọc vài chương sách và bản đồ nhân vật. | [[graphrag-tong-quan#GraphRAG là gì]] |
| s3 | What is GraphRAG? › Origins of GraphRAG: Microsoft GraphRAG | L29-32 | prose | Microsoft Research giới thiệu GraphRAG năm 2024: cho LLM dựng knowledge graph từ dữ liệu riêng, kết hợp graph machine learning và prompt augmentation, vượt baseline RAG ở câu hỏi cần nối thông tin và hiểu chủ đề tổng thể. | [[graphrag-tong-quan#Nguồn gốc Microsoft GraphRAG]] |
| s4 | What is the difference between GraphRAG and baseline RAG? | L33-45 | prose, table | Bảng so sánh baseline RAG và GraphRAG theo 6 tiêu chí: kiểu dữ liệu, cấu trúc (vector embeddings / knowledge graph), cách truy xuất (ANN / graph traversal, Cypher), độ phức tạp câu hỏi, khả năng giải thích, lĩnh vực phù hợp. | [[graphrag-tong-quan#GraphRAG so với baseline RAG]] |
| s5 | What is the difference between GraphRAG and baseline RAG? › GraphRAG vs. agentic RAG | L46-52 | prose, image | Agentic RAG dùng AI agent tự quyết định, điều chỉnh chiến lược truy xuất và gọi tool; GraphRAG dùng knowledge graph cho suy luận nhiều tầng; mỗi loại hợp một kiểu việc; kèm ảnh trang trí. | [[graphrag-tong-quan#GraphRAG so với agentic RAG]] |
| s6 | How does GraphRAG work? | L53-66 | prose | Dựng graph: LLM trích thực thể và quan hệ, lưu vào graph database như Neo4j hoặc AWS Neptune; khi truy vấn có 4 bước: query processing, graph retrieval, context augmentation, response generation. | [[graphrag-tong-quan#Cách GraphRAG hoạt động]] |
| s7 | Why are the benefits of GraphRAG? | L67-76 | prose, list | Năm lợi ích: độ chính xác (nghiên cứu AWS: GraphRAG đạt 90 percent so với 67.5 percent của RAG truyền thống), suy luận, độ liên quan, khả năng giải thích, giảm hallucination. | [[graphrag-tong-quan#Lợi ích]] |
| s8 | Why are the benefits of GraphRAG? › Is Neo4j a GraphRAG? | L77-83 | prose, image | Neo4j không phải GraphRAG mà là NoSQL graph database viết bằng Java và Scala, hỗ trợ xây GraphRAG; package Python Neo4j GraphRAG; kèm ảnh trang trí. | [[graphrag-tong-quan#Neo4j có phải GraphRAG không]] |
| s9 | Why are the benefits of GraphRAG? › Who is using GraphRAG? | L84-87 | prose | GraphRAG được dùng từ health care tới e-commerce để hỗ trợ ra quyết định, giúp hiểu cả "what" lẫn "how" các thứ liên quan với nhau. | [[graphrag-tong-quan#Ứng dụng theo lĩnh vực]] |
| s10 | Why are the benefits of GraphRAG? › Who is using GraphRAG? › Health care | L88-95 | prose | Doctors dùng GraphRAG nối symptoms, diseases, patient history, genetics, drug reactions; ví dụ query về chest pain và shortness of breath của patient X. | [[graphrag-tong-quan#Ứng dụng theo lĩnh vực]] |
| s11 | Why are the benefits of GraphRAG? › Who is using GraphRAG? › Law | L96-101 | prose | Graph pháp lý với statutes, case law, regulations, contracts là node và references, dependencies, contradictions là quan hệ; ví dụ multi-hop về sự cố an toàn và vi phạm compliance của product X. | [[graphrag-tong-quan#Ứng dụng theo lĩnh vực]] |
| s12 | Why are the benefits of GraphRAG? › Who is using GraphRAG? › Finance | L102-107 | prose | Fraud prevention: phân tích relationships giữa accounts, transactions, users để phát hiện money laundering; ví dụ tìm new accounts connected với flagged accounts. | [[graphrag-tong-quan#Ứng dụng theo lĩnh vực]] |
| s13 | Why are the benefits of GraphRAG? › Who is using GraphRAG? › E-commerce | L108-113 | prose | Recommendation engine dựa trên graph hành vi khách hàng, tương tác sản phẩm, lịch sử mua; ví dụ gợi ý tất chạy bộ hoặc đồ thể thao sau khi xem giày chạy. | [[graphrag-tong-quan#Ứng dụng theo lĩnh vực]] |
| s14 | Limitations of GraphRAG | L114-121 | prose, list | Ba hạn chế: chất lượng dữ liệu của knowledge graph, khả năng mở rộng khi graph lớn, độ phức tạp triển khai (NLP, entity recognition, graph database, schema, ETL). | [[graphrag-tong-quan#Hạn chế]] |
| s15 | Support your professional growth with actionable learning tools | L122-131 | prose, list | Quảng cáo newsletter Career Chat, các tài nguyên học AI và gói Coursera Plus. | skip: quảng cáo Coursera |
| s16 | Support your professional growth with actionable learning tools › [Xây dựng các kỹ năng sẵn sàng cho công việc với Coursera Plus](https://www.coursera.org/courseraplus?trk_ref=articlesCPlusPromoUnit) | L132-135 | prose | Link dùng thử miễn phí Coursera Plus. | skip: quảng cáo Coursera |
| s17 | Nguồn bài viết | L136-137 | (trống) | Heading "Nguồn bài viết" trống, không có danh sách nguồn. | skip: heading trống |
| s18 | Tiếp tục đọc | L138-154 | list, prose | Danh sách bài đọc tiếp (Generative AI Examples, AI in Law, AI in Medicine, Natural Language Processing, Large Language Model Applications), ngày cập nhật và câu miễn trừ. | skip: điều hướng và miễn trừ |
