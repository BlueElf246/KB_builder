---
question: "Mỗi khi muốn dev một tính năng mới thì làm theo kế hoạch nào (blueprint: SDD + vòng lặp constitution → tầng 1, 2, 3)?"
asked: 2026-12-01
topics: [ai-coding-agents]
based_on:
  - ai-coding-agents/spec-driven-development#Vòng lặp 4 pha  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Constitution  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Áp dụng cho dự án có sẵn  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Lỗi thường gặp  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Best practices  (2026-11-25)
  - ai-coding-agents/sdd-tools-and-workflows#Quy trình với Claude Code  (2026-12-02)
  - ai-coding-agents/sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Tháp niềm tin  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Thay comment bằng lint rule  (2026-12-02)
  - ai-coding-agents/vaccine-dataplatform-constitution#Constitution  (2026-11-26)
  - ai-coding-agents/vaccine-dataplatform-constitution#Constitution: Sửa constitution  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-implementation#Tasks  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-implementation#Precheck  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-implementation#Kiểm tra cuối  (2026-11-26)
  - ai-coding-agents/vaccine-tang-1-codebase#Mục tiêu và nguyên tắc  (2026-11-27)
  - ai-coding-agents/vaccine-tang-1-codebase#6. Lộ trình tầng 1  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#Mục tiêu và nguyên tắc  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#4. Ba chỗ chạy  (2026-11-27)
  - ai-coding-agents/vaccine-tang-2-lint-ci#6. Lộ trình tầng 2  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#Tầng 3 làm gì  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#5. Phải để cho người  (2026-11-27)
  - ai-coding-agents/vaccine-tang-3-verification#6. Nối vào vòng lặp  (2026-11-27)
  - ai-coding-agents/case-study-kb-clipper-vong-lap#Bốn lớp của clipper  (2026-12-02)
  - ai-coding-agents/case-study-kb-clipper-vong-lap#Báo động giả của bộ kiểm  (2026-12-02)
  - ai-coding-agents/case-study-kb-clipper-vong-lap#Bài học  (2026-12-02)
  - ai-coding-agents/case-study-kb-clipper-vong-lap#Áp lại cho công cụ khác  (2026-12-02)
---

# Blueprint: dev một tính năng mới

**Mỗi tính năng mới đi qua 4 pha của SDD (specify → plan → tasks → implement), có người review ở mỗi ranh giới pha.
Phần implement dựng theo tầng: tầng 1 làm sẵn hàm đúng, tầng 2 chặn bằng lint, tầng 3 chạy thật rồi so với nguồn.
Mỗi bug tìm được quay lại thành một kiểm tra tất định, rồi ghi "Kiểm bởi: …" vào constitution.**

Blueprint ghép hai nguồn trong gold:
- **Quy trình:** SDD và Spec Kit.
- **Cách dựng và giữ chất lượng:** tháp niềm tin, ba draft tầng 1/2/3 của repo `poc`, và case study clipper (lần duy nhất vòng lặp này đã chạy hết trong vault).

```mermaid
flowchart TD
  C0["Pha 0: constitution<br/>(một lần cho repo)"] --> S["Pha 1: specify + clarify"]
  S -->|người review| P["Pha 2: plan + checklist"]
  P -->|người review| T["Pha 3: tasks + analyze"]
  T -->|người review| I1["Pha 4a: tầng 1<br/>hàm dùng chung, unit test"]
  I1 --> I2["Pha 4b: tầng 2<br/>lint + baseline"]
  I2 --> I3["Pha 4c: tầng 3<br/>chạy thật, so với nguồn, chỉ đọc"]
  I3 --> F{"Check không đạt"}
  F -->|"riêng tính năng"| S
  F -->|"cả repo"| D["Xuống tầng 1 hoặc 2 rẻ nhất<br/>giữ check tầng 3 làm lưới"]
  F -->|"cần phán đoán"| J["Mục Chưa quy định"]
  D --> CU["Constitution ghi 'Kiểm bởi: …'"]
  I3 -->|"đạt"| R["Pha 5: review bằng chứng, MR"]
```

## Pha 0: Constitution (một lần cho mỗi repo)

