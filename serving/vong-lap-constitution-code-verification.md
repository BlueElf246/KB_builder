---
question: "Sau khi có constitution thì chuyển luật thành code (tầng 1, 2), chạy verification, phát hiện bug rồi bổ sung luật — vòng lặp này nên chạy thế nào?"
asked: 2026-11-26
topics: [ai-coding-agents]
based_on:
  - ai-coding-agents/spec-driven-development#Định nghĩa  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Constitution  (2026-11-25)
  - ai-coding-agents/trusted-agent-environment#Tháp niềm tin  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Slide the poteto pyramid  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Thay comment bằng lint rule  (2026-12-02)
  - ai-coding-agents/vaccine-dataplatform-constitution#Constitution: Sửa constitution  (2026-11-26)
  - ai-coding-agents/vaccine-dataplatform-constitution#Dẫn chứng: Guardrail hiện có  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-implementation#Precheck: Chi tiết các điểm  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-implementation#Chạy US1: T011 — chạy tay trên UAT (2026-11-26)  (2026-11-26)
  - ai-coding-agents/vaccine-tang-1-codebase#Mục tiêu và nguyên tắc  (2026-11-27)
  - ai-coding-agents/vaccine-tang-1-codebase#2. Module guardrails  (2026-11-27)
  - ai-coding-agents/vaccine-tang-1-codebase#4. Luật tầng 1 không giải được  (2026-11-27)
  - ai-coding-agents/vaccine-tang-1-codebase#6. Lộ trình tầng 1  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#Mục tiêu và nguyên tắc  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#2. Bộ luật lint  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#4. Ba chỗ chạy  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#5. Ranh giới với tầng 3  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#6. Lộ trình tầng 2  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#Tầng 3 làm gì  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#2. Ba loại check  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#2.B Check constitution  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#3. Chạy lại và ghép cửa sổ  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#6. Nối vào vòng lặp  (2026-11-27)
---

# Vòng lặp constitution → code → verification → sửa

**Vòng lặp đúng, nhưng bug verification tìm ra không nên quay về thành thêm chữ trong constitution.** Bug của cả repo nên thành kiểm tra tất định: hàm chung ở tầng 1 hoặc lint ở tầng 2. Sau đó constitution chỉ ghi "Kiểm bởi: …". Bug riêng một feature thì sửa spec.

Constitution nằm ở tầng prose của tháp niềm tin, và chữ thì không cưỡng chế được.

Nguồn của câu trả lời có hai lớp:
- **Nguyên tắc:** tháp niềm tin và SDD.
- **Cách làm cụ thể cho repo `poc`:** ba bài draft tầng 1, 2, 3 (2026-11-26/27). Đây vẫn là **draft chưa duyệt**: chưa có code, chưa chạy.

## Nguyên tắc (gold)

| Ý | Nội dung | Nguồn |
| --- | --- | --- |
| Constitution là gì | Luật cấp dự án, viết bằng câu EARS; lưu ở `AGENTS.md` hoặc `.specify/memory/constitution.md` | SDD |
| Constitution ở tầng nào | Slide xếp rules, skills, `AGENTS.md` vào tầng **prose** | Tháp |
| Tầng 1, 2 khác prose ra sao | Codebase (API design, kiến trúc, refactoring) và static analysis (lint, type, test, CI) tất định, nằm trong code, buộc agent mặc định làm đúng | Tháp |
| Sửa agent thế nào | **Mỗi lần sửa → một kiểm tra tất định**, hoặc loại bỏ cả loại vấn đề bằng API / kiến trúc; lint rule có thông báo lỗi chỉ nguyên nhân gốc | Tháp |
| Ví dụ tầng 1 + 2 đi cặp | Dune: cấm `useEffect` ngoài API của Dune; cấm import chéo main / renderer bằng lint | Tháp |
| Có bug theo SDD | Sửa spec trước; code sinh lại hoặc chỉnh theo | SDD |
| Luật mới trong constitution repo `poc` | Phải kèm dẫn chứng và **ghi cách máy kiểm tra** (lint, test, CI, quyền), hoặc ghi rõ là việc cần phán đoán | Constitution |

## Vòng lặp cho repo `poc` (theo ba draft)

