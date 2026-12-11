---
doc_id: why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley
title: "Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley"
bronze: "bronze/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley.md"
bronze_sha1: 2b99e4bd4e75
source_url: https://www.youtube.com/watch?v=Sir59K8ZDPU&t=141s
doc_type: transcript
topic: knowledge-graphs
topics_secondary: []
language: en
indexed: 2026-12-10
---

# Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley

Transcript của talk Frank Coyle (giảng viên UC Berkeley) trên kênh AI Engineer (published 2026-07-23): đa số lỗi của agent — refund hai lần, payout sai người, trạng thái "probably shipped" — là triệu chứng của một lớp còn thiếu là **ontology hình thức nằm ngoài model** làm guardrail logic, vì LLM suy luận probabilistic và prompt engineering không lấp được khoảng trống đó. Giải pháp neurosymbolic — probabilistic bên trong, logic bên ngoài — dùng ontology chuẩn cũ RDFS/OWL (typed entities, relationships, constraints) và bọc vòng tool use của Claude bằng validator: Pydantic kiểm kiểu ở cửa, ontology kiểm kết quả ở "ledger".

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L12-49 | image, prose | Mô tả video: ba loại lỗi agent (refund hai lần cùng order, payout gửi nhầm cho support desk, trạng thái "probably shipped") và luận điểm chính — ontology hình thức ngoài model làm logical guardrails; danh sách 9 timestamps, link speaker trên mạng xã hội và trang cá nhân, và quảng cáo hội nghị AI Engineer (Europe 2027, Sydney). | [[why-agentic-systems-need-ontologies#Bài nói, diễn giả và triết lý học]] |
| s1 | Transcript | L50-51 | (chỉ có mục con) | Chỉ có mục con; bản thân heading không có nội dung. | [[why-agentic-systems-need-ontologies#Bài nói, diễn giả và triết lý học]] |
| s2 | Transcript › Intro and an educator's philosophy | L52-89 | prose | Coyle tự giới thiệu: 30–35 năm dạy computer science, hiện ở Berkeley; triết lý học của Sister Corita Kent (popular hoá bởi John Cage) — "nothing is a mistake, there's no win, no fail, only make"; khuyên viết tay vào sổ vì dính toàn bộ giác quan nên học nhanh hơn gõ máy. | [[why-agentic-systems-need-ontologies#Bài nói, diễn giả và triết lý học]] |
| s3 | Transcript › Two lineages: agents and ontologies | L90-101 | prose | Nguồn gốc hai nhánh: agents từ McCarthy, Selfridge, Minsky (Society of Mind), thuật ngữ AI 1956, agent = perceive–decide–act; ontology từ Aristotle (categories of being), Quine, và Gruber 1993 — "a formal specification of a shared conceptualization". | [[why-agentic-systems-need-ontologies#Hai dòng gốc: agents và ontologies]] |
| s4 | Transcript › Neurosymbolic AI: guardrails around a probabilistic model | L102-113 | prose | Neurosymbolic = neural networks + symbolic AI (rule-based, knowledge graphs); LLM probabilistic nên hallucination là feature chứ không phải bug; ontology giữ LLM trên guardrails; graph database ra đời vì relational database quá cứng (thêm dữ liệu phải thêm cột, redo cả cấu trúc). | [[why-agentic-systems-need-ontologies#Neurosymbolic: probabilistic bên trong, logic bên ngoài]] |
| s5 | Transcript › What an ontology actually is | L114-119 | prose | Ontology = entities + relationships + properties; graph database cho phép gắn thêm property/relationship thoải mái, relational thì phải đổi cấu trúc. | [[why-agentic-systems-need-ontologies#Neurosymbolic: probabilistic bên trong, logic bên ngoài]] |
| s6 | Transcript › Building one, and the expert systems era | L120-135 | prose | Hai cách dựng ontology: top-down (experts ngồi phân tích domain — purchase orders, customers, customer representatives) và bottom-up (từ các tương tác thực tế, thêm dần vào graph); bài học expert systems thập niên '80s (dự án Nhật, AI winter vì không scale) và neural networks thập niên '60s chờ GPU của Nvidia. | [[why-agentic-systems-need-ontologies#Dựng ontology: top-down, bottom-up và bài học expert systems]] |
| s7 | Transcript › Reusing existing taxonomies | L136-149 | prose | Nên tái dùng taxonomy có sẵn 15–20 năm: schema.org, FOAF (mạng xã hội), Dublin Core (mô tả nghiên cứu/sách), DBpedia (Wikipedia tra cứu trong graph). | [[why-agentic-systems-need-ontologies#Tái dùng taxonomy có sẵn]] |
| s8 | Transcript › RDFS and OWL: inference and constraints | L150-173 | prose | RDFS: domain/range — "Bob teaches Scooter" + teaches domain teacher, range student suy ra Bob là teacher (và là person), Scooter là student; OWL: property bắc cầu (ancestor) và functional ("has father" chỉ có một — Bob và BB là cùng một cá nhân); các derivation/constraint nằm bên cạnh graph chứ không trong graph. | [[why-agentic-systems-need-ontologies#RDFS và OWL: suy luận và ràng buộc]] |
| s9 | Transcript › Agents, loops, and how they break | L174-211 | prose | Vòng lặp agent là iteration: Bohm–Jacopini 1966 — sequence + conditionals + loop = Turing complete; danger của loop: infinite loop, drift khi agent giao tiếp với nhau, và tốn tiền vì token tăng theo vòng. | [[why-agentic-systems-need-ontologies#Agent, vòng lặp và cách vòng lặp hỏng]] |
| s10 | Transcript › A Claude tool use loop with an ontology validator | L212-235 | prose | Vòng tool use của Claude: LLM không chạy được tool — nó trả về tham số và stop reason = tool use; sau khi tool chạy, đưa kết quả cho validator theo ontology để phán reasonable; không hợp thì quay lại LLM hoặc human in the loop; Pydantic định kiểu tham số. | [[why-agentic-systems-need-ontologies#Vòng tool use của Claude với ontology validator]] |
| s11 | Transcript › Pydantic at the door, ontology at the ledger | L236-251 | prose | Python không có kiểu — Pydantic thêm typing; công thức "Pydantic at the door, ontology at the ledger"; agent nên không có side effects: chạy qua ontology trước khi cho phép đổi gì trong database. | [[why-agentic-systems-need-ontologies#Vòng tool use của Claude với ontology validator]] |
| s12 | Transcript › The errors an ontology catches that English cannot | L252-272 | prose | Ba lỗi ontology bắt được mà văn bản tiếng Anh khó bắt: refund lần hai trên cùng order; payout gửi cho support desk thay vì buyer (disjoint property: customer và support rep là hai thực thể riêng); giá trị "probably shipped" (status phải là paid, shipped hoặc refunded); dùng reasoner trên ontology làm guardrail giữ LLM honest. | [[why-agentic-systems-need-ontologies#Lỗi ontology bắt được mà tiếng Anh không]] |