| Việc | Chi tiết |
| --- | --- |
| Cài Spec Kit | `specify init … --integration claude --script ps` (bản 1.4.5 bỏ `--ai`). Tạo `.specify/` và 9 skill `speckit-*` |
| Viết constitution | `/speckit-constitution`, lưu ở `.specify/memory/constitution.md`. Viết **trước** spec đầu tiên |
| Repo có sẵn | Rút ra từ quy ước hiện có, kèm dẫn chứng. Áp SDD cho tính năng mới, giữ nguyên code cũ |
| Mỗi luật | Viết bằng câu EARS. Nhãn **QUY ƯỚC** (code đang theo) hoặc **MỤC TIÊU** (code cũ sửa dần). Có dòng **"Kiểm bởi: …"**, hoặc ghi rõ là việc cần phán đoán |
| Sửa constitution | Qua MR riêng. Luật mới phải kèm dẫn chứng (lỗi đã xảy ra, tài liệu, số đo). MAJOR = bỏ hoặc đổi nghĩa luật; MINOR = thêm luật, hoặc chuyển MỤC TIÊU → QUY ƯỚC; PATCH = sửa câu chữ |

## Pha 1–3: Spec, plan, tasks (mỗi tính năng một thư mục `specs/NNN-ten-tinh-nang/`)

| Pha | Skill | Đầu ra | Lưu ý |
| --- | --- | --- | --- |
| 1. Specify | `/speckit-specify`, rồi `/speckit-clarify` | `spec.md`: user story, acceptance criteria EARS, yêu cầu chức năng và phi chức năng, **out of scope** | Đặc tả hành vi và ràng buộc, không đặc tả cách hiện thực. Dài 1–3 trang, dài hơn thì tách |
| 2. Plan | `/speckit-plan`, rồi `/speckit-checklist` | `plan.md`; có thể thêm `research.md`, `data-model.md`, `contracts/`, `quickstart.md` (như `wms_audit`) | Kiến trúc, data model, contract, thư viện theo luật của constitution |
| 3. Tasks | `/speckit-tasks`, rồi `/speckit-analyze` | `tasks.md`: task nguyên tử, chia theo user story, `[P]` là chạy song song được | Mỗi task có một mục tiêu, đầu vào, đầu ra và **một phép kiểm nghiệm thu** |

Không nhảy từ spec sang code. Hành vi đổi thì sửa spec trước, code sau.

## Pha 4: Implement theo tầng

| Tầng            | Mục tiêu                              | Cách làm                                                                                                                                                                                                                            | Xong khi                                                                                                                |
| --------------- | ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| 1. Codebase     | Đường đúng là đường dễ nhất           | Gom đường xử lý vào **một hàm không gọi mạng**, để chạy thật, test và verification cùng đi qua hàm đó. Chỉ làm những luật mà một hàm, mẫu hoặc cấu hình làm thay được; luật nào không làm được thì ghi rõ và đẩy sang tầng 2 hoặc 3 | Có unit test chạy local cho từng luật mà hàm cưỡng chế                                                                  |
| 2. Lint, CI     | Chặn những chỗ đi vòng qua hàm tầng 1 | Lint những gì đọc được từ kết quả. **Ratchet**: vi phạm cũ vào baseline, chỉ vi phạm mới làm fail, baseline chỉ được giảm. Thông báo lỗi ghi mã luật, file:dòng và cách sửa. Nhanh, không cần môi trường thật                       | Chạy ở 3 chỗ: hook agent sau Edit/Write (có lợi nhất), pre-commit, CI. Ban đầu chỉ báo một thời gian, sau mới chặn thật |
| 3. Verification | Code đúng chưa chắc kết quả đã đúng   | Chạy thật, so với nguồn gốc, kiểm bất biến; **không sửa gì**. Ghi bằng chứng (`checks/precheck.md`, `run-usN.md`, `final.md`)                                                                                                       | Mọi check đạt; ghi rõ check nào "đạt nhưng chưa thực sự được kiểm" vì thiếu dữ liệu                                     |

Việc phải để cho người: so với hệ thống không có quyền đọc, so với màn hình nghiệp vụ, những nhánh dữ liệu môi trường thử không có (gợi ý: sinh dữ liệu giả đủ các nhánh rồi chạy cùng bộ check).

## Vòng lặp khi gặp bug

1. Lưu input gây lỗi vào fixture, viết test tái hiện lỗi.
2. Hỏi: lỗi của riêng tính năng hay của cả repo?
   - **Riêng tính năng:** sửa spec / contract.
   - **Cả repo:** sửa ở tầng rẻ nhất (1 hoặc 2), giữ check tầng 3 làm lưới an toàn.
   - **Cần phán đoán:** ghi vào mục "Chưa quy định".
3. Constitution ghi "Kiểm bởi: …". Khi một luật đã có lint hoặc check và baseline về 0 thì chuyển MỤC TIÊU → QUY ƯỚC.
4. Kiểm chứng test: gỡ bản sửa ra, xem test có fail không.
5. Bộ kiểm cũng có bug (báo động giả): sửa check, **không nới luật**.