```mermaid
flowchart TD
  C["Constitution C1–C11<br/>(prose)"] --> T1["Tầng 1: module guardrails<br/>save_table, get_window, join_dim, read_layer"]
  T1 --> T2["Tầng 2: lint L01–L11<br/>hook agent, pre-commit, Jenkins stage Lint"]
  T2 --> RUN["Chạy trên UAT"]
  RUN --> T3["Tầng 3: check A contract,<br/>B constitution K01–K09, C so trước/sau"]
  T3 --> FAIL{"Check KHÔNG ĐẠT"}
  FAIL -->|"Riêng feature"| SPEC["Sửa spec / contract"]
  FAIL -->|"Cả repo"| DOWN["Thêm vào tầng 1 hoặc 2;<br/>giữ check tầng 3 làm lưới an toàn"]
  FAIL -->|"Cần phán đoán"| JUDGE["Mục Chưa quy định / Việc cần phán đoán"]
  DOWN --> CU["Constitution ghi 'Kiểm bởi: …'"]
```

Sơ đồ chỉ vẽ các bước ba draft có ghi. Draft không vẽ thành một sơ đồ chung; mỗi mũi tên lấy từ một mục của draft (xem `## Dựa trên`).

### Mỗi tầng làm gì

| Tầng | Việc | Chạy khi | Ví dụ |
| --- | --- | --- | --- |
| 1. Codebase | Đường đúng là đường dễ nhất: hàm chung làm thay phần luật notebook phải tự nhớ | Lúc viết code | `save_table` gom kiểm trùng khóa (C9), `etl_*`, checksum, hàm ghi (C4); `get_window` bỏ biến `to_date` (C5, C8); `join_dim` bỏ khóa rỗng, kiểm khóa dim duy nhất (C10) |
| 2. Lint / CI | Chặn đi vòng quanh hàm tầng 1; ratchet theo baseline (chỉ fail khi vi phạm mới) | Hook agent ngay sau khi sửa file; pre-commit; Jenkins trước `Validate Bundle` | L03 `<=` với toDate (15 file); L07 ruff `F811`; L08 secret ghi cứng (chặn ngay); L09 thiếu `run_as` (6 file) |
| 3. Verification | Chạy thật rồi kiểm dữ liệu và trạng thái đã deploy; không sửa gì | Sau mỗi lần nạp (loại A), hằng ngày (loại B), khi review MR (loại C) | K04 trùng `primary_checksum`; K05 khóa dim; chạy lại / ghép cửa sổ (C11, biên C5) |

### Luật nào thuộc tầng nào

| Luật | Tầng 1 | Tầng 2 | Tầng 3 |
| --- | --- | --- | --- |
| C1 catalog | `table_path` | L01 | — |
| C2 `config_table` | không giải được (bảng nằm trên Databricks) | — | K01, K02 |
| C3 phân tầng | `read_layer` | L02 (bắt cả SQL chuỗi) | — |
| C4 cách ghi | `save_table` | L05 (bật khi có `save_table`) | K03 |
| C5 khoảng ngày | `get_window`, `filter_window` | L03 | ghép cửa sổ |
| C6 landing Kafka | mẫu pipeline | L10 | K07 |
| C7 secret, `run_as` | `get_secret`, `run_as` cấp target `uat`, mẫu job | L08, L09 | K08 |
| C8 giờ VN | `now_vn`, `today_vn` | L04 | K06 |
| C9 khóa chính | `save_table` (`assert_unique`) | L05 | K04 |
| C10 khóa dim | `join_dim` | L06 | K05 |
| C11 chạy lại | không giải được (cần chạy thật) | — | K09 + chạy lại |

### Bug thật của use-case `wms_audit` và nơi sửa

| Bug | Check bắt được | Sửa ở đâu |
| --- | --- | --- |
| Dim 60 dòng, spec ghi 61 | D2 | Riêng feature → sửa spec SC-003, contract D2 |
| 15 mã kho rỗng ở `lc_dw.dim_warehouse` làm nhân dòng view | W1 → K05 | Cả repo → `join_dim`; C10 ghi "Kiểm bởi: K05" |
| Biến `to_date` che hàm Spark (`TypeError` lần chạy đầu) | Lần chạy đầu lỗi | Cả repo → L07 (`F811`); `get_window` bỏ hẳn biến |
| Bảng fact cũ 37 cột còn sót | So schema thật với `data-model.md` | Cần phán đoán → "Chưa quy định" #8 |
| Token ghi cứng `dim_voucher_code_series_map.py:51` | L08 | Sửa ngay, không baseline |

