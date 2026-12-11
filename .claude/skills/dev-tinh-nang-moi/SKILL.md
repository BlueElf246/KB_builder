---
name: dev-tinh-nang-moi
description: Quy trình dev một tính năng mới theo SDD (spec-driven development) — chuẩn lấy từ serving/blueprint-dev-tinh-nang-moi.md. 4 pha specify → plan → tasks → implement với người review ở mỗi ranh giới pha, implement dựng theo tầng (tầng 1 hàm dùng chung + unit test, tầng 2 lint + baseline ratchet, tầng 3 verification chạy thật chỉ đọc), mỗi bug quay lại thành một kiểm tra tất định. Dùng khi người dùng nói dev tính năng, tính năng mới, feature mới, làm chức năng, xây tính năng, thêm tính năng, implement spec, hoặc muốn setup quy trình SDD / Spec Kit / constitution cho một repo — kể cả khi họ không nhắc tới từ "SDD".
---

# Dev một tính năng mới (SDD + ba tầng)

Chuẩn: `serving/blueprint-dev-tinh-nang-moi.md` (tổng hợp từ gold topic `ai-coding-agents`).
Nguyên tắc gốc: **không nhảy từ spec sang code**; hành vi đổi thì sửa spec trước, code sau;
mỗi lần sửa agent phải thành một **kiểm tra tất định** (test, lint, check), không phải thêm chữ
vào rules hay `AGENTS.md` — chữ thì không cưỡng chế được.

Nếu tính năng nằm trong repo `poc` (Databricks transform), mở thêm skill
`building-databricks-transforms` cho phần code; skill này vẫn giữ vai trò quy trình.

## Luồng tổng thể

```
Pha 0 (một lần/repo): constitution
  → Pha 1 specify + clarify   ── người review ──┐
  → Pha 2 plan + checklist    ── người review ──┤  mỗi ranh giới pha đều có người duyệt
  → Pha 3 tasks + analyze     ── người review ──┘
  → Pha 4a tầng 1 (hàm dùng chung + unit test)
  → Pha 4b tầng 2 (lint + baseline)
  → Pha 4c tầng 3 (verification chạy thật, chỉ đọc)
  → Check không đạt → vòng lặp bug → quay lại pha tương ứng
  → Pha 5 review bằng chứng, MR
```

**Người review ở mọi ranh giới pha.** Để agent tự đi từ prompt tới PR đã merge mà không ai
review là vibe coding đội lốt — dừng lại và xin user duyệt trước khi sang pha kế.

## Pha 0: Constitution (một lần cho mỗi repo)

- Cài Spec Kit: `specify init … --integration claude --script ps` (bản 1.4.5 bỏ `--ai`).
  Tạo `.specify/` và 9 skill `speckit-*`.
- Viết constitution **trước** spec đầu tiên bằng `/speckit-constitution`, lưu ở
  `.specify/memory/constitution.md`.
- Repo có sẵn: rút luật từ quy ước hiện có, kèm dẫn chứng. Áp SDD cho tính năng mới,
  giữ nguyên code cũ.
- Mỗi luật: viết bằng câu EARS, gắn nhãn **QUY ƯỚC** (code đang theo) hoặc **MỤC TIÊU**
  (code cũ sửa dần), có dòng **"Kiểm bởi: …"** hoặc ghi rõ là việc cần phán đoán.
- Sửa constitution qua MR riêng, kèm dẫn chứng (lỗi đã xảy ra, tài liệu, số đo).
  MAJOR = bỏ/đổi nghĩa luật; MINOR = thêm luật hoặc MỤC TIÊU → QUY ƯỚC; PATCH = sửa câu chữ.

## Pha 1–3: Spec, plan, tasks (mỗi tính năng một thư mục `specs/NNN-ten-tinh-nang/`)

