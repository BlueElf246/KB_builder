---
topic: ai-coding-agents
sources: [sdd-wms-audit-spec#s1-s16, sdd-wms-audit-data-model#s1-s6, sdd-wms-audit-contract-fact#s1-s4, sdd-wms-audit-contract-dim#s1-s3, sdd-wms-audit-contract-view#s1-s4]
updated: 2026-11-26
---

# Spec, data model và contract — feature audit trail WMS (001-wms-audit-trail)

Bước Specify của use-case SDD cho 3 bảng `vac_dw.fact_wms_audit_log`, `vac_dw.dim_wms_audit_action`, `vac_serving.view_wms_audit_trail_report` (GORIC-3687): spec theo mẫu Spec Kit với 3 user story, FR viết theo EARS, tiêu chí đo được; data model chi tiết từng cột; và 3 contract biến bất biến thành câu SQL kiểm được (F1–F6, D1–D6, V1–V7). Spec được viết trước khi có code và sửa lại theo DRD v11, template Excel 7 cột, và các quyết định Q8, Q11, dim 60 dòng.

## Spec   ^[sdd-wms-audit-spec#s1]

**Feature Branch**: `001-wms-audit-trail`

**Created**: 2026-11-26 · **Sửa lần cuối**: 2026-11-26 (theo DRD v11 và file Excel template)

**Status**: Draft — chờ review

**Input**: Tạo `vac_dw.fact_wms_audit_log`, `vac_dw.dim_wms_audit_action`, `vac_serving.view_wms_audit_trail_report` cho báo cáo audit trail Kho Tổng Vaccine. Chưa có code; spec viết trước khi code.

| Tài liệu nguồn | Ghi chú |
| --- | --- |
| DRD GORIC-3687, Confluence FDP 358385267 (**v11**, 2026-11-26, Draft) | Jira GORIC-3687, story GORIC-3682, origin VCR-2025. Quyết định #1–#9 |
| File Excel "Mô tả yêu cầu report audit trail" | **Template báo cáo 7 cột** + sheet "Audit trail cần show" (20 bước). DRD v10 chọn mẫu này |
| Design `lc-wms-audit-log` 1.1, Confluence 356385910 | Registry 61 thao tác (§5.5), RISK-02, RISK-03. Mẫu 10 cột REF-01 (§5.6) **không dùng** nữa |
| Yêu cầu NSC-4653 / VCR-2025 | REQ-006..008 |
| Constitution | `.specify/memory/constitution.md` 1.1.0 |

#### Spec: Thay đổi so với bản trước của spec (theo DRD v9–v11)   ^[sdd-wms-audit-spec#s2]

| # | Trước | Nay |
| --- | --- | --- |
| 1 | Nguồn `vac_stg.vac_wms_audit_log` | Bảng stg có sẵn `lc_stg.lc_audit_log_audit_log` (UAT: view `lc_test.lc_audit_log_audit_log`); bỏ `vac_lnd` |
| 2 | Báo cáo 10 cột (REF-01) | 7 cột theo file Excel; bỏ Số chứng từ gốc, Trước, Sau, Lý do |
| 3 | Stg đã là giờ VN, fact không đổi giờ | Fact đổi sang giờ VN bằng `from_utc_timestamp(..., 'Asia/Ho_Chi_Minh')`, giả định stg lưu UTC (quyết định #9) |
| 4 | Fact tách mọi trường (subject, change, reason, data, origin, src) | Fact chỉ giữ 11 cột nghiệp vụ cần cho template + lọc kho |
| 5 | "Số chứng từ" = `subject.no` | = `rootDoc.no` (Q11, datlm11 chốt 2026-11-26) |
| 6 | Q1 định dạng giờ còn mở | Đã chốt `yyyy-MM-dd HH:mm:ss` (quyết định #4); file Excel cũng dùng dạng này |
| 7 | Q8 múi giờ stg còn mở | Stg lưu UTC (datlm11 chốt 2026-11-26); fact luôn đổi sang giờ VN |

### Spec: User Scenarios & Testing (mandatory)   ^[sdd-wms-audit-spec#s3]

#### Spec: User Story 1 - Xem toàn bộ thao tác của một giao dịch theo số chứng từ (Priority: P1)   ^[sdd-wms-audit-spec#s4]

QA nhập một số chứng từ (ví dụ số chứng từ nhập hàng NCC, hoặc Số YCĐC của một phiếu luân chuyển nội bộ) và thấy mọi thao tác của giao dịch đó theo thứ tự thời gian, đúng 7 cột của template Excel.

**Why this priority**: Đây là yêu cầu GxP chính (REQ-08, REQ-09 của design). Hãng audit đang ghi nhận việc thiếu báo cáo này là điểm không phù hợp.

**Independent Test**: Chọn 10 chứng từ mẫu, so từng dòng trên view với MongoDB `wms_audit_log` theo `rootDoc.no` (đối soát DRD §Đối soát).

**Acceptance Scenarios**:

1. **Given** một bản ghi stg `flow = PO_RECEIPT`, `action = REPRINT_LABEL`, `rootDoc.no = 12345`, `actor = {type: USER, id: 345, name: Lê Nguyễn Thanh Trúc}`, `occurredAt = 2026-12-01T03:00:00.123Z` (UTC), **When** pipeline chạy cửa sổ chứa `ingestedAt` của bản ghi, **Then** view có đúng 1 dòng: Loại giao dịch `Nhập hàng NCC`, Số chứng từ `12345`, Thao tác `In lại tem QR`, Người thao tác `345-Lê Nguyễn Thanh Trúc`, Thời gian thao tác `2026-12-01 10:00:00`.
2. **Given** một giao dịch LCNB có thao tác trên cả phiếu xuất và phiếu nhập cùng Số YCĐC, **When** lọc theo Số YCĐC đó, **Then** thấy thao tác của cả hai phiếu; cột Số chứng từ hiện Số YCĐC cho mọi dòng (Q11).
3. **Given** cùng một chứng từ LCNB được in phiếu xuất kho hai lần, **When** xem báo cáo, **Then** có hai dòng "In phiếu xuất kho" ("Mỗi lần in đều phải show lên", file Excel; REQ-03 design).
4. **Given** hai thao tác cùng `occurredAt`, **When** sắp xếp báo cáo, **Then** thao tác có `trace.seq` nhỏ hơn đứng trước.

---

#### Spec: User Story 2 - Lọc theo luồng, thao tác, người, kho, khoảng thời gian (Priority: P2)   ^[sdd-wms-audit-spec#s5]

QA lọc báo cáo theo một hoặc nhiều tiêu chí: luồng nghiệp vụ, thao tác, người thao tác, kho, khoảng thời gian thao tác.

**Why this priority**: REQ-10 của design; DRD quyết định #7 giữ lọc kho vì báo cáo dành cho giao dịch Kho Tổng Vaccine. P1 đã đủ dùng cho audit theo chứng từ.

**Independent Test**: Lọc view theo từng tiêu chí và so số dòng với MongoDB cùng điều kiện.

**Acceptance Scenarios**:

1. **Given** view có thao tác của nhiều kho, **When** lọc theo `warehouse_code`, **Then** chỉ còn thao tác của kho đó, kèm `warehouse_name`.
2. **Given** thao tác do hệ thống hoặc job thực hiện (ví dụ LCKC tự nhập hàng vào kho con), **When** xem cột Người thao tác, **Then** hiển thị `system`.

---

#### Spec: User Story 3 - Thao tác mới chưa có nhãn vẫn được ghi nhận (Priority: P3)   ^[sdd-wms-audit-spec#s6]

Team WMS thêm thao tác mới vào registry trước khi dim được cập nhật. Báo cáo vẫn hiện thao tác đó, với mã thô thay cho nhãn tiếng Việt.

**Why this priority**: REQ-12 của design cho phép thêm thao tác bằng cấu hình; audit không được mất dòng vì thiếu nhãn (DRD §Schema evolution).

**Independent Test**: Nạp một bản ghi có cặp (`flow`, `action`) không có trong dim; view vẫn có dòng, cột Thao tác là mã thô.

**Acceptance Scenarios**:

1. **Given** bản ghi có cặp (`flow`, `action`) không có trong dim, **When** pipeline chạy, **Then** fact có dòng và view hiện mã `action` (và mã `flow` nếu thiếu nhãn luồng).

---

#### Spec: Edge Cases   ^[sdd-wms-audit-spec#s7]

- **Số chứng từ là chứng từ gốc** (Q11): với LCNB, các thao tác trên phiếu xuất / phiếu nhập (in phiếu, xác nhận xuất, nhập hàng) hiện Số YCĐC, không hiện số phiếu.
- **`rootDoc.no` rỗng** với thao tác xảy ra trước khi chứng từ được tạo (Tạo yêu cầu, Chọn shop; RISK-03). View hiện chuỗi rỗng; tra theo số chứng từ sẽ thiếu các dòng này cho tới khi biết cách nối `draftId` (Q2).
- **Múi giờ**: stg lưu UTC (Q8). Nguồn A vẫn có thể gửi giờ GMT+7 thay vì UTC (RISK-02); SC-006 phát hiện lệch 7 tiếng.
- `warehouse` không khớp `lc_dw.dim_warehouse`: vẫn giữ dòng, tên kho trống.
- `schemaVersion` mới: vẫn nạp theo cấu trúc hiện tại và phải có cảnh báo (Q9).
- Key mới trong stg (ví dụ stg được bổ sung `subject`, `reason`): fact không đổi cho tới khi DRD và spec cập nhật.
- Cửa sổ chạy không có bản ghi nào: chạy thành công, không xóa dữ liệu cũ.

### Spec: Requirements (mandatory)   ^[sdd-wms-audit-spec#s8]

#### Spec: Functional Requirements   ^[sdd-wms-audit-spec#s9]

**Fact `vac_dw.fact_wms_audit_log`**

- **FR-001**: THE fact SHALL có 1 dòng cho mỗi `_id`, với khóa chính `audit_id = _id`.
- **FR-002**: WHEN chạy với `fromDate`, `toDate`, THE fact SHALL đọc `lc_stg.lc_audit_log_audit_log` có `ingestedAt >= fromDate` và `ingestedAt < toDate` (constitution C5).
- **FR-003**: IF dữ liệu sắp ghi vào fact có hai dòng cùng `audit_id` THEN THE notebook SHALL báo lỗi và không ghi (constitution C9). Stg có grain 1 dòng / `_id`, nên trường hợp này là lỗi ở tầng trước.
- **FR-004**: THE fact SHALL giữ giá trị gốc từ stg, kể cả NULL. Việc thay NULL bằng chuỗi rỗng chỉ làm ở view.
- **FR-005**: THE fact SHALL có đúng 11 cột nghiệp vụ sau, cộng 4 cột kỹ thuật ở FR-009:

| Cột | Lấy từ stg | Dùng cho |
| --- | --- | --- |
| `audit_id` | `_id` | Khóa |
| `flow_code` | `flow` | Loại giao dịch (qua dim) |
| `action_code` | `action` | Thao tác (qua dim) |
| `root_doc_no` | `rootDoc.no` | Số chứng từ (Q11) |
| `actor_type`, `actor_id`, `actor_name` | `actor.type`, `actor.id`, `actor.name` | Người thao tác |
| `warehouse_code` | `upper(warehouse)` | Lọc kho, join `lc_dw.dim_warehouse` |
| `occurred_at` | `occurredAt` đổi sang giờ VN (FR-006) | Thời gian thao tác |
| `occurred_date_vn` | ngày của `occurred_at` | Partition, lọc thời gian |
| `trace_seq` | `trace.seq` | Sắp xếp phụ |

- **FR-006**: THE fact SHALL đổi `occurredAt` (UTC, Q8) sang giờ Việt Nam bằng `from_utc_timestamp(occurredAt, 'Asia/Ho_Chi_Minh')` (constitution C8).
- **FR-007**: THE fact SHALL NOT chứa các trường stg không dùng cho template: `keys`, `change`, `data`, `origin`, `src`, `verb`, `schemaVersion`, `rootDoc.type/id`, `trace.traceId`.
- **FR-008**: WHEN chạy lại cùng cửa sổ trên cùng dữ liệu stg, THE fact SHALL cho cùng kết quả (constitution C11).
- **FR-009**: THE fact SHALL có `primary_checksum`, `record_checksum`, `etl_date`, `etl_by` (`add_checksums(df, 'audit_id')`) và ghi bằng hàm chung của repo: lần đầu `full_refresh` + `update_load_type`, sau đó `upsert` (constitution C4; DRD quyết định #6).

**Dim `vac_dw.dim_wms_audit_action`**

- **FR-010**: THE dim SHALL có 1 dòng cho mỗi cặp (`flow_code`, `action_code`), nạp từ seed theo registry §5.5 design (61 thao tác, 60 cặp khóa; `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` ứng với STT REF-01 19 và 22, `ref01_stt` lấy 19), ghi `upsert`.
- **FR-011**: THE dim SHALL có `flow_name` (cột "Loại giao dịch"), `action_name` (cột "Thao tác"), `verb`, `ref01_stt` (NULL với thao tác bổ sung), `is_bu_required` (thuộc sheet "Audit trail cần show") [NEEDS CLARIFICATION: Q10].
- **FR-012**: IF seed có hai dòng cùng (`flow_code`, `action_code`) THEN THE notebook SHALL báo lỗi và không ghi (constitution C9, C10).

**View `vac_serving.view_wms_audit_trail_report`**

- **FR-013**: THE view SHALL có 1 dòng cho mỗi `audit_id` và SHALL chỉ đọc `vac_dw.fact_wms_audit_log`, left join `vac_dw.dim_wms_audit_action` theo (`flow_code`, `action_code`) và `lc_dw.dim_warehouse` theo `warehouse_code` (constitution C3).
- **FR-014**: THE view SHALL có các cột hiển thị theo template Excel 7 cột:

| Cột template | Cột view | Quy tắc |
| --- | --- | --- |
| STT | (không lưu) | Báo cáo tự đánh số theo thứ tự ở FR-016 |
| Loại giao dịch | `transaction_type` | `flow_name`; không có nhãn thì hiện `flow_code` |
| Số chứng từ | `doc_no` | `root_doc_no`; chuỗi rỗng nếu không có (Q11) |
| Thao tác | `action_name` | `action_name` của dim; không có nhãn thì hiện `action_code` |
| Người thao tác | `actor` | `{actor_id}-{actor_name}`; `system` khi `actor_type` là SYSTEM hoặc JOB |
| Thời gian thao tác | `action_time` | Giờ VN, dạng `yyyy-MM-dd HH:mm:ss` (quyết định #4) |
| Diễn giải cho ISC | (không có) | Ghi chú yêu cầu trong file Excel, không phải dữ liệu |

- **FR-015**: THE view SHALL có thêm cột lọc: `flow_code`, `action_code`, `actor_id`, `warehouse_code`, `warehouse_name`, `occurred_at`.
- **FR-016**: THE view SHALL có `occurred_at`, `trace_seq` để báo cáo sắp xếp tăng dần theo `occurred_at` rồi `trace_seq`.
- **FR-017**: THE view SHALL NOT bỏ dòng khi không tìm thấy nhãn trong dim hoặc tên kho trong `lc_dw.dim_warehouse`, và SHALL NOT gộp các lần thao tác lặp lại (mỗi lần in là một dòng).
- **FR-018**: THE view SHALL NOT dùng `lc_dw.dim_warehouse.shop_type`, vì cột này NULL với 6 Kho tổng vaccine (57000, 57002, 57013, 57032, 57051, 57074).
- **FR-019**: WHERE người xem chỉ được phân công một số kho, THE báo cáo SHALL chỉ trả bản ghi của các kho đó [NEEDS CLARIFICATION: Q3].

**Vận hành**

- **FR-020**: THE 3 bảng SHALL có dòng config trong `config_table` mà `load_table` đọc, và chạy qua `load_table` (constitution C2 1.1.0). Không bắt buộc khai báo trong YAML `config/`.
- **FR-021**: THE fact SHALL chạy sau khi bảng stg `lc_stg.lc_audit_log_audit_log` đã có dữ liệu của cửa sổ đó; view chạy sau fact và dim [NEEDS CLARIFICATION: Q5, giờ cập nhật stg].

#### Spec: Key Entities (include if feature involves data)   ^[sdd-wms-audit-spec#s10]

- **Thao tác (fact)**: một lần thao tác trên WMS. Thuộc một luồng, có mã thao tác, chứng từ gốc, người thao tác, kho, thời điểm. Khóa: `_id`.
- **Loại thao tác (dim)**: nhãn tiếng Việt cho cặp luồng × thao tác. Khóa: (`flow_code`, `action_code`). Phải tra theo cả hai mã vì `action` chỉ duy nhất trong một `flow`.
- **Kho (`lc_dw.dim_warehouse`, có sẵn)**: mã kho 8 số (shop 5 + subtype 3) và tên kho; chỉ đọc.
- **Bản ghi stg (`lc_stg.lc_audit_log_audit_log`, có sẵn)**: 20 cột; so với design §5.1.2 chưa có `subject`, `related`, `reason`, `origin.endpoint`, `origin.ip`.
- **Chứng từ gốc theo luồng** (giá trị của `root_doc_no`):

| Luồng | Chứng từ gốc |
| --- | --- |
| `PO_RECEIPT` Nhập hàng NCC | Số chứng từ |
| `INTERNAL_TRANSFER` Luân chuyển nội bộ | Số YCĐC |
| `INTERNAL_TRANSFER_SUBWH` Luân chuyển kho con | Phiếu LCKC |
| `OTHER_RECEIPT_ISSUE` Nhập khác, xuất khác | Mã phiếu |
| `TRANSFER_DISCREPANCY` Xử lý lệch LCNB | Số YCDC [NEEDS CLARIFICATION: Q4] |
| `SUPPLIER_RETURN` Trả hàng NCC | Số chứng từ nhập |

### Spec: Success Criteria (mandatory)   ^[sdd-wms-audit-spec#s11]

#### Spec: Measurable Outcomes   ^[sdd-wms-audit-spec#s12]

- **SC-001**: Số thao tác theo ngày × luồng bằng nhau ở MongoDB (`countDocuments`), stg, fact và view.
- **SC-002**: 0 dòng trùng `audit_id` ở fact và view (`count(*) = count(distinct audit_id)`); 0 dòng trùng (`flow_code`, `action_code`) ở dim.
- **SC-003**: Dim có đúng 60 dòng sau lần nạp đầu (61 thao tác của registry gộp thành 60 cặp (`flow_code`, `action_code`): `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` có 2 STT REF-01 là 19 và 22; datlm11 chốt 2026-11-26); mọi cặp (`flow`, `action`) có trong fact đều có trong dim.
- **SC-004**: 10 chứng từ mẫu: báo cáo khớp MongoDB theo `rootDoc.no` từng dòng ở 6 cột dữ liệu.
- **SC-005**: Đo và báo cáo tỷ lệ `warehouse_code` không khớp `lc_dw.dim_warehouse` [NEEDS CLARIFICATION: Q6, ngưỡng chấp nhận].
- **SC-006**: 10 thao tác mẫu có `action_time` bằng giờ thao tác thấy trên WMS (kiểm lại Q8 và RISK-02).
- **SC-007**: Chạy lại cùng cửa sổ hai lần: số dòng và `record_checksum` không đổi.

### Spec: Assumptions   ^[sdd-wms-audit-spec#s13]

- Bảng `lc_stg.lc_audit_log_audit_log` có sẵn, được nạp từ MongoDB `wms_audit_log` bởi luồng khác; spec này chỉ đọc, không nạp lnd/stg (DRD v9).
- Stg có grain 1 dòng / `_id`; MongoDB chỉ ghi thêm và chống trùng `_id`.
- Stg lưu `occurredAt`, `ingestedAt` theo UTC (Q8).
- Mã kho trong log là mã 8 số của `lc_dw.dim_warehouse` (quyết định #2).
- Không đặt thời hạn lưu trên Databricks (quyết định #5) [NEEDS CLARIFICATION: Q7].
- Dữ liệu UAT hiện mới có luồng `PO_RECEIPT`, nguồn A, 2 thao tác (truy vấn ngày 2026-11-26, ghi ở serving `wms-audit-uat-table-report-readiness`, không có trong DRD). Test SC-004 cho các luồng khác phải chờ có dữ liệu.

### Spec: Ngoài phạm vi   ^[sdd-wms-audit-spec#s14]

- Worker `lc-wms-audit-log`, MongoDB, topic Kafka (team WMS); nạp bảng stg.
- Các cột của mẫu 10 cột REF-01 không có trong template Excel: Số chứng từ gốc (cột riêng), Nội dung trước / sau chỉnh sửa, Lý do.
- Dashboard Databricks "Audit trail Kho Tổng Vaccine" và xuất Excel.
- Truy vấn ngược "barcode thuộc chứng từ nào".
- Các trigger RSA, mRSA, wra và kho HUB chưa được phân task (NSC-4653 REQ-006).

### Spec: Constitution Check   ^[sdd-wms-audit-spec#s15]

| Luật | Áp dụng |
| --- | --- |
| C1 | `setup_catalog()`, không ghi cứng catalog; UAT đọc stg qua view `lc_test` là việc của môi trường, không ghi cứng trong notebook |
| C2 | FR-020 |
| C3 | FR-002 (gold đọc stg, không đọc lnd), FR-013. Fact đọc `lc_stg` và view đọc `lc_dw` của business line khác; constitution không cấm |
| C4 | FR-009 |
| C5 | FR-002 |
| C8 | FR-006: đổi giờ ở fact với múi giờ tường minh |
| C9, C10 | FR-003, FR-012 |
| C11 | FR-008, SC-007 |
| "Chưa quy định" #3 (PK, CLUSTER BY, COMMENT) | DRD: PK `audit_id`, partition `occurred_date_vn`; quyết định DDL ở plan |
| "Chưa quy định" #5 (dữ liệu cá nhân) | Họ tên nhân viên là dữ liệu cá nhân (NSC-4653 REQ-008.2); xem Q3 |

Không có ngoại lệ với constitution.

### Spec: Câu hỏi mở   ^[sdd-wms-audit-spec#s16]

Đã đóng: Q1 (định dạng giờ, quyết định #4); Q8 (stg lưu UTC) và Q11 (Số chứng từ = `rootDoc.no`) do datlm11 chốt 2026-11-26. Các mã câu hỏi khác giữ nguyên để tiện đối chiếu.

| # | Câu hỏi | Hỏi ai | Ảnh hưởng |
| --- | --- | --- | --- |
| Q2 | `draftId` nằm ở trường nào, và sự kiện tạo chứng từ ghi cặp `draftId` + số chứng từ ở đâu, để gom thao tác trước khi có số chứng từ? | Team WMS | User Story 1 thiếu dòng |
| Q3 | Phân quyền xem theo kho làm ở view, ở dashboard hay bằng quyền Unity Catalog? Ai được xem họ tên nhân viên? | QA, Data | FR-019 |
| Q4 | "Số YCDC" của Xử lý lệch có phải Số YĐC / YCĐC của phiếu LCNB không? | BA | Tra theo chứng từ của 2 luồng |
| Q5 | Bảng `lc_stg.lc_audit_log_audit_log` cập nhật lúc nào; kết nối Mongo, index `ingestedAt` (DRD #3, Q-09 design còn mở) | Data, vận hành | FR-021, giờ chạy job |
| Q6 | Ngưỡng chấp nhận cho mã kho không khớp `lc_dw.dim_warehouse` | Data | SC-005 |
| Q7 | Luật Dược 2016 yêu cầu lưu 5 năm, MongoDB TTL 36 tháng; DRD #5 không đặt retention. Databricks có phải giữ ít nhất 5 năm không? | QA, Compliance | Thời hạn lưu |
| Q9 | Khi gặp `schemaVersion` mới, cảnh báo cho ai và bằng kênh nào? | Data | Edge case |
| Q10 | Cờ `is_bu_required`: DRD ghi ~21 bước, file Excel có 20. 5 bước chưa có mã action chắc chắn (dán tem, in phiếu điều động, nhập khác, xuất khác, trả hàng). 3 nhãn template khác registry (Kiểm đếm / Hoàn tất kiểm đếm; In tem QR `<mã>` / In lại tem QR; Dán tem QR / Xác nhận dán tem QR): seed theo bên nào? | BA | FR-011, nhãn báo cáo |

## Data model   ^[sdd-wms-audit-data-model#s1]

Phase 1 của [[sdd-wms-audit-plan#Plan|plan.md]]. Nguồn: DRD GORIC-3687 v11 §4.1, §4.2, §4.3, §4.4, §4.5; spec FR-001–FR-019.

```mermaid
flowchart LR
  S["lc_stg.lc_audit_log_audit_log<br/>(có sẵn, UTC)"] -->|"ingestedAt [from, to)"| F["vac_dw.fact_wms_audit_log"]
  SEED["60 dòng seed trong notebook"] --> A["vac_dw.dim_wms_audit_action"]
  F --> V["vac_serving.view_wms_audit_trail_report"]
  A -->|"left join flow_code, action_code"| V
  W["lc_dw.dim_warehouse<br/>(có sẵn)"] -->|"left join warehouse_code"| V
```

### Data model: Nguồn: lc_stg.lc_audit_log_audit_log (chỉ đọc)   ^[sdd-wms-audit-data-model#s2]

Grain 1 dòng / `_id`. Chỉ liệt kê các trường feature dùng.

| Trường | Kiểu | Dùng cho |
| --- | --- | --- |
| `_id` | string | `audit_id` |
| `schemaVersion` | int | Cảnh báo version mới (R10), không lưu |
| `flow`, `action` | string | `flow_code`, `action_code` |
| `rootDoc.no` | string | `root_doc_no` |
| `actor.type`, `actor.id`, `actor.name` | string | `actor_*` |
| `warehouse` | string | `warehouse_code` |
| `trace.seq` | bigint | `trace_seq` |
| `occurredAt` | timestamp (UTC) | `occurred_at` |
| `ingestedAt` | timestamp (UTC) | Lọc cửa sổ, không lưu |

### Data model: vac_dw.fact_wms_audit_log   ^[sdd-wms-audit-data-model#s3]

- **Grain:** 1 dòng / thao tác.
- **PK:** `audit_id`.
- **Partition:** `occurred_date_vn`.
- **Ghi:** `full_refresh` lần đầu, sau đó `upsert`.

| Cột | Kiểu | Null | Công thức | Ghi chú |
| --- | --- | --- | --- | --- |
| `audit_id` | string | không | `_id` | PK |
| `flow_code` | string | không | `flow` | FK dim action |
| `action_code` | string | không | `action` | FK dim action |
| `root_doc_no` | string | có | `rootDoc.no` | Rỗng khi thao tác trước khi có chứng từ (RISK-03) |
| `actor_type` | string | không | `actor.type` | USER / SYSTEM / JOB |
| `actor_id` | string | không | `actor.id` | Mã NV hoặc `system` |
| `actor_name` | string | có | `actor.name` | Dữ liệu cá nhân |
| `warehouse_code` | string | có | `upper(warehouse)` | FK `lc_dw.dim_warehouse` |
| `occurred_at` | timestamp | không | `from_utc_timestamp(occurredAt,'Asia/Ho_Chi_Minh')` | Giờ VN |
| `occurred_date_vn` | date | không | `to_date(occurred_at)` | Partition |
| `trace_seq` | bigint | không | `trace.seq` | Sắp xếp phụ |
| `primary_checksum` | string | không | `add_checksums(df,'audit_id')` | Kỹ thuật |
| `record_checksum` | string | không | `add_checksums` | Kỹ thuật |
| `etl_date` | timestamp | không | hàm chung | Kỹ thuật |
| `etl_by` | string | không | hàm chung | Kỹ thuật |

Cột "Null = không" theo field bắt buộc của design §5.1.2. DRD không ghi ràng buộc `NOT NULL` cho fact, nên DDL chỉ đặt `NOT NULL` cho `audit_id` và cột checksum. Các cột còn lại được kiểm ở [[sdd-wms-audit-spec#Contract fact|contract]].

### Data model: vac_dw.dim_wms_audit_action   ^[sdd-wms-audit-data-model#s4]

- **Grain:** 1 dòng / luồng × thao tác (60 dòng). (61 thao tác của registry gộp thành 60 cặp (`flow_code`, `action_code`): `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` có 2 STT REF-01 là 19 và 22; datlm11 chốt 2026-11-26).
- **PK:** (`flow_code`, `action_code`).
- **Ghi:** `upsert`.

| Cột | Kiểu | Ví dụ | Ghi chú |
| --- | --- | --- | --- |
| `flow_code` | string | `PO_RECEIPT` | PK |
| `flow_name` | string | Nhập hàng NCC | Cột "Loại giao dịch" |
| `action_code` | string | `REPRINT_LABEL` | PK; chỉ duy nhất trong một `flow` |
| `action_name` | string | In lại tem QR | Cột "Thao tác" |
| `verb` | string | `PRINT` | 13 giá trị |
| `ref01_stt` | int | 7 | NULL với 3 thao tác bổ sung |
| `is_bu_required` | boolean | true | Thuộc sheet "Audit trail cần show" (R4, Q10) |
| `primary_checksum`, `record_checksum`, `etl_date`, `etl_by` | | | Kỹ thuật |

6 giá trị `flow_code`: `PO_RECEIPT`, `INTERNAL_TRANSFER`, `INTERNAL_TRANSFER_SUBWH`, `OTHER_RECEIPT_ISSUE`, `TRANSFER_DISCREPANCY`, `SUPPLIER_RETURN`.

### Data model: lc_dw.dim_warehouse (có sẵn, chỉ đọc)   ^[sdd-wms-audit-data-model#s5]

| Cột dùng | Ghi chú |
| --- | --- |
| `warehouse_code` | 8 số = shop 5 + subtype 3; khóa join |
| `warehouse_name` | Hiển thị và lọc |

Không dùng `shop_type`: cột này NULL với 6 Kho tổng vaccine.

### Data model: vac_serving.view_wms_audit_trail_report (VIEW)   ^[sdd-wms-audit-data-model#s6]

- **Grain:** 1 dòng / `audit_id`.
- **Join:** `F` left join `A` theo (`flow_code`, `action_code`); `F` left join `W` theo `warehouse_code` và `W.warehouse_code <> ''` (UAT có 15 dòng mã rỗng, xem `checks/precheck.md`).

| Cột | Kiểu | Công thức | Cột template |
| --- | --- | --- | --- |
| `audit_id` | string | `F.audit_id` | – |
| `transaction_type` | string | `coalesce(A.flow_name, F.flow_code)` | Loại giao dịch |
| `doc_no` | string | `coalesce(F.root_doc_no, '')` | Số chứng từ |
| `action_name` | string | `coalesce(A.action_name, F.action_code)` | Thao tác |
| `actor` | string | `case when F.actor_type in ('SYSTEM','JOB') then 'system' else concat(F.actor_id,'-',F.actor_name) end` | Người thao tác |
| `action_time` | string | `date_format(F.occurred_at,'yyyy-MM-dd HH:mm:ss')` | Thời gian thao tác |
| `flow_code`, `action_code`, `actor_id`, `warehouse_code` | string | từ F | Lọc |
| `warehouse_name` | string | `W.warehouse_name` | Lọc, hiển thị |
| `occurred_at` | timestamp | `F.occurred_at` | Lọc thời gian, sắp xếp |
| `trace_seq` | bigint | `F.trace_seq` | Sắp xếp |

STT không lưu trong view. Báo cáo tính bằng `row_number() over (order by occurred_at, trace_seq)`.

Lưu ý: `concat` trả NULL khi `actor_name` NULL. DRD không ghi cách xử lý trường hợp này. Plan giữ đúng công thức của DRD và ghi điểm này trong [[sdd-wms-audit-spec#Contract view|contract view]] để BA chốt.

## Contract fact   ^[sdd-wms-audit-contract-fact#s1]

Bên dùng: view `vac_serving.view_wms_audit_trail_report`. Schema: [[sdd-wms-audit-spec#Data model|data-model.md]].

### Contract fact: Đầu vào   ^[sdd-wms-audit-contract-fact#s2]

| Tham số | Kiểu | Ý nghĩa |
| --- | --- | --- |
| `tableName` | string | `fact_wms_audit_log` |
| `primaryKey` | string | `audit_id` |
| `loadType` | string | Có trong config nhưng notebook không dùng; luôn `upsert` (R6) |
| `fromDate`, `toDate` | string `yyyy-MM-dd` | Cửa sổ `ingestedAt [fromDate, toDate)` |
| `sourceTable` | string | Widget riêng của notebook, mặc định `lc_test.lc_audit_log_audit_log`; `load_table` không truyền (R1) |

### Contract fact: Bất biến (kiểm sau mỗi lần chạy)   ^[sdd-wms-audit-contract-fact#s3]

| # | Check | SQL | Kỳ vọng | Nguồn |
| --- | --- | --- | --- | --- |
| F1 | Không trùng PK | `select count(*) - count(distinct audit_id) from vac_dw.fact_wms_audit_log` | 0 | FR-003, SC-002 |
| F2 | Đủ dòng so với stg trong cửa sổ | `count(*)` stg có `ingestedAt` trong cửa sổ vs `count(*)` fact có `audit_id` thuộc tập `_id` đó | Bằng nhau | FR-001, SC-001 |
| F3 | Giờ VN = UTC + 7 tiếng | `select count(*) from fact f join stg s on f.audit_id = s._id where f.occurred_at <> s.occurredAt + interval 7 hours` | 0 | FR-006 |
| F4 | Cột bắt buộc không NULL | `count(*)` có `flow_code`, `action_code`, `actor_type`, `actor_id`, `occurred_at`, `trace_seq` NULL | 0 | design §5.1.2 |
| F5 | Mã kho viết hoa | `count(*) where warehouse_code <> upper(warehouse_code)` | 0 | FR-005 |
| F6 | Chạy lại không đổi | Chạy lại cùng cửa sổ; so `count(*)` và `sum(hash(record_checksum))` trước / sau | Bằng nhau | FR-008, SC-007 |

### Contract fact: Hành vi lỗi   ^[sdd-wms-audit-contract-fact#s4]

| Trường hợp | Hành vi |
| --- | --- |
| Trùng `audit_id` trong dữ liệu sắp ghi | `raise`, không ghi (C9) |
| `schemaVersion` khác 1 | In cảnh báo kèm số dòng, vẫn ghi (R10) |
| Cửa sổ rỗng | Không ghi, kết thúc thành công |

## Contract dim   ^[sdd-wms-audit-contract-dim#s1]

Bên dùng: view `vac_serving.view_wms_audit_trail_report`. Schema: [[sdd-wms-audit-spec#Data model|data-model.md]].

### Contract dim: Bất biến   ^[sdd-wms-audit-contract-dim#s2]

| # | Check | SQL | Kỳ vọng | Nguồn |
| --- | --- | --- | --- | --- |
| D1 | Không trùng PK | `select count(*) - count(distinct flow_code, action_code) from vac_dw.dim_wms_audit_action` | 0 | FR-012, C10 |
| D2 | Đủ 60 dòng | `count(*)` | 60 | SC-003 |
| D3 | 6 luồng | `count(distinct flow_code)` | 6 | spec Key Entities |
| D4 | Có nhãn | `count(*) where flow_name is null or action_name is null` | 0 | FR-011 |
| D5 | Thao tác bổ sung | `count(*) where ref01_stt is null` | 3 | FR-011 |
| D6 | Fact không thiếu nhãn | `select distinct f.flow_code, f.action_code from vac_dw.fact_wms_audit_log f left anti join vac_dw.dim_wms_audit_action a using (flow_code, action_code)` | 0 dòng (nếu > 0: bổ sung seed) | SC-003 |

### Contract dim: Hành vi lỗi   ^[sdd-wms-audit-contract-dim#s3]

| Trường hợp | Hành vi |
| --- | --- |
| Seed trùng (`flow_code`, `action_code`) | `raise`, không ghi (C9) |
| Seed bỏ một thao tác | `upsert` không xóa dòng cũ; xóa tay (R4) |

## Contract view   ^[sdd-wms-audit-contract-view#s1]

Bên dùng: báo cáo / dashboard "Audit trail Kho Tổng Vaccine" (QA). Schema: [[sdd-wms-audit-spec#Data model|data-model.md]].

### Contract view: Cột cho người dùng (template Excel 7 cột)   ^[sdd-wms-audit-contract-view#s2]

Thứ tự cột hiển thị: STT (báo cáo tự tính), `transaction_type`, `doc_no`, `action_name`, `actor`, `action_time`. "Diễn giải cho ISC" không phải dữ liệu.

Thứ tự dòng: `order by occurred_at, trace_seq`.

### Contract view: Bất biến   ^[sdd-wms-audit-contract-view#s3]

| # | Check | SQL | Kỳ vọng | Nguồn |
| --- | --- | --- | --- | --- |
| V1 | 1 dòng / `audit_id` | `count(*) - count(distinct audit_id)` | 0 | FR-013, SC-002 |
| V2 | Không mất dòng khi join | `count(*)` view = `count(*)` fact | Bằng nhau | FR-017 |
| V3 | Không có nhãn trống | `count(*) where transaction_type is null or action_name is null` | 0 | FR-014, US3 |
| V4 | Định dạng giờ | `count(*) where action_time not rlike '^\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}:\\d{2}$'` | 0 | FR-014 |
| V5 | `system` cho SYSTEM/JOB | `count(*) where actor_type in ('SYSTEM','JOB') and actor <> 'system'` (join fact) | 0 | FR-014 |
| V6 | Tỷ lệ kho không khớp | `avg(case when warehouse_code is not null and warehouse_name is null then 1 else 0 end)` | Đo và báo cáo; ngưỡng Q6 | SC-005 |
| V7 | `actor` NULL khi thiếu tên | `count(*) where actor is null` | Đo; nếu > 0, BA chốt cách hiển thị | data-model lưu ý |

### Contract view: Ví dụ nghiệm thu (spec US1)   ^[sdd-wms-audit-contract-view#s4]

| transaction_type | doc_no | action_name | actor | action_time |
| --- | --- | --- | --- | --- |
| Nhập hàng NCC | 12345 | In lại tem QR | 345-Lê Nguyễn Thanh Trúc | 2026-12-01 10:00:00 |

Dòng này lấy từ bản ghi stg có `occurredAt = 2026-12-01T03:00:00.123Z`.

## Liên kết
- [[#Data model]] **DETAILS** → [[#Spec: Functional Requirements]] — schema và công thức từng cột cho FR fact/dim/view
- [[#Contract fact: Bất biến (kiểm sau mỗi lần chạy)]] **VERIFIES** → [[#Data model: vac_dw.fact_wms_audit_log]] — F1–F6
- [[#Contract dim: Bất biến]] **VERIFIES** → [[#Data model: vac_dw.dim_wms_audit_action]] — D1–D6, dim 60 dòng
- [[#Contract view: Bất biến]] **VERIFIES** → [[#Data model: vac_serving.view_wms_audit_trail_report (VIEW)]] — V1–V7
- [[#Contract view: Ví dụ nghiệm thu (spec US1)]] **EXAMPLE_OF** → [[#Spec: User Story 1 - Xem toàn bộ thao tác của một giao dịch theo số chứng từ (Priority: P1)]] — dòng báo cáo mẫu
- [[#Data model: vac_dw.fact_wms_audit_log]] **CONSUMES** → [[#Data model: Nguồn: lc_stg.lc_audit_log_audit_log (chỉ đọc)]] — fact đọc stg theo `ingestedAt`
- [[#Data model: vac_serving.view_wms_audit_trail_report (VIEW)]] **CONSUMES** → [[#Data model: vac_dw.dim_wms_audit_action]] — nhãn luồng / thao tác
- [[#Data model: vac_serving.view_wms_audit_trail_report (VIEW)]] **CONSUMES** → [[#Data model: lc_dw.dim_warehouse (có sẵn, chỉ đọc)]] — tên kho, bỏ mã rỗng
- [[#Spec: Measurable Outcomes]] **VERIFIES** → [[#Spec: Functional Requirements]] — SC-001–SC-007
- [[#Spec: Thay đổi so với bản trước của spec (theo DRD v9–v11)]] **RECORDS_CHANGE_OF** → [[#Spec: Functional Requirements]] — nguồn, 7 cột, giờ ở fact, Q8, Q11

## Key Takeaways
- Spec viết trước code, theo mẫu Spec Kit; FR dùng EARS (THE … SHALL, IF … THEN, WHERE).
- Mỗi bất biến của bảng được viết thành câu SQL có kỳ vọng (contract), nên verification chạy lại được mà không phụ thuộc trí nhớ.
- Spec thay đổi nhiều lần theo tài liệu nguồn và quyết định (DRD v11, template 7 cột, Q8 stg UTC, Q11 `rootDoc.no`, dim 60 dòng); theo SDD mỗi thay đổi sửa spec trước, code sau.
- Constitution check của spec không có ngoại lệ; các điểm "Chưa quy định" được ghi lựa chọn.

## Liên quan
- [[vaccine-dataplatform-constitution]] — luật C1–C11 mà spec đối chiếu
- [[sdd-wms-audit-plan]] — bước Plan dựa trên spec này
- [[sdd-wms-audit-implementation]] — chạy các contract trên UAT
- [[drd-fpt-retail/vaccine-wms-audit-trail]] — DRD GORIC-3687 v11 là nguồn nghiệp vụ của spec
- [[drd-fpt-retail/wms-audit-report-template-excel]] — template Excel 7 cột mà view theo
- [[drd-fpt-retail/wms-audit-action-registry]] — registry thao tác làm seed dim (61 thao tác, 60 cặp khóa)
- [[spec-driven-development]] — cấu trúc spec, EARS

## Nguồn
- [[sdd-wms-audit-spec]] (silver) — `poc/specs/001-wms-audit-trail/spec.md`
- [[sdd-wms-audit-data-model]] (silver) — `poc/specs/001-wms-audit-trail/data-model.md`
- [[sdd-wms-audit-contract-fact]], [[sdd-wms-audit-contract-dim]], [[sdd-wms-audit-contract-view]] (silver) — `poc/specs/001-wms-audit-trail/contracts/`