Quy tắc chuyển giữa các tầng (tầng 3, mục 6):
- Lỗi cả repo mà tầng 1 hoặc 2 bắt được rẻ hơn: chuyển xuống tầng đó, giữ check tầng 3 làm lưới an toàn.
- Lỗi chỉ tầng 3 bắt được: constitution ghi "Kiểm bởi: Kxx".
- Luật có lint (hoặc check) và baseline về 0: chuyển MỤC TIÊU → QUY ƯỚC (bước cuối của lộ trình tầng 2 và tầng 3).

## Hiện trạng

- CI (`Jenkinsfile`) chỉ `bundle validate` và `deploy`; không lint, không test.
- Use-case đã chạy tới tầng 3 bằng tay: notebook đối soát 20 check, 0 không đạt.
- Ba draft chưa duyệt. Chưa bug nào thành kiểm tra tất định trong CI. Bước đầu của từng lộ trình:
  - Tầng 1: chọn nơi đặt `guardrails` (`shared_udf` hay `common/`), đọc bản thật `shared_udf`.
  - Tầng 2: viết `tools/constitution_lint.py` + baseline.
  - Tầng 3: runner `.yml`, chuyển 20 check của `wms_audit` sang.

## Chỗ gold không ghi

- Kết quả thật khi áp ba tầng: số vi phạm giảm, số build bị chặn, bug bị bắt. Draft chỉ ghi số đo hiện tại và số đo sẽ theo dõi.
- Nguồn bên ngoài so sánh trực tiếp SDD với deterministic guardrails / lint-first. Gold chỉ có SDD và tháp niềm tin như hai bài riêng.
- Câu trả lời cho các câu hỏi duyệt ở cuối mỗi draft (Jenkins có Python/Docker không, schema cho bảng kết quả, có đọc prod không…).

Bronze nên bổ sung: bản draft đã duyệt (hoặc biên bản duyệt), và kết quả chạy lint / verification đầu tiên trên repo `poc`.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Khi giao AI viết code, team cần luật chung và cách chắc chắn AI theo luật. Câu hỏi là sau mỗi lần phát hiện sai thì sửa ở đâu để lần sau không sai nữa.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Agent | Chương trình AI tự viết và sửa code |
| Constitution | Bộ luật chung của dự án, viết thành câu chữ |
| Prose | Lời dặn bằng văn bản; AI đọc nhưng không bị ép làm theo |
| Tầng 1 (codebase) | Viết sẵn "công cụ đúng" trong code; dùng công cụ là tự đúng luật. Ví dụ: một hàm ghi dữ liệu tự kiểm trùng |
| Tầng 2 (lint, CI) | Máy đọc code và chặn chỗ sai trước khi đưa lên hệ thống |
| Tầng 3 (verification) | Chạy thật trên dữ liệu thử (UAT) rồi kiểm kết quả có đúng không |
| UAT | Môi trường thử, dữ liệu gần giống thật |
| Baseline | Danh sách lỗi cũ đã biết; máy chỉ báo khi có lỗi mới, và danh sách chỉ được ngắn đi |
| Spec | Bản mô tả yêu cầu của một tính năng |
| Dim | Bảng danh mục (ví dụ danh mục kho) dùng để tra tên, nhãn |

### Từng bước bằng lời thường