> [!warning] Không thêm chữ thay cho kiểm tra
> Mỗi lần sửa agent phải thành một kiểm tra tất định, không phải thêm một dòng vào rules hay `AGENTS.md`. Chữ thì không cưỡng chế được.

## Pha 5: Review và merge

- Người review ở mọi ranh giới pha. Để agent đi từ prompt tới PR đã merge mà không ai review là vibe coding đội lốt.
- Review chủ yếu là xem bằng chứng của tầng 3 (bảng kết quả check), không đọc lại từng dòng code.
- Commit và PR dẫn tới spec, ví dụ `refs specs/004-magic-link/spec.md`.

## Checklist mỗi tính năng

| # | Việc | Bằng chứng |
| --- | --- | --- |
| 1 | Constitution đã có, đã đọc | `.specify/memory/constitution.md` |
| 2 | Spec có EARS và out of scope, đã clarify, đã review | `specs/NNN-…/spec.md` |
| 3 | Plan và tasks đã review, đã chạy analyze | `plan.md`, `tasks.md` |
| 4 | Tầng 1: hàm dùng chung + unit test | test pass |
| 5 | Tầng 2: lint + baseline + hook agent | 0 vi phạm mới |
| 6 | Tầng 3: verification so với nguồn | `checks/*.md` |
| 7 | Mỗi bug thành fixture + test, nơi sửa đã phân loại, constitution có "Kiểm bởi" | test hồi quy |
| 8 | MR dẫn tới spec, kèm bằng chứng check | mô tả MR |

## Chỗ gold không ghi

- **Thứ tự giữa tasks và việc dựng tầng 1–3.** Ở `wms_audit`, tầng 1–3 được viết sau, thành draft riêng cho cả repo. Ở clipper, các tầng được dựng lại sau hai vòng spot check tay. Gold không có lần nào đưa tầng 1–3 vào ngay `plan.md` / `tasks.md` của một spec.
- **Mẫu `plan-template.md` của Spec Kit có chỗ cho tầng 1–3 hay không.** Gold chỉ ghi Spec Kit tạo ra các template.
- **Kết quả đo khi áp đủ ba tầng trên repo dữ liệu.** Ba draft của `poc` chưa duyệt, chưa chạy. Chỉ clipper có số đo (174/174 trang đạt, 30 test).

Bronze nên bổ sung: spec, plan, tasks và kết quả check của tính năng đầu tiên chạy theo blueprint này.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Khi giao AI viết phần lớn code, cần một quy trình để AI làm đúng điều mình muốn, và để mỗi lỗi chỉ xảy ra một lần. Blueprint này là quy trình đó: viết rõ yêu cầu trước, rồi làm sao cho máy tự kiểm thay vì dặn bằng lời.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| SDD | Cách làm phần mềm trong đó bản đặc tả là nguồn sự thật |
| Spec | Bản mô tả tính năng: làm gì, không làm gì, thế nào là đạt |
| EARS | Mẫu câu để viết yêu cầu kiểm được, ví dụ "Hệ thống phải ghi lại mọi lần đăng nhập" |
| Constitution | Bộ luật chung của cả dự án |
| Spec Kit | Bộ công cụ của GitHub, cài thành các lệnh `speckit-*` cho Claude |
| Tầng 1 | Làm sẵn "công cụ đúng"; dùng công cụ là tự đúng luật |
| Tầng 2 (lint) | Máy đọc code và chặn chỗ sai trước khi đưa lên |
| Baseline | Sổ ghi lỗi cũ đã biết; máy chỉ báo lỗi mới, và sổ chỉ được ngắn đi |
| Tầng 3 (verification) | Chạy thật rồi đối chiếu kết quả với nguồn gốc |
| Fixture | Mẫu dữ liệu gây lỗi được lưu lại để thử lại mãi về sau |
| MR / PR | Gói thay đổi code gửi đi để duyệt |

### Từng bước bằng lời thường

