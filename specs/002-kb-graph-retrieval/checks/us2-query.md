# Truy vấn thử trên vault thật (T026)

Chạy ngày 2026-12-08, tham số mặc định (`seeds` 5, `depth` 2, `limit` 15, `DEFAULTS` trong `retrieve.py` chưa chỉnh),
model MiniLM, tất cả trong một tiến trình (giống `kb_retrieve` qua MCP).

## Thời gian (SC-002: truy vấn < 2 s)

| Bước | Thời gian |
| --- | --- |
| Nạp model (một lần mỗi tiến trình) | 2,04 s |
| Nạp graph + 3.208 vector từ `.db` (một lần) | 1,04 s |
| Mỗi truy vấn, lần 1 | 2,41 – 3,31 s |
| Mỗi truy vấn, lần 2 (cùng tiến trình) | 2,17 – 2,93 s |

**SC-002 chưa đạt**: mỗi truy vấn 2,2–3,3 s. Chưa đo tách bước nào tốn nhất; nghi phần so cosine bằng Python thuần
trên 3.208 × 384 số và đọc nội dung bài qua `/mnt/c`. Nay đã có `numpy` (đi kèm fastembed), có thể dùng cho cosine.

Mọi câu chạy hai lần cho cùng `Result`: FR-009 ✅.

## Kết quả từng câu

| Câu                                                      | `kind`       | Đánh giá                         | Ghi chú                                                                                                                                                                                                                                                                                                                                                                                                    |
| -------------------------------------------------------- | ------------ | -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Q1 "Mỗi khi dev tính năng mới thì làm theo kế hoạch nào" | —            | **kém**                          | 0/26 heading của `serving/blueprint-dev-tinh-nang-moi.md` có trong kết quả. 5 điểm vào đều lệch: `data-engineering-described`, `transformations`, `owm-one-call-api-4-0#Phân trang…`, `wms-audit-log-solution-design`, `sdd-wms-audit-plan#Research: R1`. Câu này rút gọn từ câu hỏi của trang serving (bỏ "blueprint: SDD + vòng lặp constitution → tầng 1, 2, 3"), nên `eval` với câu đầy đủ có thể khác |
| Q2 "SDD khac thap niem tin the nao" (không dấu)          | comparison   | khá                              | Điểm vào đúng: `trusted-agent-environment#Tháp niềm tin`, `spec-driven-development#SDD và waterfall`; mở rộng kéo được `SDD, TDD và BDD`, `SDD và vibe coding`, `Best practices`, `Leo thang niềm tin`. Không dấu vẫn khớp có dấu: FR-011 ✅. Nhiễu: `dbx-skew-and-spill#No skew or spill`, `REQ-004 Nhập khác, xuất khác`, `Transformation là gì và khác query thế nào`                                    |
| Q3 "zzzz khong co trong vault"                           | —            | **không đạt kỳ vọng quickstart** | Kỳ vọng `no_entry_point`, thực tế `ok` với 15 heading không liên quan. "khong co" khớp FTS "không có"; cosine của MiniLM với đoạn không liên quan vẫn 0,31–0,39 > `min_cos` 0,30                                                                                                                                                                                                                           |
| Q4 "GraphRAG khác baseline RAG như thế nào"              | comparison   | tốt                              | Top 5 đều là `graphrag-tong-quan` (`Cách GraphRAG hoạt động`, `GraphRAG so với baseline RAG`, `GraphRAG là gì`, `Ý chính`, `Neo4j…`), `GraphRAG so với agentic RAG` qua CONTRASTS_WITH. Nhiễu: 3 điểm vào chỉ khớp chữ "khác"                                                                                                                                                                              |
| Q5 "Auto Loader schema evolution hoạt động ra sao"       | how_it_works | tốt                              | Cả 15 heading về Auto Loader / schema evolution trong `databricks-docs`                                                                                                                                                                                                                                                                                                                                    |
| Q6 "Rule P75 lead time nhà cung cấp tính thế nào"        | —            | tốt                              | 14/15 thuộc `supplier-leadtime-build` / `supplier-leadtime-booking`; 1 nhiễu `owm-one-call-api-4-0#Nguồn cảnh báo thời tiết quốc gia` (bị cắt, 7.462 ký tự)                                                                                                                                                                                                                                                |

## Nguyên nhân nhìn thấy được (chưa đo bằng `eval`)

1. **Từ phổ biến tiếng Việt chiếm điểm vào FTS.** Câu hỏi được nối bằng OR, mỗi âm tiết là một token; "khác", "không",
   "có", "mỗi", "khi", "theo", "thế", "nào" khớp hàng trăm section và vẫn lọt top 5 điểm vào. `min_fts` 0,01 không
   chặn được.
2. **Ngưỡng `min_cos` 0,30 thấp so với MiniLM.** Đoạn không liên quan vẫn đạt 0,31–0,39; đoạn đúng ở Q4–Q6 đạt
   0,63–0,82.
3. **Điểm vào nhiễu chiếm chỗ.** Với `seeds` 5 và `max_seeds_per_article` 2, mỗi điểm vào nhiễu đẩy một điểm vào
   đúng ra ngoài, và `blend_ppr` 0,7 làm điểm vào luôn đứng đầu bảng.
4. **Ghi chú hub quá dài.** Hầu hết bài `databricks-docs` có cạnh tới hub, nên ghi chú "bỏ qua cạnh hub của N bài" xuất
   hiện ở gần mọi câu và không giúp gì.

Cả 1–3 thuộc nấc tuning 1 và 2 (research R7). Theo tasks, chỉ chỉnh sau khi có số đo nền `eval` (T030) và người dùng
xác nhận ngưỡng (T032).

## Đo lại 2026-12-09 (T038) — môi trường Windows, `uv` + fastembed

Cùng máy, cùng vault, cùng DB (MiniLM + thân bài 500), `strategy=default`, `limit=25`:

| Bước | Thời gian |
| --- | --- |
| Nạp model (một lần mỗi tiến trình) | 2,58 s |
| Nạp graph + 3.281 vector từ `.db` (một lần) | 0,19 s |
| Kiểm tra `stale` | 0,04–0,05 s |
| **Mỗi truy vấn** | **0,23–0,28 s** |

⇒ **SC-002 đạt trên môi trường này** (mỗi truy vấn 0,25 s < 2 s). Số 2,2–3,3 s ở trên là đo trong **WSL, vault đọc
qua `/mnt/c`** (bảng ghi 2026-12-08); không phải môi trường chạy thật của `kb-tools` trên Windows. Đề xuất ghi rõ
môi trường vào `checks/final.md`.