1. Viết luật chung ra giấy (constitution) để cả team biết luật là gì.
2. **Tầng 1:** làm sẵn công cụ đúng luật. Ví dụ: một hàm ghi dữ liệu tự từ chối ghi khi mã bị trùng; một hàm tra danh mục tự bỏ mã kho rỗng. AI dùng công cụ này là tự đúng.
3. **Tầng 2:** đặt máy chặn. AI hay người viết đi đường khác thì máy báo lỗi ngay, nói rõ luật nào và phải sửa thế nào. Lỗi cũ được ghi sổ để không chặn cùng lúc mọi thứ; chỉ chặn lỗi mới.
4. **Tầng 3:** chạy thật trên môi trường thử rồi kiểm số liệu: có trùng không, có thiếu dòng không, chạy lại có ra cùng kết quả không.
5. Gặp lỗi thì hỏi: lỗi của riêng tính năng hay của cả hệ thống?
   - Riêng tính năng: sửa bản yêu cầu.
   - Cả hệ thống: thêm vào công cụ (bước 2) hoặc máy chặn (bước 3), rồi ghi vào bộ luật "đã có máy kiểm".
   - Cần người quyết: ghi vào mục chưa quy định.
6. Lặp lại. Bộ luật bằng chữ ngắn dần, phần do máy kiểm tăng dần; khi một luật không còn lỗi cũ thì nâng thành quy ước bắt buộc.

## Dựa trên
- [[spec-driven-development#Định nghĩa]] — có bug thì sửa spec trước
- [[spec-driven-development#Constitution]] — constitution là luật cấp dự án, viết bằng EARS
- [[trusted-agent-environment#Tháp niềm tin]] — tầng 1 và 2 tất định, cùng giới hạn agent
- [[trusted-agent-environment#Slide the poteto pyramid]] — `AGENTS.md` ở tầng prose
- [[trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)]] — tầng 1 cho đường đúng, tầng 2 chặn
- [[trusted-agent-environment#Thay comment bằng lint rule]] — sửa agent thành kiểm tra tất định
- [[vaccine-dataplatform-constitution#Constitution: Sửa constitution]] — luật mới phải ghi cách máy kiểm tra
- [[vaccine-dataplatform-constitution#Dẫn chứng: Guardrail hiện có]] — CI chỉ validate + deploy
- [[sdd-wms-audit-implementation#Precheck: Chi tiết các điểm]] — bảng fact cũ 37 cột, mã kho rỗng nhân dòng
- [[sdd-wms-audit-implementation#Chạy US1: T011 — chạy tay trên UAT (2026-11-26)]] — lỗi `to_date`
- [[vaccine-tang-1-codebase#Mục tiêu và nguyên tắc]] — đường đúng là đường dễ nhất; tầng 2 chặn đường vòng
- [[vaccine-tang-1-codebase#2. Module guardrails]] — 8 hàm và luật mỗi hàm cưỡng chế
- [[vaccine-tang-1-codebase#4. Luật tầng 1 không giải được]] — C2, C11 sang tầng 3; SQL chuỗi sang tầng 2
- [[vaccine-tang-1-codebase#6. Lộ trình tầng 1]] — bước đầu, "Kiểm bởi" trong constitution
- [[vaccine-tang-2-lint-ci#Mục tiêu và nguyên tắc]] — ratchet, thông báo lỗi chỉ cách sửa
- [[vaccine-tang-2-lint-ci#2. Bộ luật lint]] — L01–L11 và số vi phạm hiện có
- [[vaccine-tang-2-lint-ci#4. Ba chỗ chạy]] — hook agent, pre-commit, Jenkins
- [[vaccine-tang-2-lint-ci#5. Ranh giới với tầng 3]] — kiểm tra cần Databricks
- [[vaccine-tang-2-lint-ci#6. Lộ trình tầng 2]] — chuyển MỤC TIÊU → QUY ƯỚC khi baseline về 0
- [[vaccine-tang-3-verification#Tầng 3 làm gì]] — chạy thật, không sửa gì
- [[vaccine-tang-3-verification#2. Ba loại check]] — A contract, B constitution, C so trước/sau
- [[vaccine-tang-3-verification#2.B Check constitution]] — K01–K09
- [[vaccine-tang-3-verification#3. Chạy lại và ghép cửa sổ]] — C11, biên C5
- [[vaccine-tang-3-verification#6. Nối vào vòng lặp]] — phân loại bug, nơi sửa, chuyển check xuống tầng rẻ hơn

## Câu hỏi liên quan
- [[sdd-so-voi-thap-niem-tin]] — SDD và tháp niềm tin giống, khác nhau ở đâu
- [[thap-niem-tin-tung-tang]] — từng tầng của tháp niềm tin