1. **Một lần cho dự án:** viết bộ luật chung. Mỗi luật ghi rõ máy kiểm nó bằng cách nào.
2. **Viết yêu cầu:** tính năng làm gì, không làm gì, thế nào là đạt. Để AI hỏi lại chỗ mơ hồ, rồi người duyệt.
3. **Lập kế hoạch và chia việc nhỏ.** Mỗi việc có một cách nghiệm thu. Người duyệt trước khi làm.
4. **Làm sẵn công cụ đúng** để AI dùng là tự đúng.
5. **Đặt máy chặn** đường đi vòng. Lỗi cũ ghi sổ, chỉ chặn lỗi mới.
6. **Chạy thật và đối chiếu** với nguồn gốc để bắt lỗi mà đọc tay bỏ sót. Bước này chỉ xem, không sửa gì.
7. **Gặp lỗi:** lưu lại mẫu gây lỗi, rồi hỏi đó là lỗi riêng tính năng hay lỗi chung. Lỗi riêng thì sửa yêu cầu. Lỗi chung thì thêm vào công cụ hoặc máy chặn. Cần người quyết thì ghi lại để quyết sau.
8. **Duyệt cuối:** người duyệt xem bằng chứng kiểm tra, không đọc lại từng dòng code.

## Dựa trên
- [[spec-driven-development#Vòng lặp 4 pha]] — 4 pha, nội dung spec, plan, tasks, review ở ranh giới pha
- [[spec-driven-development#Constitution]] — luật cấp dự án, EARS, nơi lưu
- [[spec-driven-development#Áp dụng cho dự án có sẵn]] — rút constitution từ quy ước hiện có, áp cho tính năng mới
- [[spec-driven-development#Lỗi thường gặp]] — không đặc tả cách hiện thực, sửa spec trước, vibe coding đội lốt
- [[spec-driven-development#Best practices]] — `specs/NNN-…/`, constitution trước, spec 1–3 trang, out of scope, dẫn spec trong PR
- [[sdd-tools-and-workflows#Quy trình với Claude Code]] — các bước và người làm gì ở mỗi bước
- [[sdd-tools-and-workflows#Cập nhật Spec Kit 1.4.5]] — lệnh `specify init`, 9 skill `speckit-*` và thời điểm dùng
- [[trusted-agent-environment#Tháp niềm tin]] — tầng 1 và 2 tất định, giới hạn agent
- [[trusted-agent-environment#Thay comment bằng lint rule]] — mỗi lần sửa agent thành kiểm tra tất định
- [[vaccine-dataplatform-constitution#Constitution]] — nhãn QUY ƯỚC / MỤC TIÊU
- [[vaccine-dataplatform-constitution#Constitution: Sửa constitution]] — dẫn chứng, cách máy kiểm, MAJOR/MINOR/PATCH
- [[sdd-wms-audit-implementation#Tasks]] — tasks theo user story, `[P]`, tài liệu đi kèm spec
- [[sdd-wms-audit-implementation#Precheck]] — ghi bằng chứng precheck
- [[sdd-wms-audit-implementation#Kiểm tra cuối]] — notebook đối soát làm bằng chứng cuối
- [[vaccine-tang-1-codebase#Mục tiêu và nguyên tắc]] — đường đúng là đường dễ nhất, luật không làm được thì đẩy tầng khác
- [[vaccine-tang-1-codebase#6. Lộ trình tầng 1]] — unit test, "Kiểm bởi"
- [[vaccine-tang-2-lint-ci#Mục tiêu và nguyên tắc]] — ratchet, thông báo lỗi chỉ cách sửa, nhanh
- [[vaccine-tang-2-lint-ci#4. Ba chỗ chạy]] — hook agent, pre-commit, CI
- [[vaccine-tang-2-lint-ci#6. Lộ trình tầng 2]] — chỉ báo trước rồi chặn, MỤC TIÊU → QUY ƯỚC
- [[vaccine-tang-3-verification#Tầng 3 làm gì]] — chạy thật, không sửa, tạo bằng chứng cho review
- [[vaccine-tang-3-verification#5. Phải để cho người]] — việc máy chưa làm được, dữ liệu giả đủ nhánh
- [[vaccine-tang-3-verification#6. Nối vào vòng lặp]] — phân loại bug và nơi sửa
- [[case-study-kb-clipper-vong-lap#Bốn lớp của clipper]] — một hàm chung cho chạy thật, test, verification
- [[case-study-kb-clipper-vong-lap#Báo động giả của bộ kiểm]] — sửa check, không nới luật
- [[case-study-kb-clipper-vong-lap#Bài học]] — kiểm chứng test bằng gỡ bản sửa, baseline chỉ rút ngắn
- [[case-study-kb-clipper-vong-lap#Áp lại cho công cụ khác]] — 5 bước áp lại vòng lặp

## Câu hỏi liên quan
- [[vong-lap-constitution-code-verification]] — vòng lặp constitution → code → verification chi tiết cho repo `poc`
- [[sdd-so-voi-thap-niem-tin]] — SDD và tháp niềm tin giống, khác nhau ở đâu
- [[thap-niem-tin-tung-tang]] — từng tầng của tháp niềm tin
