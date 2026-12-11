---
doc_id: case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30
title: "Case study — Áp vòng lặp constitution → code → verification cho kb-clipper"
bronze: "bronze/Case study kb-clipper - vong lap constitution code verification 2026-11-30.md"
bronze_sha1: bf91511c5513
source_url: Phiên Claude Code 2026-11-30 (research_space/tools/clipper)
doc_type: note
topic: ai-coding-agents
topics_secondary: [obsidian-claude-workflow]
language: vi
indexed: 2026-11-30
---

# Case study — Áp vòng lặp constitution → code → verification cho kb-clipper

Ghi chép phiên làm việc: dựng lại công cụ clip web của vault theo vòng lặp constitution → tầng 1 → tầng 2 → tầng 3, gồm lỗi spot check tay tìm được, bốn lớp kiểm, ba bug chỉ tầng 3 bắt được, báo động giả của bộ kiểm và số đo trước/sau trên 174 trang docs Databricks.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Case study — Áp vòng lặp constitution → code → verification cho kb-clipper | L12-18 | prose | Ngày 2026-11-30 clip.mjs (Node, Defuddle) clip 174 trang docs.databricks.com ôn đề DE Associate; sau hai vòng spot check tay công cụ được dựng lại theo vòng lặp của trang serving vong-lap-constitution-code-verification, lần đầu chạy thật trong vault. | [[case-study-kb-clipper-vong-lap#Bối cảnh: sửa lỗi bằng spot check tay]] |
| s2 | › Bối cảnh: sửa lỗi bằng spot check tay | L19-40 | prose, table | Vòng 1: tab chỉ còn tab đầu (COPY INTO 12 → 3 khối), callout [!-secondary], 43 file ```markdown, 21 title 'Databricks on AWS', 104 ảnh sai thư mục; vòng 2: ý danh sách lồng thụt thêm một bậc (Defuddle 0.19.6), 6 icon data: bị bỏ. | [[case-study-kb-clipper-vong-lap#Bối cảnh: sửa lỗi bằng spot check tay]] |
| s3 | › Ánh xạ khung vào clipper | L41-53 | table, prose | Bảng 5 lớp: constitution (CONSTITUTION.md), tầng 1 (lib/extract.mjs, patch-defuddle.mjs), tầng 2 (rules.mjs, check.mjs, lint-baseline.json), tầng 3 (verify.mjs), hồi quy (test/); clip, test và verification cùng đi qua một hàm extract(). | [[case-study-kb-clipper-vong-lap#Bốn lớp của clipper]] |
| s4 | › Constitution | L54-60 | prose | 11 luật C1–C11 cho file clip (front matter, title, không mất nội dung, ngôn ngữ code, callout, tab, cấp danh sách, ảnh, icon, HTML sót, trang < 150 từ); luật chưa có máy kiểm vào mục Chưa quy định. | [[case-study-kb-clipper-vong-lap#Constitution 11 luật]] |
| s5 | › Tầng 1 — codebase | L61-70 | prose | Các hàm unfoldTabs, inlineIcons, flattenPrism, codeLangs + relabelFences, fixCallouts, fixTitle, isDocusaurus; patch-defuddle.mjs gắn vào postinstall; sửa riêng site Docusaurus đặt sau điều kiện nhận dạng DOM. | [[case-study-kb-clipper-vong-lap#Tầng 1: codebase]] |
| s6 | › Tầng 2 — lint | L71-83 | prose | 11 rule L01–L11 có thông báo chỉ cách sửa, chạy sau mỗi trang, --strict, chỉ lint file tag clippings; baseline 115 vi phạm cũ (82 khóa), --update-baseline từ chối 8 vi phạm mới; L07 chỉ bắt thụt dư ≥ 2 bậc nên thụt dư 1 bậc lên V06. | [[case-study-kb-clipper-vong-lap#Tầng 2: lint và baseline]] |
| s7 | › Tầng 3 — verification | L84-99 | prose, table | verify.mjs tải lại trang gốc, so V01–V07 (khối code, ngôn ngữ, callout, tab, icon, cấp danh sách, ảnh); lần đầu trên 174 file: 16 không đạt (V01 4, V03 4, V04 6, V06 2). | [[case-study-kb-clipper-vong-lap#Tầng 3: verification]] |
| s8 | › Bug chỉ tầng 3 bắt được | L100-109 | table, prose | Ba bug V01: trang Bundles resources cụt (106 → 12 khối, ô 'comment' khớp mẫu boilerplate, cắt 1.140 phần tử), khối '25' bị coi là cột số dòng (55 → 52), code trong ô bảng vỡ (48 → 36); sửa ở tầng 1 isDocusaurus, flattenPrism và thêm L11. | [[case-study-kb-clipper-vong-lap#Bug chỉ tầng 3 bắt được]] |
| s9 | › Báo động giả của bộ kiểm | L110-121 | prose, table | 5 báo động giả: nbsp trong nhãn tab (V04, 5 trang), câu trùng ở hai độ sâu (V06, 2 trang), ghi chú pháp lý bị bỏ (V03, 2 trang, chấp nhận), L02 bắt gạch dài (5 file), L01 bắt DRD/PDF (32); sửa check, không nới luật. | [[case-study-kb-clipper-vong-lap#Báo động giả của bộ kiểm]] |
| s10 | › Kiểm chứng bộ test | L122-127 | prose | 10 fixture HTML, 30 test; gỡ bản vá Defuddle → 5 test fail (2 test C7, 3 test verification); vá lại → 30/30, file vá giống hệt. | [[case-study-kb-clipper-vong-lap#Kiểm chứng bộ test]] |
| s11 | › Kết quả | L128-140 | table, prose | Bảng trước/sau: lint 0 vi phạm trên 174 trang, verification V01–V06 16 không đạt → 174/174, Bundles resources 12 → 106 khối, 0 → 30 test, baseline 82 khóa; sau đó compile thành topic databricks-docs (2.119 section). | [[case-study-kb-clipper-vong-lap#Kết quả]] |
| s12 | › Bài học | L141-149 | list | 6 bài học: verification phủ trang tay không mở, lint không thấy lỗi markdown trông hợp lệ, bộ kiểm cũng có lỗi, kiểm chứng test bằng gỡ bản sửa, baseline cho dữ liệu không được sửa, sửa riêng site sau điều kiện nhận dạng. | [[case-study-kb-clipper-vong-lap#Bài học]] |
| s13 | › Áp lại cho công cụ khác | L150-156 | list | 5 bước: gom đường xử lý vào một hàm offline, constitution có cột Kiểm bởi, lint cái đọc được từ kết quả và verification cái cần nguồn, mỗi bug một fixture + test, baseline chỉ được rút ngắn. | [[case-study-kb-clipper-vong-lap#Áp lại cho công cụ khác]] |
