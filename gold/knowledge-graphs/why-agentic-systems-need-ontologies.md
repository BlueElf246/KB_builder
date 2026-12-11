---
topic: knowledge-graphs
sources: [why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s0-s12]
updated: 2026-12-10
---

# Vì sao hệ thống agent cần ontology

Frank Coyle (giảng viên UC Berkeley, talk trên kênh AI Engineer, 2026-07-23) cho rằng đa số lỗi của agent — refund hai lần, payout sai người, trạng thái "probably shipped" — là triệu chứng của một lớp còn thiếu: **ontology hình thức nằm ngoài model**, làm logical guardrails, vì LLM suy luận probabilistic và prompt engineering không lấp được khoảng trống đó. Giải pháp neurosymbolic — probabilistic bên trong, logic bên ngoài — bọc vòng tool use của Claude bằng validator: Pydantic kiểm kiểu ở cửa, ontology kiểm kết quả ở "ledger".

## Bài nói, diễn giả và triết lý học   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s0] ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s1] ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s2]

Ba lỗi mở đầu talk: một order bị refund lần thứ hai; một khoản payout được gửi cho support desk thay vì buyer; một trạng thái order ghi "probably shipped". Đây là các lỗi của một agent probabilistic mà một đoạn hướng dẫn tiếng Anh không ngăn đáng tin cậy được. Diễn giả Frank Coyle: giảng viên ở Berkeley, 30–35 năm trong ngành computer science, đầu sự nghiệp làm neuroscience (và thấy agent AI đang đưa cognitive science trở lại). Mô tả video đính kèm link diễn giả trên mạng xã hội (X, linkedin, trang cá nhân frank-coyle).

Triết lý học của diễn giả (mượn từ Sister Corita Kent, popular hoá bởi nhạc sĩ avant-garde John Cage): "Nothing is a mistake. There is no win. There's no fail. There's only make." — học bằng cách làm đồ, không nhất thiết bằng cách đọc. Rồi ông chốt: "But then again, 5.000 people are here" — AI và agents là đường đi. Ông cũng khuyên viết tay vào sổ, vẽ hình: khi gõ máy não đang nghĩ về chữ trên bàn phím, còn khi viết, cả hệ giác quan dính vào việc học nên học nhanh hơn.

(Phần mô tả video còn ghi 9 timestamps của talk và quảng cáo hội nghị: AI Engineer Europe 17–19/2/2027 tại ExCeL London; AIEi Sydney 7–8/12 chạy cùng NeurIPS 2026. Transcript có trên trang chính thức của talk trên ai.engineer.)

## Hai dòng gốc: agents và ontologies   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s3]

- **Agents** quay về những ngày đầu của AI: John McCarthy, Selfridge, Marvin Minsky (Society of Mind). Thuật ngữ "artificial intelligence" ra đời 1956 khi các nhân vật này họp nhau. Khái niệm agent dần tiến hoá thành: thứ **perceive, decide, rồi act** — đúng cái đang thấy hôm nay.
- **Ontologies** không mới: Aristotle đầu tiên đưa ra khái niệm "philosophy of being" với các categories of being — relates tới cái người ta làm hôm nay với graph databases và knowledge representation. Sau đó có triết gia Von Quine và Gruber (1993), với định nghĩa ông cho là chốt đúng tinh thần graph technology: **"a formal specification of a shared conceptualization"** — cái ta muốn trao cho agent: conceptualization của ta về domain của ta.

## Neurosymbolic: probabilistic bên trong, logic bên ngoài   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s4] ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s5]

Neurosymbolic AI = neural networks nối vào symbolic AI (hệ rule-based, và các knowledge graph đang lắp ráp). Lập luận của diễn giả: neurosymbolic là cách **giữ LLM trên guardrails**, vì LLM bản chất probabilistic — hallucination là feature, không phải bug ("we hallucinate in a way... then we turn them into reality" — con người cũng vậy).

Ontology không phức tạp: biểu diễn **entities và relationships giữa chúng với nhau**, entities có **properties**. Graph database ra đời khi người ta thấy relational database — nhét dữ liệu vào bảng — quá hạn chế: muốn thêm cái mới phải thêm cột và redo cả cấu trúc; graph database thì chỉ việc gắn thêm một item, một property, một relationship.

## Dựng ontology: top-down, bottom-up và bài học expert systems   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s6]

Hai cách tiếp cận:

- **Top-down**: mời experts ngồi phân tích domain — ta có gì? Purchase orders, customers, customer representatives — rồi cấu trúc chúng: properties, relationships.
- **Bottom-up**: từ các tương tác thực tế (ví dụ customer reactions) — cái gì customer dính tới? — thêm entities, relationships và thông tin đó vào ontology/graph dần dần.

