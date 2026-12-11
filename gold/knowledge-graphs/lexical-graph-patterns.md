---
topic: knowledge-graphs
sources: [lexical-graph-with-hierarchical-structure#s1-s6, parent-child-lexical-graph#s1-s7, lexical-graph-with-sibling-structure#s1-s6, lexical-graph-with-extracted-entities#s1-s7]
updated: 2026-12-10
---

# Các pattern Lexical Graph: phân cấp, parent-child, sibling, extracted entities

Bốn pattern mở rộng Lexical Graph: giữ cấu trúc tài liệu (phân cấp), đảm bảo ngữ cảnh khi trả chunk nhỏ (parent-child), giữ quan hệ chunk kề nhau (sibling) và thêm thực thể trích xuất vào graph (extracted entities). Cùng node Document/Chunk và quan hệ `PART_OF`, khác nhau ở node/quan hệ bổ sung.

## Context chung

^[lexical-graph-with-hierarchical-structure#s1] Tài liệu có cấu trúc sẵn thì nên lưu cấu trúc đó vào chunk; pattern phân cấp là biến thể của Lexical Graph.

^[parent-child-lexical-graph#s1] Embedding của đoạn dài chứa nhiều chủ đề sẽ nhiễu nên giảm giá trị thông tin; đoạn hẹp hơn cho vector nghĩa nhất hơn. Nếu LLM chỉ nhận một piece quá nhỏ thì thiếu ngữ cảnh — lấy lại đoạn rộng chứa nó. Pattern này là biến thể của Lexical Graph.

^[lexical-graph-with-sibling-structure#s1] Giữ quan hệ chunk kề nhau để có thể truy xuất thêm; pattern là biến thể của Lexical Graph.

^[lexical-graph-with-extracted-entities#s1] Vấn đề lớn nhất của vector search (Basic Retriever, Parent-Child Retriever) là tìm đủ ngữ cảnh để trả lời: ngữ cảnh có thể rải rác nhiều chunk không được tìm thấy. Nối các thực thể thật từ các chunk với nhau và truy xuất các quan hệ đó cùng vector search cho thêm ngữ cảnh về các thực thể mà chunk nhắc tới.

## Sơ đồ graph pattern

^[lexical-graph-with-hierarchical-structure#s2] Pattern phân cấp: Document –PART_OF– Chunk, và Document –HAS_CHAPTER/HAS_SECTION/HAS_SUBSECTION– các node phân cấp.

^[parent-child-lexical-graph#s2] Pattern parent-child: Document –PART_OF– Parent Chunk –HAS_CHILD– Child Chunk.

^[lexical-graph-with-sibling-structure#s2] Pattern sibling: Document –PART_OF– Chunk, chunk đầu –FIRST_CHUNK–, các chunk –NEXT_CHUNK– nhau.

^[lexical-graph-with-extracted-entities#s2] Pattern extracted entities: Document –PART_OF– Chunk, Chunk –HAS_ENTITY– Entity, các Entity nối nhau bằng quan hệ trích xuất.

## Cấu trúc mục

^[lexical-graph-with-hierarchical-structure#s3] ^[parent-child-lexical-graph#s3] ^[lexical-graph-with-sibling-structure#s3] ^[lexical-graph-with-extracted-entities#s3] Mỗi pattern đều có mục **Elements** gồm hai mục con: **Nodes** và **Relationships**.

## Node

^[lexical-graph-with-hierarchical-structure#s4] **Document** node chứa tên tài liệu và nguồn, có thể thêm metadata. **Chunk** node chứa text của chunk và vector embedding, có thể thêm metadata. **Chapter/Section/Subsection** node chứa tên tương ứng, có thể thêm metadata — là ví dụ cho các hệ phân cấp có thể có trong tài liệu.

^[parent-child-lexical-graph#s4] **Document** node (tên + nguồn, có thể thêm metadata) và **Chunk** node (text + vector embedding, có thể thêm metadata).

^[lexical-graph-with-sibling-structure#s4] **Document** node (tên + nguồn, có thể thêm metadata) và **Chunk** node (text + vector embedding, có thể thêm metadata).

^[lexical-graph-with-extracted-entities#s4] **Document** node chứa tên tài liệu và nguồn, có thể thêm metadata. **Chunk** node chứa text dễ đọc của chunk và vector embedding, có thể thêm metadata. **Entity** node chứa tên của entity; có thể thêm mô tả entity và vector embedding (của tên và mô tả), có thể thêm metadata. Entity node có thể có label bổ sung theo prompt trích xuất.

## Relationship

^[lexical-graph-with-hierarchical-structure#s5] `PART_OF` không cần thuộc tính bắt buộc, có thể thêm metadata. `HAS_CHAPTER`, `HAS_SECTION`, `HAS_SUBSECTION` cũng không bắt buộc thuộc tính, có thể thêm metadata — ví dụ cho hệ phân cấp.

^[parent-child-lexical-graph#s5] `PART_OF` và `HAS_CHILD` đều không cần thuộc tính bắt buộc, có thể thêm metadata.

^[lexical-graph-with-sibling-structure#s5] `PART_OF`, `FIRST_CHUNK`, `NEXT_CHUNK` đều không cần thuộc tính bắt buộc, có thể thêm metadata.

^[lexical-graph-with-extracted-entities#s5] `PART_OF` và `HAS_ENTITY` không cần thuộc tính bắt buộc, có thể thêm metadata. `RELATES_TO` là ví dụ minh hoạ: quan hệ giữa các entity có thể có kiểu bất kỳ theo prompt trích xuất, có thể có mô tả, có thể thêm metadata.

## Pattern phân cấp (hierarchical)

^[lexical-graph-with-hierarchical-structure#s6] Khi chunking, ghi lại hệ thống phân cấp của tài liệu.

## Pattern parent-child

^[parent-child-lexical-graph#s6] Chia tài liệu thành chunk lớn (Parent Chunks) rồi chia tiếp thành chunk nhỏ (Child Chunks). Nhúng text của **Child Chunks**; **không cần nhúng Parent Chunks** vì chúng chỉ dùng để sinh câu trả lời, không dùng cho similarity search.

^[parent-child-lexical-graph#s7] Pattern này dùng trong Parent-Child Retriever.

## Pattern sibling

^[lexical-graph-with-sibling-structure#s6] Khi chunking, ghi lại quan hệ kề nhau giữa các chunk.

## Pattern extracted entities

^[lexical-graph-with-extracted-entities#s6] Dựng: dùng LLM trích entity và quan hệ trên các chunk, nạp các triple thu được vào graph.

^[lexical-graph-with-extracted-entities#s7] Pattern này được dùng trong retriever [[rag-retrieval/graphrag-retrievers#Graph-Enhanced Vector Search|Graph-Enhanced Vector Search]].

## Liên kết

- [[#Pattern phân cấp (hierarchical)]] **DETAILS** → [[#Node]] — node phân cấp là bổ sung của node trong pattern
- [[#Pattern parent-child]] **CONTRASTS_WITH** → [[#Pattern phân cấp (hierarchical)]] — parent-child dùng chunk lớn/bé, phân cấp dùng chương/mục
- [[#Pattern sibling]] **DETAILS** → [[#Relationship]] — FIRST_CHUNK/NEXT_CHUNK bổ sung cho PART_OF
- [[#Pattern parent-child]] **PREREQUISITE_OF** → [[#Pattern phân cấp (hierarchical)]] — đều bắt đầu từ Lexical Graph
- [[#Pattern extracted entities]] **DETAILS** → [[#Node]] — Entity node là bổ sung của node trong pattern
- [[#Pattern extracted entities]] **DETAILS** → [[#Relationship]] — HAS_ENTITY bổ sung cho PART_OF; quan hệ giữa các entity kiểu tuỳ prompt trích xuất

## Key Takeaways

- Cả bốn pattern dựng trên Lexical Graph, dùng chung node Document/Chunk và quan hệ `PART_OF`.
- Parent-child: nhúng child, trả parent khi cần ngữ cảnh; hierarchical: giữ chương/mục; sibling: giữ chunk kề; extracted entities: thêm Entity node qua `HAS_ENTITY`, entity nối nhau bằng quan hệ trích xuất.
- Không quan hệ nào bắt buộc thuộc tính; metadata là tuỳ chọn.

## Liên quan

- [[text-chunking]] — cách chia nhỏ tài liệu để dựng các node chunk
- [[rag-retrieval/graphrag-retrievers]] — retriever dùng các pattern này (parent-child, hypothetical questions)
- [[graphrag-tong-quan]] — tổng quan GraphRAG, bối cảnh của lexical graph

## Nguồn

- [[lexical-graph-with-hierarchical-structure]] (silver) — https://graphrag.com/reference/knowledge-graph/lexical-graph-hierarchical-structure
- [[parent-child-lexical-graph]] (silver) — https://graphrag.com/reference/knowledge-graph/lexical-graph-parent-child
- [[lexical-graph-with-sibling-structure]] (silver) — https://graphrag.com/reference/knowledge-graph/lexical-graph-sibling-structure
- [[lexical-graph-with-extracted-entities]] (silver) — https://graphrag.com/reference/knowledge-graph/lexical-graph-extracted-entities/