| Pha | Skill | Đầu ra | Lưu ý |
| --- | --- | --- | --- |
| 1. Specify | `/speckit-specify`, rồi `/speckit-clarify` | `spec.md`: user story, acceptance criteria EARS, yêu cầu chức năng + phi chức năng, **out of scope** | Đặc tả hành vi và ràng buộc, **không đặc tả cách hiện thực**. Dài 1–3 trang, dài hơn thì tách |
| 2. Plan | `/speckit-plan`, rồi `/speckit-checklist` | `plan.md`; có thể thêm `research.md`, `data-model.md`, `contracts/`, `quickstart.md` | Kiến trúc, data model, contract, thư viện theo luật của constitution |
| 3. Tasks | `/speckit-tasks`, rồi `/speckit-analyze` | `tasks.md`: task nguyên tử, chia theo user story, `[P]` là chạy song song được | Mỗi task có một mục tiêu, đầu vào, đầu ra và **một phép kiểm nghiệm thu** |

Sau mỗi pha: trình kết quả cho user review, chờ duyệt rồi mới sang pha kế.

## Pha 4: Implement theo tầng

| Tầng | Mục tiêu | Cách làm | Xong khi |
| --- | --- | --- | --- |
| 1. Codebase | Đường đúng là đường dễ nhất | Gom đường xử lý vào **một hàm không gọi mạng** để chạy thật, test và verification cùng đi qua. Chỉ làm những luật mà một hàm, mẫu hoặc cấu hình cưỡng chế được; luật nào không làm được thì ghi rõ và đẩy sang tầng 2 hoặc 3 | Unit test chạy local cho từng luật hàm cưỡng chế |
| 2. Lint, CI | Chặn chỗ đi vòng qua hàm tầng 1 | Lint những gì đọc được từ kết quả. **Ratchet**: vi phạm cũ vào baseline, chỉ vi phạm mới làm fail, baseline chỉ được giảm. Thông báo lỗi ghi mã luật, file:dòng, cách sửa. Nhanh, không cần môi trường thật | Chạy ở 3 chỗ: hook agent sau Edit/Write (có lợi nhất), pre-commit, CI. Ban đầu chỉ báo một thời gian, sau mới chặn thật |
| 3. Verification | Code đúng chưa chắc kết quả đã đúng | Chạy thật, so với nguồn gốc, kiểm bất biến; **không sửa gì**. Ghi bằng chứng (`checks/precheck.md`, `run-usN.md`, `final.md`) | Mọi check đạt; ghi rõ check nào "đạt nhưng chưa thực sự được kiểm" vì thiếu dữ liệu |

Việc phải để cho người: so với hệ thống không có quyền đọc, so với màn hình nghiệp vụ,
nhánh dữ liệu môi trường thử không có (gợi ý: sinh dữ liệu giả đủ các nhánh rồi chạy cùng bộ check).

Chỗ gold chưa chốt (nói với user khi gặp): thứ tự giữa tasks và việc dựng tầng 1–3 chưa được
ghi trong gold — hai mẫu có sẵn (wms_audit, clipper) đều dựng tầng sau, thành draft riêng.

## Vòng lặp khi gặp bug

1. Lưu input gây lỗi vào fixture, viết test tái hiện lỗi.
2. Phân loại: **riêng tính năng** → sửa spec/contract; **cả repo** → sửa ở tầng rẻ nhất
   (1 hoặc 2), giữ check tầng 3 làm lưới an toàn; **cần phán đoán** → ghi vào mục "Chưa quy định".
3. Constitution ghi "Kiểm bởi: …". Luật nào đã có lint/check và baseline về 0 thì
   chuyển MỤC TIÊU → QUY ƯỚC.
4. Kiểm chứng test: gỡ bản sửa ra, xem test có fail không.
5. Bộ kiểm cũng có bug (báo động giả): sửa check, **không nới luật**.

## Pha 5: Review và merge

- Review chủ yếu là xem **bằng chứng của tầng 3** (bảng kết quả check), không đọc lại từng dòng code.
- Commit và PR dẫn tới spec, ví dụ `refs specs/004-magic-link/spec.md`.
- Không tự commit/push/MR nếu user không yêu cầu.

## Checklist mỗi tính năng (trình cho user khi báo hoàn thành)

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