Cách top-down mô hình đúng cái thời expert systems thập niên '80s: cả thế giới tưởng symbolic AI là con đường của AI, công ty mọc lên, hàng triệu đô đổ vào (Nhật có dự án future world cuối thập niên '80s; con trai diễn giả học tiếng Nhật vì các hệ này). Nhưng chúng **không scale** → AI winter. Neural networks xuất hiện từ thập niên '60s mà không scale vì thời đó chưa có Nvidia — hãng đang bận làm GPU cho game — cho tới khi ai đó chuyển GPU sang neural networks.

## Tái dùng taxonomy có sẵn   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s7]

Không phải chế lại bánh xe: đã có taxonomy người ta làm 15–20 năm — **schema.org** (cả một bộ terms và relationships), **FOAF** (Friend of a Friend, model mạng xã hội), **Dublin Core** (nỗ lực sớm tạo terms mô tả research papers, books), và **DBpedia** — Wikipedia dựa trên ontology này: tìm kiếm trên Wikipedia là tra trong graph database khổng lồ. "Take advantage of these things that already exist."

## RDFS và OWL: suy luận và ràng buộc   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s8]

Nghĩ về ontology như một **graph data structure**; RDFS và OWL là các công nghệ bổ trợ nằm **bên cạnh graph**, cho áp quyền và suy luận:

- **RDFS domain/range**: khai báo `teaches` có domain là `teacher`, range là `student`. Khi văn bản nói "Bob teaches Scooter", hệ suy ra Bob là teacher (và nếu khai báo "all teachers are persons" thì Bob là person); Scooter là student — thông tin mới được thêm vào hệ mà không nằm trong dữ liệu gốc.
- **OWL transitive property**: `ancestor` bắc cầu — Sue là ancestor của Mary, Mary là ancestor của Ann ⇒ Sue là ancestor của Ann, dù cặp Sue–Ann không có sẵn trong graph.
- **OWL functional property**: nghĩa là "chỉ một" — `has father` là functional: mỗi người chỉ có một father. Nếu nói "Bob là father của Jim" và "BB là father của Jim", suy luận ra Bob và BB là **cùng một cá nhân** — đây là một ràng buộc (constraint).

Các derivation và constraint này không nằm trong graph — chúng nằm ở bên cạnh, và (như sẽ thấy) giúp kiểm soát agent.

## Agent, vòng lặp và cách vòng lặp hỏng   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s9]

Mọi người đang nói về agents và loops. Loop không mới: thời thập niên 60 người ta cãi Fortran hay COBOL tốt hơn, rồi **Bohm và Jacopini (1966)** phát biểu: các ngôn ngữ không khác nhau thật sự nếu có đủ ba thứ — **sequence** (A, B, C), **conditionals** (if-then) và **loop**. Có đủ ba thứ, ngôn ngữ là **Turing complete**: tính được bất cứ thứ gì có thể tính được (theo Alan Turing). Agentic AI hôm nay có loops — mảnh cuối cùng của phương trình đó.

Danger của loop: nó có thể **break** (lập trình viên ai cũng từng dính infinite loop — "not good"), nó có thể **drift** khi các agent bắt đầu nói chuyện với nhau, "things go off the rails", và nó **tốn tiền** — token counts crank up khi loop chạy tiếp. Diễn giả cho rằng ta đang quay về thế giới expert systems — phần symbolic của toàn bộ câu chuyện.

## Vòng tool use của Claude với ontology validator   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s10] ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s11]

Demo bằng code Claude agent — một vòng `while true` Python kinh điển:

1. Gửi cho model prompt + tool; **LLM không tự làm được gì** — nó chỉ đưa ra từ tiếp theo với xác suất cao. Cho nó tool, nó dựng tham số và trả lời: "tôi không chạy được tool này, nhưng đây là call anh cần thực hiện".
2. Đoạn code đọc **stop reason**: LLM dừng vì một lý do; nếu reason là **tool use** → lúc đó mình đi thực hiện tool (`get tool` lấy response đang formulate parameters và trigger action).
3. Sau khi tool chạy — **đây là chỗ ontology vào** (đoạn "in red" trong demo): kết quả của tool được đưa vào dạng validator dùng được, validator hoạt động với **các ontology về domain**, và từ đó phán được response của LLM có reasonable hay không.
4. Kết quả hợp lý → dùng. Không hợp lý → quay lại LLM ("cái này không chạy") hoặc **human in the loop**. Ý tưởng là **surround the input with checks**.

Kèm Pydantic: Python là ngôn ngữ không có kiểu (`x = 20`, `x = hello` — không vấn đề); Pydantic thêm typing. Công thức: **"Pydantic at the door, ontology at the ledger"** — kiểm types với Pydantic, rồi kiểm **results** với ontology. Và agent nên cố **không có side effects** — không tự chạy đi đổi thứ gì trong database; muốn đổi thì chạy qua ontology trước, chắc chắn nó hợp lệ rồi hẵng.

## Lỗi ontology bắt được mà tiếng Anh không   ^[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley#s12]

