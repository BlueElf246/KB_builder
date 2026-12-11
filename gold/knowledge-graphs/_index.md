# knowledge-graphs

Dựng knowledge graph từ văn bản (lexical/domain graph, GraphRAG), công cụ và kỹ thuật liên quan.

## Bài viết
- [[ai-knowledge-graph-generator]] — Công cụ robert-mcdermott/ai-knowledge-graph: pipeline LLM trích SPO → chuẩn hoá → suy luận cạnh, file đầu ra, trình xem HTML, `graph-chat`, `graph-serve`.
- [[ai-knowledge-graph-setup-config]] — Cài đặt, `config.toml` đầy đủ, provider, reasoning model, CLI, ví dụ chạy và xử lý sự cố của cùng công cụ.
- [[graphrag-tong-quan]] — GraphRAG là một dạng retrieval-augmented generation (RAG) nâng cao: dữ liệu được tổ chức thành knowledge graph gồm thực thể và quan hệ, rồi phần graph liên quan tới câu hỏi được đưa vào prompt của LLM
- [[lexical-graph-patterns]] — Bốn pattern mở rộng Lexical Graph: giữ cấu trúc tài liệu (phân cấp), đảm bảo ngữ cảnh khi trả chunk nhỏ (parent-child), giữ quan hệ chunk kề nhau (sibling) và thêm thực thể trích xuất (extracted entities).
- [[text-chunking]] — Cách chia nhỏ tài liệu để dựng embedding: bốn chiến lược — splitting, hierarchical, sentence, semantic.
- [[why-agentic-systems-need-ontologies]] — Talk Frank Coyle (UC Berkeley, AI Engineer 2026-07-23): ontology là lớp guardrail hình thức nằm ngoài model cho agent — RDFS/OWL (domain/range, transitive, functional, disjoint), dựng top-down/bottom-up, tái dùng taxonomy (schema.org, FOAF, Dublin Core, DBpedia), vòng tool use của Claude với validator ("Pydantic at the door, ontology at the ledger") và ba lỗi ontology bắt được mà tiếng Anh không.
