# Retrieval Requirements Quality Checklist: kblib theo khung GraphRAG retrievers

**Purpose**: Kiểm chất lượng yêu cầu (không phải kiểm code) của spec 006 — query processor, tầng tóm tắt,
organizer — trước khi sang tasks.
**Created**: 2026-12-11
**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [research.md](../research.md)

**Note**: Custom checklist sinh bởi `/speckit-checklist`. `[x]` = người review xác nhận yêu cầu đã đủ chất
lượng, không có nghĩa là đã implement xong.

## Requirement Completeness

- [x] CHK001 - Các lớp phân loại câu hỏi và ánh xạ sang `strategy`/`kind` có được ghi đủ, gồm cả nhánh mặc định khi không có tín hiệu nào khớp? [Completeness, Spec §US1, §FR-003]
- [x] CHK002 - Thứ tự ưu tiên giữa `kind`/`strategy` người truyền và phân loại tự động có ghi rõ, không mơ hồ? [Clarity, Spec §US1, §FR-004]
- [x] CHK003 - Trách nhiệm của tầng tóm tắt topic (nguồn chữ, ranh giới cắt, dedup) có được ghi thành yêu cầu? [Completeness, Spec §US2, §FR-008, §FR-009]
- [x] CHK004 - Các thao tác của organizer (gộp trùng, đa dạng, đóng gói cha/con, rerank tuỳ chọn) có đủ yêu cầu riêng? [Completeness, Spec §US3, §FR-010, §FR-011]
- [x] CHK005 - Trạng thái bật/tắt mặc định của từng tầng mới có được ghi rõ? [Completeness, Spec §US1, §US3]

## Requirement Clarity

- [x] CHK006 - "Câu hỏi rộng/toàn cục" có được định nghĩa bằng tiêu chí quan sát được thay vì để phán đoán? [Clarity, Spec §FR-003]
- [x] CHK007 - "Trùng nội dung" khi gộp hit có được định nghĩa chính xác? [Clarity, Spec §FR-011]
- [x] CHK008 - Các số baseline dùng làm cổng có ghi rõ nguồn và corpus? [Clarity, Spec §Success Criteria, research R7]
- [x] CHK009 - "Không gọi LLM" giới hạn ở build/query hay cả trong bộ phân loại? [Clarity, Spec §FR-001]

## Requirement Consistency

- [x] CHK010 - FR-014 (không giảm recall bài) và SC-001/SC-003/SC-004 có nhất quán với nhau? [Consistency]
- [x] CHK011 - "Organizer mặc định tắt" có nhất quán với SC-004 "bật không giảm recall bài"? [Consistency, Spec §US3, §SC-004]
- [x] CHK012 - Mặc định `auto` có nhất quán giữa `retrieve`, CLI và MCP? [Consistency, Spec §FR-004, contracts/cli.md]

## Acceptance Criteria Quality

- [x] CHK013 - SC-002 "phân loại đúng ≥ ngưỡng" có ngưỡng cụ thể và tập gắn nhãn? [Measurability, Spec §SC-002, §FR-013]
- [x] CHK014 - SC-001 có thể kiểm được ở chế độ không truyền `kind`/`strategy`? [Measurability, Spec §SC-001]
- [x] CHK015 - Mỗi acceptance scenario của US1 có thể chấm pass/fail? [Acceptance Criteria, Spec §US1]

## Scenario Coverage

- [x] CHK016 - Các kịch bản chính, thay thế (rộng/cụ thể) và không khớp đều được phủ? [Coverage, Spec §US1]
- [x] CHK017 - Kịch bản `global_top = 0` (fallback về `default`) có được phủ? [Coverage, Spec §US2]
- [x] CHK018 - Kịch bản organizer bật/tắt có được phủ cho cả kết quả giống và khác? [Coverage, Spec §US3]

## Edge Case Coverage

- [x] CHK019 - Câu hỏi rỗng/quá dài/tham số sai có được phủ? [Edge Cases, Spec §Edge Cases]
- [x] CHK020 - Hành vi khi graph cũ (`stale`) có được giữ? [Edge Cases, Spec §Edge Cases]
- [x] CHK021 - Cạnh hub và hit trùng nội dung có được phủ? [Edge Cases, Spec §Edge Cases]

## Non-Functional Requirements

- [x] CHK022 - Tất định, offline/không mạng, không LLM có được viết thành NFR kiểm được? [NFR, Spec §FR-001, §SC-005]
- [x] CHK023 - Kỳ vọng thời gian truy vấn có được định lượng? [NFR, Spec §SC-005]
- [x] CHK024 - "Không ghi file nguồn" có được viết thành yêu cầu? [NFR, Spec §Out of Scope]

## Dependencies & Assumptions

- [x] CHK025 - Baseline (34 trang, `limit` 50) và việc mở rộng eval (FR-013) có được ghi thành phụ thuộc? [Dependency, Spec §Assumptions, §FR-013]
- [x] CHK026 - Giả định người gọi vẫn ghi đè được có được ghi rõ? [Assumption, Spec §Assumptions]

## Ambiguities & Conflicts

- [x] CHK027 - Việc luật phân loại không có ngưỡng trong gold có được ghi là quyết định vault, cần kiểm bằng eval? [Ambiguity, research R1]
- [x] CHK028 - Giá trị chưa đo của organizer có được ghi rõ kèm cổng và phương án "Chưa quy định"? [Ambiguity, research R4]

## Notes

- Mark items `[x]` only after review confirms the requirement-quality criterion is satisfied.
- `/speckit-implement` đọc trạng thái checkbox làm cổng, không sửa marker.
- `checklists/requirements.md` là checklist built-in của `/speckit-specify`, có vòng đời riêng.
- Các mục CHK006/CHK027 dễ bị xung đột giữa "đặc tả hành vi" và "đặc tả cách hiện thực": luật phân loại
  trong research R1 là quyết định vault, không phải gold; cần người duyệt.
