# Feature Specification: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving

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

### Thay đổi so với bản trước của spec (theo DRD v9–v11)

| # | Trước | Nay |
| --- | --- | --- |
| 1 | Nguồn `vac_stg.vac_wms_audit_log` | Bảng stg có sẵn `lc_stg.lc_audit_log_audit_log` (UAT: view `lc_test.lc_audit_log_audit_log`); bỏ `vac_lnd` |
| 2 | Báo cáo 10 cột (REF-01) | 7 cột theo file Excel; bỏ Số chứng từ gốc, Trước, Sau, Lý do |
| 3 | Stg đã là giờ VN, fact không đổi giờ | Fact đổi sang giờ VN bằng `from_utc_timestamp(..., 'Asia/Ho_Chi_Minh')`, giả định stg lưu UTC (quyết định #9) |
| 4 | Fact tách mọi trường (subject, change, reason, data, origin, src) | Fact chỉ giữ 11 cột nghiệp vụ cần cho template + lọc kho |
| 5 | "Số chứng từ" = `subject.no` | = `rootDoc.no` (Q11, datlm11 chốt 2026-11-26) |
| 6 | Q1 định dạng giờ còn mở | Đã chốt `yyyy-MM-dd HH:mm:ss` (quyết định #4); file Excel cũng dùng dạng này |
| 7 | Q8 múi giờ stg còn mở | Stg lưu UTC (datlm11 chốt 2026-11-26); fact luôn đổi sang giờ VN |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Xem toàn bộ thao tác của một giao dịch theo số chứng từ (Priority: P1)

QA nhập một số chứng từ (ví dụ số chứng từ nhập hàng NCC, hoặc Số YCĐC của một phiếu luân chuyển nội bộ) và thấy mọi thao tác của giao dịch đó theo thứ tự thời gian, đúng 7 cột của template Excel.

**Why this priority**: Đây là yêu cầu GxP chính (REQ-08, REQ-09 của design). Hãng audit đang ghi nhận việc thiếu báo cáo này là điểm không phù hợp.

**Independent Test**: Chọn 10 chứng từ mẫu, so từng dòng trên view với MongoDB `wms_audit_log` theo `rootDoc.no` (đối soát DRD §Đối soát).

**Acceptance Scenarios**:

1. **Given** một bản ghi stg `flow = PO_RECEIPT`, `action = REPRINT_LABEL`, `rootDoc.no = 12345`, `actor = {type: USER, id: 345, name: Lê Nguyễn Thanh Trúc}`, `occurredAt = 2026-12-01T03:00:00.123Z` (UTC), **When** pipeline chạy cửa sổ chứa `ingestedAt` của bản ghi, **Then** view có đúng 1 dòng: Loại giao dịch `Nhập hàng NCC`, Số chứng từ `12345`, Thao tác `In lại tem QR`, Người thao tác `345-Lê Nguyễn Thanh Trúc`, Thời gian thao tác `2026-12-01 10:00:00`.
2. **Given** một giao dịch LCNB có thao tác trên cả phiếu xuất và phiếu nhập cùng Số YCĐC, **When** lọc theo Số YCĐC đó, **Then** thấy thao tác của cả hai phiếu; cột Số chứng từ hiện Số YCĐC cho mọi dòng (Q11).
3. **Given** cùng một chứng từ LCNB được in phiếu xuất kho hai lần, **When** xem báo cáo, **Then** có hai dòng "In phiếu xuất kho" ("Mỗi lần in đều phải show lên", file Excel; REQ-03 design).
4. **Given** hai thao tác cùng `occurredAt`, **When** sắp xếp báo cáo, **Then** thao tác có `trace.seq` nhỏ hơn đứng trước.

---

### User Story 2 - Lọc theo luồng, thao tác, người, kho, khoảng thời gian (Priority: P2)

QA lọc báo cáo theo một hoặc nhiều tiêu chí: luồng nghiệp vụ, thao tác, người thao tác, kho, khoảng thời gian thao tác.

**Why this priority**: REQ-10 của design; DRD quyết định #7 giữ lọc kho vì báo cáo dành cho giao dịch Kho Tổng Vaccine. P1 đã đủ dùng cho audit theo chứng từ.

**Independent Test**: Lọc view theo từng tiêu chí và so số dòng với MongoDB cùng điều kiện.

**Acceptance Scenarios**:

1. **Given** view có thao tác của nhiều kho, **When** lọc theo `warehouse_code`, **Then** chỉ còn thao tác của kho đó, kèm `warehouse_name`.
2. **Given** thao tác do hệ thống hoặc job thực hiện (ví dụ LCKC tự nhập hàng vào kho con), **When** xem cột Người thao tác, **Then** hiển thị `system`.

---

### User Story 3 - Thao tác mới chưa có nhãn vẫn được ghi nhận (Priority: P3)

Team WMS thêm thao tác mới vào registry trước khi dim được cập nhật. Báo cáo vẫn hiện thao tác đó, với mã thô thay cho nhãn tiếng Việt.

**Why this priority**: REQ-12 của design cho phép thêm thao tác bằng cấu hình; audit không được mất dòng vì thiếu nhãn (DRD §Schema evolution).

**Independent Test**: Nạp một bản ghi có cặp (`flow`, `action`) không có trong dim; view vẫn có dòng, cột Thao tác là mã thô.

**Acceptance Scenarios**:

1. **Given** bản ghi có cặp (`flow`, `action`) không có trong dim, **When** pipeline chạy, **Then** fact có dòng và view hiện mã `action` (và mã `flow` nếu thiếu nhãn luồng).

---

### Edge Cases

- **Số chứng từ là chứng từ gốc** (Q11): với LCNB, các thao tác trên phiếu xuất / phiếu nhập (in phiếu, xác nhận xuất, nhập hàng) hiện Số YCĐC, không hiện số phiếu.
- **`rootDoc.no` rỗng** với thao tác xảy ra trước khi chứng từ được tạo (Tạo yêu cầu, Chọn shop; RISK-03). View hiện chuỗi rỗng; tra theo số chứng từ sẽ thiếu các dòng này cho tới khi biết cách nối `draftId` (Q2).
- **Múi giờ**: stg lưu UTC (Q8). Nguồn A vẫn có thể gửi giờ GMT+7 thay vì UTC (RISK-02); SC-006 phát hiện lệch 7 tiếng.
- `warehouse` không khớp `lc_dw.dim_warehouse`: vẫn giữ dòng, tên kho trống.
- `schemaVersion` mới: vẫn nạp theo cấu trúc hiện tại và phải có cảnh báo (Q9).
- Key mới trong stg (ví dụ stg được bổ sung `subject`, `reason`): fact không đổi cho tới khi DRD và spec cập nhật.
- Cửa sổ chạy không có bản ghi nào: chạy thành công, không xóa dữ liệu cũ.

## Requirements *(mandatory)*

### Functional Requirements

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

### Key Entities *(include if feature involves data)*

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

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Số thao tác theo ngày × luồng bằng nhau ở MongoDB (`countDocuments`), stg, fact và view.
- **SC-002**: 0 dòng trùng `audit_id` ở fact và view (`count(*) = count(distinct audit_id)`); 0 dòng trùng (`flow_code`, `action_code`) ở dim.
- **SC-003**: Dim có đúng 60 dòng sau lần nạp đầu (61 thao tác của registry gộp thành 60 cặp (`flow_code`, `action_code`): `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` có 2 STT REF-01 là 19 và 22; datlm11 chốt 2026-11-26); mọi cặp (`flow`, `action`) có trong fact đều có trong dim.
- **SC-004**: 10 chứng từ mẫu: báo cáo khớp MongoDB theo `rootDoc.no` từng dòng ở 6 cột dữ liệu.
- **SC-005**: Đo và báo cáo tỷ lệ `warehouse_code` không khớp `lc_dw.dim_warehouse` [NEEDS CLARIFICATION: Q6, ngưỡng chấp nhận].
- **SC-006**: 10 thao tác mẫu có `action_time` bằng giờ thao tác thấy trên WMS (kiểm lại Q8 và RISK-02).
- **SC-007**: Chạy lại cùng cửa sổ hai lần: số dòng và `record_checksum` không đổi.

## Assumptions

- Bảng `lc_stg.lc_audit_log_audit_log` có sẵn, được nạp từ MongoDB `wms_audit_log` bởi luồng khác; spec này chỉ đọc, không nạp lnd/stg (DRD v9).
- Stg có grain 1 dòng / `_id`; MongoDB chỉ ghi thêm và chống trùng `_id`.
- Stg lưu `occurredAt`, `ingestedAt` theo UTC (Q8).
- Mã kho trong log là mã 8 số của `lc_dw.dim_warehouse` (quyết định #2).
- Không đặt thời hạn lưu trên Databricks (quyết định #5) [NEEDS CLARIFICATION: Q7].
- Dữ liệu UAT hiện mới có luồng `PO_RECEIPT`, nguồn A, 2 thao tác (truy vấn ngày 2026-11-26, ghi ở serving `wms-audit-uat-table-report-readiness`, không có trong DRD). Test SC-004 cho các luồng khác phải chờ có dữ liệu.

## Ngoài phạm vi

- Worker `lc-wms-audit-log`, MongoDB, topic Kafka (team WMS); nạp bảng stg.
- Các cột của mẫu 10 cột REF-01 không có trong template Excel: Số chứng từ gốc (cột riêng), Nội dung trước / sau chỉnh sửa, Lý do.
- Dashboard Databricks "Audit trail Kho Tổng Vaccine" và xuất Excel.
- Truy vấn ngược "barcode thuộc chứng từ nào".
- Các trigger RSA, mRSA, wra và kho HUB chưa được phân task (NSC-4653 REQ-006).

## Constitution Check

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

## Câu hỏi mở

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
