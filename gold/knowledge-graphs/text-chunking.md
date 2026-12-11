---
topic: knowledge-graphs
sources: [text-chunking#s1]
updated: 2026-12-09
---

# Text chunking

Cách chia nhỏ tài liệu để dựng embedding: bốn chiến lược — splitting, hierarchical, sentence, semantic. Chunking là bước đầu của mọi lexical graph vì node chunk chính là đơn vị nhúng và truy xuất.

## Chunking là gì ^[text-chunking#s1]

Tài liệu dài bao nhiều chủ đề nố tiếp nhau (đôi khi có tham chiếu) nên cần chia thành các mảnh nhỏ, gọn ngữ nghĩa, mỗi mảnh tập trung một chủ đề. Việc này gọi là *chunking*.

## Bốn chiến lược chunking ^[text-chunking#s1]

| Chiến lược | Cách làm |
| --- | --- |
| **Splitting** | Chia đều theo ký tự hoặc token, có thể có phần chồng lấn (overlap). Thường dùng 250–500 token với overlap 50–100 token |
| **Hierarchical Document Chunking** | Chia theo ranh giới ngôn ngữ của tài liệu: chương, mục, đoạn |
| **Sentence Chunking** | Chia thành từng câu |
| **Semantic Chunking** | Chia thành câu, nhúng, rồi cắt ở ranh giới nơi khoảng cách vector vượt một ngưỡng |

## Liên kết

- [[#Bốn chiến lược chunking]] **DETAILS** → [[#Chunking là gì]] — bốn chiến lược là cách thực hiện khái niệm chunking

## Key Takeaways

- Chọn kích thước theo nhu cầu: chunk quá lớn thì embedding nhiễu; quá nhỏ thì thiếu ngữ cảnh.
- Splitting là cách đơn giản nhất; hierarchical/sentence/semantic giữ được ranh giới nghĩa.

## Liên quan

- [[lexical-graph-patterns]] — các pattern xây graph từ chính các chunk này

## Nguồn

- [[text-chunking]] (silver) — https://graphrag.com/guides/chunking