Các logical constructs của OWL (functional, disjoint properties) bắt được các lỗi mà văn bản tiếng Anh viết rất đau:

| Lỗi | Ontology bắt thế nào |
| --- | --- |
| **Refund lần hai trên cùng order** | ràng buộc: một order chỉ được refund một lần — "very tricky" để chặn bằng tiếng Anh |
| **Payout gửi cho support desk thay vì buyer** | **disjoint property**: `customer` và `support rep` là hai thực thể riêng biệt |
| **Giá trị "probably shipped"** | chỉ định status phải thuộc tập giá trị cụ thể: **paid, shipped, hoặc refunded — nothing else** |

Trong thế giới pure text, cái này "get funky" vì LLM probabilistic và trả về "crazy stuff". Điểm rút ra: dùng một **reasoner dựng trên ontology** để giữ LLM đi đúng đường — guardrails để giữ nó honest, và guardrails ở đây chính là các công nghệ hỗ trợ RDFS và OWL.

(Bạn bè cuối talk: liên hệ coyle@berkly — chữ trong transcript, rõ ràng là lỗi chép của coyle@berkeley; website codesupreme.ai, đặt theo album *A Love Supreme* của John Coltrane.)

## Liên kết

- [[#Bài nói, diễn giả và triết lý học]] **EXAMPLE_OF** → [[#Lỗi ontology bắt được mà tiếng Anh không]] — ba lỗi mở đầu talk chính là ba lỗi được phân tích và bắt bằng ontology ở cuối talk
- [[#Hai dòng gốc: agents và ontologies]] **PREREQUISITE_OF** → [[#Neurosymbolic: probabilistic bên trong, logic bên ngoài]] — neurosymbolic là sự hội tụ của đúng hai dòng gốc agents và ontology
- [[#Neurosymbolic: probabilistic bên trong, logic bên ngoài]] **PREREQUISITE_OF** → [[#RDFS và OWL: suy luận và ràng buộc]] — logic bên ngoài cần các công nghệ bổ trợ RDFS/OWL mới thực hiện được suy luận và ràng buộc
- [[#Dựng ontology: top-down, bottom-up và bài học expert systems]] **CONTRASTS_WITH** → [[#Tái dùng taxonomy có sẵn]] — tự dựng ontology đối lập với dùng sẵn taxonomy của người khác ("don't have to reinvent the wheel")
- [[#Lỗi ontology bắt được mà tiếng Anh không]] **EXAMPLE_OF** → [[#RDFS và OWL: suy luận và ràng buộc]] — ba lỗi được bắt đúng bằng các property của OWL (functional, disjoint, tập giá trị)
- [[#Vòng tool use của Claude với ontology validator]] **USES** → [[#RDFS và OWL: suy luận và ràng buộc]] — validator hoạt động với các ontology về domain để phán kết quả reasonable
- [[#Agent, vòng lặp và cách vòng lặp hỏng]] **EXPLAINS** → [[#Vòng tool use của Claude với ontology validator]] — vòng lặp có thể break/drift/tốn tiền nên phải bọc validator quanh vòng tool use

## Key Takeaways

- Lỗi của agent (refund đôi, payout sai người, trạng thái bịa) là triệu chứng của một lớp thiếu: ontology hình thức **ngoài** model — prompt engineering không đóng được lỗ hổng đó.
- Ontology = typed entities + relationships + constraints, chuẩn cũ mà tốt: RDFS (domain/range) và OWL (transitive, functional, disjoint); suy luận và ràng buộc nằm bên cạnh graph.
- Dựng theo top-down (experts phân tích domain) hoặc bottom-up (thêm dần từ tương tác thật); tái dùng taxonomy sẵn có (schema.org, FOAF, Dublin Core, DBpedia) trước khi tự chế.
- Vòng tool use: LLM chỉ đề xuất call (stop reason = tool use), tool chạy, rồi validator theo ontology phán reasonable — không hợp thì quay lại LLM hoặc human in the loop; "Pydantic at the door, ontology at the ledger"; agent nên không side effects.
- Loop = mảnh Turing-complete, nhưng có thể break, drift và đốt token — vì vậy cần guardrail logic.

## Liên quan

- [[graphrag-tong-quan]] — cùng coi ontology/graph là entity + relationship + property; bài này đi tiếp ở góc dùng nó làm guardrail cho agent
- [[ai-knowledge-graph-generator]] — công cụ dựng graph từ văn bản theo kiểu bottom-up (trích SPO bằng LLM), cùng chủ đề xây ontology/graph
- [[ai-coding-agents/trusted-agent-environment]] — cùng chủ đề guardrails quanh agent (kiểm chứng thay vì hướng dẫn bằng văn xuôi)

## Nguồn

- [[why-agentic-systems-need-ontologies-frank-coyle-uc-berkeley]] (silver) — https://www.youtube.com/watch?v=Sir59K8ZDPU&t=141s
