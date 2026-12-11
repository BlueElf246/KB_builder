---
topic: knowledge-graphs
sources: [graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s1-s14, pattern-matching#s0]
updated: 2026-12-10
---

# GraphRAG: RAG dùng knowledge graph

GraphRAG là một dạng retrieval-augmented generation (RAG) nâng cao: dữ liệu được tổ chức thành knowledge graph gồm thực thể và quan hệ, rồi phần graph liên quan tới câu hỏi được đưa vào prompt của LLM. So với baseline RAG chỉ tìm đoạn văn theo độ tương đồng vector, GraphRAG nắm được quan hệ giữa các dữ liệu nên hợp với câu hỏi cần suy luận nhiều bước. Bài tổng hợp từ bài viết của Coursera Staff (2026-10-13).

## Ý chính   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s1]

- GraphRAG dựa vào knowledge graph để tổ chức và trích các điểm dữ liệu cùng quan hệ giữa chúng, nên được xem là phiên bản nâng cao của RAG.
- GraphRAG dựng knowledge graph bằng cách trích thực thể và quan hệ từ nhiều nguồn dữ liệu, lưu thành node và cạnh nối nhau. Khi có truy vấn, nó lấy các subgraph liên quan và đưa ngữ cảnh có cấu trúc đó vào prompt của LLM để trả lời chính xác hơn.
- Baseline RAG truy xuất bằng độ tương đồng vector trên các đoạn văn (text chunk). GraphRAG kết hợp vector search với knowledge graph để đưa thêm liên kết giữa các thực thể, nhờ đó chính xác hơn và hiểu ngữ cảnh tốt hơn với truy vấn phức tạp.

RAG truyền thống tìm được thông tin liên quan nhưng có thể bỏ sót liên kết giữa các điểm dữ liệu. GraphRAG nắm quan hệ tường minh giữa các thực thể, nên tăng độ chính xác, khả năng suy luận, độ liên quan và khả năng giải thích của câu trả lời, đồng thời giảm hallucination.

(Đoạn mở đầu bài gốc còn quảng cáo chuyên ngành *AI Foundations for Everyone* của IBM trên Coursera: học các khái niệm AI nền tảng như NLP, LLM, generative AI, prompt pattern, machine learning trong khoảng bốn tuần, có chứng chỉ khi hoàn thành.)

## GraphRAG là gì   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s2]

- Hệ thống RAG dựa trên vector truyền thống lấy các đoạn văn theo độ tương đồng ngữ nghĩa với câu hỏi, và thường không nắm được ngữ cảnh cũng như quan hệ giữa các thực thể.
- LLM dùng RAG truyền thống giỏi lấy thông tin cụ thể từ nguồn liên quan, nhưng khó hiểu quan hệ và logic nối các điểm dữ liệu. Vì vậy độ chính xác giảm với câu hỏi cần suy luận phức tạp, nhiều bước.
- GraphRAG cấu trúc dữ liệu thành knowledge graph, biểu diễn thông tin bằng:
  - **nodes**: thực thể;
  - **edges**: quan hệ;
  - **properties**: đặc điểm xác định loại của một node hoặc edge.
- Nhờ vậy LLM lấy được dữ liệu giàu ngữ cảnh hơn, hiểu quan hệ phức tạp giữa các thực thể nối nhau, và trả lời đầy đủ hơn, nhất là với câu hỏi theo lĩnh vực chuyên môn.
- Ví dụ so sánh (theo [IBM](https://www.ibm.com/think/topics/graphrag)): RAG truyền thống giống rút vài chương ngẫu nhiên của một cuốn sách rồi mong hiểu được câu chuyện; GraphRAG giống có bản đồ mọi nhân vật, sự kiện, vùng đất và các mối nối giữa chúng để thấy toàn cảnh.

## Nguồn gốc Microsoft GraphRAG   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s3]

- Nhóm nghiên cứu của Microsoft giới thiệu khái niệm GraphRAG năm 2024 để cải thiện output của LLM ([Microsoft Research blog](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)).
- Trong nghiên cứu, họ đưa cho LLM một tập dữ liệu riêng (trao đổi kinh doanh, nghiên cứu nội bộ) và giao nhiệm vụ ánh xạ mọi quan hệ giữa các thực thể để tạo knowledge graph.
- Dùng graph machine learning và prompt augmentation, họ cho thấy GraphRAG vượt hẳn baseline RAG ở hai loại câu hỏi: câu hỏi cần nối các mẩu thông tin khác nhau dựa trên đặc điểm chung, và câu hỏi cần hiểu tổng thể các chủ đề trong tập dữ liệu.

## GraphRAG so với baseline RAG   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s4]

Khác biệt chính: baseline RAG lấy text chunk theo độ tương đồng vector, còn GraphRAG thêm knowledge graph để nắm quan hệ giữa thực thể và hỗ trợ suy luận nhiều bước.

| | Baseline RAG | GraphRAG |
| --- | --- | --- |
| Data type (kiểu dữ liệu) | Dữ liệu phi cấu trúc hoặc bán cấu trúc | Dữ liệu có cấu trúc, thực thể và quan hệ được định nghĩa rõ |
| Data structure (cấu trúc dữ liệu) | Vector embeddings | Knowledge graph |
| Retrieval (truy xuất) | Similarity search bằng thuật toán approximate nearest neighbor (ANN) | Symbolic search bằng graph traversal hoặc ngôn ngữ truy vấn như Cypher |
| Complexity (độ phức tạp) | Câu hỏi đơn giản dựa trên logic ngữ nghĩa | Suy luận nhiều bước và truy vấn phức tạp |
| LLM answer explainability (khả năng giải thích câu trả lời) | Thấp; embedding số trừu tượng khó nhìn vào cách model suy luận | Cao; dễ lần theo đường đi trên graph dẫn tới câu trả lời |
| Best for (phù hợp nhất) | Lĩnh vực hỏi đáp và tìm tài liệu như customer support, search engine | Lĩnh vực dữ liệu liên kết chặt như tài chính, luật, y tế, quản lý chuỗi cung ứng |

## GraphRAG so với agentic RAG   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s5]

- **Agentic RAG** đưa AI agent vào quy trình RAG: agent tự ra quyết định, tự đánh giá và điều chỉnh chiến lược truy xuất, học và tối ưu câu trả lời của chính nó, và tự gọi tool khi cần.
- **GraphRAG** dùng knowledge graph để ánh xạ quan hệ giữa các điểm dữ liệu, giúp suy luận nâng cao khi xử lý truy vấn nhiều bước.
- Agentic RAG hợp nhất với việc tự động hoá các tác vụ truy xuất phức tạp, nhiều bước, thay đổi động. GraphRAG hợp nhất với việc hiểu quan hệ giữa dữ liệu qua suy luận nhiều tầng để có câu trả lời sâu hơn.

## Cách GraphRAG hoạt động   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s6]

**Dựng graph.** Thu thập thông tin từ nhiều nguồn dữ liệu, cho LLM xử lý để trích thực thể và quan hệ. Dùng công cụ graph database để ánh xạ thực thể thành node, quan hệ thành edge, thêm thông tin ngữ cảnh chi tiết, rồi lưu graph vào database như Neo4j hoặc AWS Neptune.

**Khi truy vấn LLM**, 4 bước diễn ra:

1. **Query processing:** LLM trích các thực thể và quan hệ liên quan từ câu hỏi, mở rộng tìm kiếm trên toàn graph, khớp câu hỏi với các thực thể và node có liên kết.
2. **Graph retrieval:** retriever của GraphRAG dùng cơ chế như graph traversal để xác định thực thể và node liên quan, lấy ra một subgraph các quan hệ kèm thông tin ngữ cảnh.
3. **Context augmentation:** dữ liệu graph được chuyển sang dạng có cấu trúc và thêm vào prompt của LLM để LLM hiểu ngữ cảnh tốt hơn.
4. **Response generation:** ngữ cảnh đã bổ sung giúp LLM sinh câu trả lời chính xác, logic hơn, dưới dạng văn bản hoặc cấu trúc graph mới.

## Pattern matching trên property graph   ^[pattern-matching#s0]

Theo GraphRAG Pattern Catalog của Neo4j, việc tìm thông tin bên trong một property graph chính là làm pattern matching.

## Lợi ích   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s7]

GraphRAG cải thiện so với RAG truyền thống nhờ nắm quan hệ giữa thực thể, cho phép suy luận nhiều bước và giảm hallucination. Cụ thể:

- **Độ chính xác cao hơn:** hiểu quan hệ giữa các điểm dữ liệu nên lấy được dữ liệu liên quan nhất và trả lời đầy đủ hơn; câu trả lời bám ngữ cảnh thực tế, quan trọng với tài chính và y tế. Một nghiên cứu ([AWS Machine Learning blog](https://aws.amazon.com/blogs/machine-learning/improving-retrieval-augmented-generation-accuracy-with-graphrag/)) cho thấy với câu hỏi thực tế phức tạp, tính cả câu trả lời "correct" và "acceptable", GraphRAG đạt **90 percent** độ chính xác, RAG truyền thống đạt **67.5 percent**.
- **Suy luận tốt hơn:** dữ liệu graph có cấu trúc cho phép model suy luận nhiều bước và nối các mẩu thông tin riêng lẻ để rút ra hiểu biết mới, có giá trị với nghiên cứu khoa học.
- **Độ liên quan của thông tin:** lọc và xếp hạng thông tin lấy được theo câu hỏi và tác vụ, nên kết quả ngắn gọn, đúng trọng tâm, ít trùng lặp, chất lượng output tốt hơn.
- **Khả năng giải thích (explainability):** lần theo được đường đi trên graph mà model dùng để ra quyết định, giúp hiểu cách model suy luận; đây là đặc điểm then chốt để xây AI minh bạch, đáng tin.
- **Giảm hallucination:** câu trả lời bám vào knowledge graph và quan hệ ngữ cảnh, nên ít rủi ro hallucination hơn so với câu trả lời chỉ dựa trên ngữ nghĩa.

## Neo4j có phải GraphRAG không   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s8]

Không. Neo4j là một NoSQL graph database viết bằng Java và Scala. Neo4j hỗ trợ nhiều cho việc xây hệ thống GraphRAG và ứng dụng generative AI (genAI); ví dụ package **Neo4j GraphRAG** là package Python chuyên để xây ứng dụng AI dùng knowledge graph.

## Ứng dụng theo lĩnh vực   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s9] ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s10] ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s11] ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s12] ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s13]

Người làm nghề ở nhiều lĩnh vực, từ y tế tới thương mại điện tử, dùng GraphRAG để hỗ trợ ra quyết định. Kiến trúc GraphRAG giúp tìm hiểu không chỉ "cái gì" mà cả "các thứ liên quan với nhau thế nào", nên hợp để hiểu kiến thức chuyên ngành và xu hướng dữ liệu.

| Lĩnh vực | Graph chứa gì | Ví dụ câu hỏi và cách GraphRAG trả lời |
| --- | --- | --- |
| Y tế (health care) | Liên kết giữa triệu chứng và bệnh, tiền sử bệnh nhân, di truyền, sự lây lan bệnh, phác đồ điều trị, phản ứng thuốc có thể có | "What could be causing patient X's chest pain and shortness of breath?" → nối triệu chứng, chẩn đoán trước, kết quả xét nghiệm, tiền sử gia đình với nghiên cứu y khoa và ca tương tự để bác sĩ nhanh thấy pattern |
| Luật (law) | Node: statutes, case law, regulations, contracts. Quan hệ: references, dependencies, contradictions | "What safety incidents resulted from compliance violations related to product X?" → không chỉ lấy kết quả khớp trực tiếp mà suy luận multi-hop, nối sự cố an toàn của product X với vi phạm compliance đã ghi nhận của cùng sản phẩm |
| Tài chính (finance), nhất là phòng chống gian lận | Quan hệ giữa tài khoản, giao dịch, người dùng; phát hiện pattern đáng ngờ như rửa tiền | "Are any of the new accounts connected to previously flagged accounts?" → đối chiếu tên chủ tài khoản, số điện thoại, email, lịch sử giao dịch với tài khoản đã bị gắn cờ để lộ ra kế hoạch gian lận |
| Thương mại điện tử (e-commerce) | Hành vi khách hàng, tương tác sản phẩm, lượt mua | Người dùng xem giày chạy bộ → hệ thống gợi ý xem người mua khác đã mua kèm gì, lịch sử mua của người dùng, review của giày, rồi gợi ý tiếp như tất chạy bộ hoặc đồ thể thao; giúp gợi ý cá nhân hoá, chính xác hơn và tăng hài lòng của khách |

Bài gốc còn nêu: trong y tế, GraphRAG giúp tăng độ chính xác chẩn đoán và hiệu quả điều trị; trong luật, giúp nghiên cứu và phân tích tài liệu nhanh hơn.

## Hạn chế   ^[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval#s14]

GraphRAG có thể gặp khó về chất lượng, khối lượng và tích hợp dữ liệu, ảnh hưởng tới hiệu quả truy xuất và sinh câu trả lời. GraphRAG chỉ tốt bằng chất lượng của chính knowledge graph.

- **Chất lượng dữ liệu:** nếu knowledge graph chứa dữ liệu lỗi thời, không liên quan, thiếu hoặc sai, GraphRAG có thể hiểu sai các mối nối và trả lời gây hiểu lầm.
- **Khả năng mở rộng:** khi khối lượng dữ liệu và kích thước graph tăng, việc mở rộng hệ thống khó hơn; số node và liên kết càng nhiều thì tốc độ graph traversal và truy xuất cho truy vấn nhiều bước phức tạp càng giảm.
- **Độ phức tạp triển khai:** xây và duy trì GraphRAG cần chuyên môn về NLP, entity recognition, graph database, thiết kế schema, cùng nhiều công sức data modeling và ETL.

## Liên kết
- [[#GraphRAG là gì]] **DETAILS** → [[#Ý chính]] — định nghĩa đầy đủ cho ý chính thứ nhất
- [[#Nguồn gốc Microsoft GraphRAG]] **EXAMPLE_OF** → [[#GraphRAG là gì]] — nghiên cứu đầu tiên của Microsoft áp dụng khái niệm
- [[#GraphRAG so với baseline RAG]] **CONTRASTS_WITH** → [[#GraphRAG là gì]] — đặt GraphRAG cạnh RAG vector truyền thống theo 6 tiêu chí
- [[#GraphRAG so với agentic RAG]] **CONTRASTS_WITH** → [[#GraphRAG là gì]] — so với RAG dùng AI agent
- [[#Cách GraphRAG hoạt động]] **DETAILS** → [[#Ý chính]] — chi tiết ý chính thứ hai: dựng graph, lấy subgraph, đưa vào prompt
- [[#Pattern matching trên property graph]] **DETAILS** → [[#Cách GraphRAG hoạt động]] — bước tìm thông tin trong graph chính là pattern matching
- [[#Neo4j có phải GraphRAG không]] **DETAILS** → [[#Cách GraphRAG hoạt động]] — Neo4j là graph database dùng để lưu graph ở bước dựng
- [[#Lợi ích]] **USES** → [[#Cách GraphRAG hoạt động]] — lợi ích đến từ việc đưa quan hệ trên graph vào prompt
- [[#Ứng dụng theo lĩnh vực]] **EXAMPLE_OF** → [[#Lợi ích]] — ví dụ suy luận multi-hop trong y tế, luật, tài chính, e-commerce
- [[#Hạn chế]] **CONTRASTS_WITH** → [[#Lợi ích]] — chất lượng, quy mô, độ phức tạp đối lại với lợi ích

## Key Takeaways
- GraphRAG = RAG + knowledge graph (node là thực thể, edge là quan hệ, property là đặc điểm); hợp câu hỏi cần suy luận nhiều bước.
- Quy trình truy vấn 4 bước: query processing → graph retrieval (lấy subgraph) → context augmentation (đưa vào prompt) → response generation.
- Baseline RAG dùng vector embeddings và ANN; GraphRAG dùng graph traversal hoặc Cypher, dễ giải thích hơn.
- Nghiên cứu AWS được trích: GraphRAG 90 percent, RAG truyền thống 67.5 percent độ chính xác với câu hỏi phức tạp.
- Neo4j là graph database, không phải GraphRAG; có package Python Neo4j GraphRAG.
- Hạn chế chính: GraphRAG chỉ tốt bằng chất lượng knowledge graph; khó mở rộng; cần nhiều chuyên môn để triển khai.

## Liên quan
- [[ai-knowledge-graph-generator]] — một công cụ cụ thể dùng LLM trích thực thể và quan hệ từ văn bản để dựng knowledge graph, tương ứng bước dựng graph của GraphRAG

## Nguồn
- [[graph-rag-explained-how-knowledge-graphs-improve-ai-retrieval]] (silver) — https://www.coursera.org/articles/graph-rag
- [[pattern-matching]] (silver) — https://graphrag.com/reference/graphrag/pattern-matching
