# Research: kb-compile

Ngày: 2026-12-01. Số đo lấy bằng script thăm dò chỉ đọc (chạy ở scratchpad, không ghi vào vault).

## R1. Một bộ tách section có khớp silver hiện có không? (SC-004)

- **Đo**: bộ tách thử (heading ATX ngoài khối code ```` ``` ```` / `~~~`, đánh số dòng tính cả front matter) so với
  cột `id` + dòng đầu của cột `lines` trong 225 file silver.
- **Kết quả**:

  | Kết quả | Số file |
  | --- | --- |
  | Khớp hoàn toàn | 220 |
  | Khớp nếu phần mở đầu gộp vào s1 | 4 (ví dụ `all-code-is-slop-except-mine`) |
  | Lệch | 1 (`lauren-tan-30-agents-overnight-prs`: `s0`, `s1` rồi `p1`–`p6` bên trong heading `Transcript`) |

- **Decision**: `parse()` theo quy ước số đông: `s0` là phần mở đầu (chỉ có khi phần đó có nội dung), `s1…` theo
  heading. Có cờ đọc `preamble_in_s1` để **đọc** đúng 4 file cũ. File mới luôn sinh theo quy ước chuẩn.
  Nhóm `p<N>` chỉ dùng cho file không có heading (đúng CLAUDE.md). File lệch vào baseline.
- **Rationale**: 224/225 = 99,6%, vượt ngưỡng 95% của SC-004 mà không phải sửa silver cũ.
- **Alternatives**: viết lại 5 file silver lệch cho đồng nhất. Bị loại vì làm đổi trích dẫn `^[...]` trong gold;
  spec cấm tự sửa silver cũ.

## R1b. Kết quả chạy thật `kb_compile state --init` (2026-12-01, sau khi implement US1)

- **Khớp 217/225 (96,4%)** về id + khoảng dòng (đầu và cuối; chênh chỉ bởi dòng trống thì coi là khớp, R2).
- 8 file lệch: `lauren-tan-30-agents-overnight-prs` (R1); `GORIC-2968`, `GORIC-3378`, `GORIC-3687`, `NSC-4653`,
  `data-engineering-with-databricks` (R2); và **2 trang databricks-docs dài hơn 300 từ, không có heading**
  (`dbxdoc-attribute-based-access-control-in-unity-catalog`, `dbxdoc-common-patterns-for-managed-ingestion-pipelines`):
  script cũ đặt cả trang là `s0`, CLAUDE.md quy định nhóm đoạn `p<N>`.
- **Decision**: trang không heading ≤ 300 từ là `s0` (khớp 3 trang databricks-docs + 1 trang IBM cũ). Trang dài hơn
  theo CLAUDE.md (`p<N>`). **Cần người dùng quyết** trước T037: giữ `p<N>` (2 trang đổi id, phải sửa trích dẫn gold)
  hay đổi luật thành "không heading thì luôn `s0`".

## R2. Khoảng dòng hở trong silver hiện có (C6)

- **Đo**: 7/225 file có khoảng dòng hở hoặc dừng trước dòng cuối của bronze.

  | File | Chỗ hở | Dòng cuối silver / bronze |
  | --- | --- | --- |
  | `GORIC-3378` | 73 | 890 / 890 |
  | `GORIC-3687` | 5 | 328 / 328 |
  | `po-status-uat-check-2026-11-25` | 3 | 47 / 47 |
  | `GORIC-2968` | 2 | 416 / 416 |
  | `mo-ta-yeu-cau-report-audit-trail` | 2 | 36 / 36 |
  | `NSC-4653` | 0 | **196 / 197** (lỗi đã biết) |
  | `data-engineering-with-databricks` | 0 | 323 / 324 |

- **Decision**: lint C6 báo cả hai kiểu (hở giữa, thiếu đuôi). 7 file vào baseline lúc lập. Dòng trống cuối file
  không tính là thiếu đuôi.
- **Rationale**: chỉ dòng có nội dung mới có thể mất. 4/7 file chỉ hở ở dòng trống giữa hai heading (cần xác nhận
  từng file lúc chạy thật; con số baseline lấy từ lần chạy thật, không lấy từ bảng này).

## R3. Bộ test

- **Đo**: Python 3.11.0; `pytest` **không có**; `yaml` có.
- **Decision**: `unittest` của stdlib, chạy `python -I -m unittest discover tools/test`. Không dùng `yaml` trong
  tầng 1–2: front matter silver/gold là `key: value` phẳng, đã đọc được bằng regex như `kb_audit`.
- **Alternatives**: cài `pytest`. Bị loại vì phải tải gói từ mạng, và constitution yêu cầu tầng 1–2 offline.

## R4. Lưu hash từng section (C16, FR-007)

- **Decision**: file trạng thái `silver/_state/<doc_id>.json` do máy ghi:
  `{"bronze_sha1", "parser_version", "sections": {"s1": {"start", "end", "sha1"}, …}}`. Bảng silver giữ nguyên 6 cột.
- **Rationale**: thêm cột vào bảng sẽ đổi định dạng của 225 file, và 2.119 section databricks-docs làm front matter
  rất dài. File `.json` nằm riêng, Obsidian không hiện nó như ghi chú.
- **Alternatives**: thêm cột `sha1` vào bảng (bị loại: đổi format, khó đọc); lưu cả bản bronze cũ để diff (bị loại:
  nhân đôi dung lượng; nightly 2026-11-20 thiếu đúng thứ này nhưng chỉ cần hash là đủ biết section nào đổi).
- **Lần đầu**: silver cũ chưa có file trạng thái. Lệnh `kb_compile state --init` sinh nó từ bronze hiện tại, coi như
  mốc "chưa đổi".

## R5. Chạy thử trước khi ghi

- **Decision**: mọi lệnh ghi file mặc định chỉ in kế hoạch (dry-run). `--apply` mới ghi. Lệnh chuyển bronze
  (`move_superseded`) chỉ chạy với `--apply`, và chỉ khi bản mới nhất đã có silver.
- **Rationale**: vault không có git (C1, C17). Dry-run là cách duy nhất để người hay nightly thấy trước điều sẽ xảy ra.

## R6. Kiểm tra "phủ đủ" và "không bịa" không phụ thuộc ngôn ngữ (US3)

- **Decision**: so các "mảnh cứng" trích từ section bronze và từ bài gold:

  | Mảnh | Cách trích | Phủ đủ | Không bịa |
  | --- | --- | --- | --- |
  | Khối code | nội dung đã chuẩn hoá khoảng trắng | khối có trong bài | — |
  | Bảng | số bảng, tập giá trị ô đầu mỗi dòng | dòng có trong bài | — |
  | Con số | số có ≥ 2 chữ số, %, ngày, phiên bản | có trong bài | số trong bài phải có trong nguồn |
  | Định danh | chữ trong backtick, `snake_case`, `CamelCase`, mã ticket | có trong bài | có trong nguồn |

  Câu chữ không so (nguồn tiếng Anh, bài tiếng Việt).
- **Rationale**: những mảnh này giữ nguyên khi dịch. Đây cũng là thứ C10 liệt kê (number, column, table, code).
- **Giới hạn đã biết**: con số đổi đơn vị khi diễn giải (ví dụ "3,000" thành "3.000") phải chuẩn hoá dấu phân cách.
  Báo động giả đi theo vòng lặp: sửa check, không nới luật.

## R6b. Hiệu chuẩn verify_gold trên vault thật (2026-12-02)

Bài kiểm chuẩn: 174 bài `databricks-docs` chép nguyên văn từ bronze, phải đạt 100%.

| Lần | Bài không đạt | databricks-docs không đạt | Báo động giả đã sửa (sửa check, không nới luật) |
| --- | --- | --- | --- |
| 1 | 219/232 | 162/174 | — |
| 2 | 194/232 | 137/174 | chú thích cuối sách (`> 10 Tác giả, …, 2021`), số mục trong heading (`5.1`), lời dẫn trước `##` đầu tiên |
| 3 | 65/232 | 10/174 | `plain()` bỏ URL trước link Markdown → regex nuốt nửa bài; ô bảng là link `[chữ](url)` |
| 4 | 48/232 | **0/174** | `**`, `<br>`, khoảng trắng kép trong ô bảng; SVG nhúng (toạ độ), tham chiếu chéo "mục 5.2" |

Kết quả lần 4 (5,5 giây): FoDE 21/22 không đạt (đúng lựa chọn B: viết lại); databricks-docs 0; còn lại 27 bài
ở các topic khác — phần lớn là thiếu thật (bảng so sánh, con số), một ít nhiễu còn sót (backtick lẻ tạo "định danh"
như `, filter`; hàng bảng không header). Nhiễu sót đi theo vòng lặp: lưu fixture, sửa check.

## R6c. Vòng sửa thứ hai trên vault thật (2026-12-02)

Sau khi người dùng yêu cầu sửa 48 bài không đạt, mỗi mục "thiếu / có thể bịa" được đối chiếu với nguồn. Phần lớn là
báo động giả của bộ kiểm → **sửa check, không nới luật**; phần còn lại là thiếu thật → **sửa bài**.

| Báo động giả | Sửa trong `verify_gold.py` |
| --- | --- |
| Mốc thời gian / hashtag transcript ("5:09", "#CodingAgents") | bỏ trước khi trích số / định danh (chỉ phần chữ, không động vào `code`) |
| Số đọc thành lời ("17 and 44 cents", "6 million 994 221", "9 cents", lỡ lời "6.7 6.877", tách qua 2 section) | `spoken_numbers()`; transcript: số nguyên là phần của số thập phân trong bài |
| Ký hiệu sách in: "on page 143", `<sup>12</sup>`, "**115**", "_Figure 7-10._", chú thích "> 12 …" | `PRINT_REF_RE`, `ENDNOTE_RE` |
| Số mục "5.1.2", chuỗi "mục 5.2.5, 5.6"; số đếm "24 cột", "41 trang"; số trong nhãn link "Top 10 …" | `SECTION_REF_RE`, `COUNT_RE`, bỏ nhãn link khi xét thiếu |
| Backtick ghép nhầm cặp, đường dẫn ảnh, alt-text tên file, dòng `[Source](…)` | `_real_code_span()`, lọc dòng clipper |
| Bảng đã dịch nhãn hàng; JSON viết gọn khác xuống dòng; `MAX (x)` ~ `MAX(x)`; DataFrames ~ DataFrame; ngoặc kép | so theo hình dạng bảng; so code bỏ khoảng trắng; so định danh bỏ khoảng trắng / số nhiều / ngoặc kép |
| Tham chiếu chéo hợp lệ (bài được link tới, front matter / URL nguồn, phiên bản bronze cũ, chú thích cuối chương) | đưa vào phạm vi "có nguồn" khi kiểm "bịa"; code giống hệt ở bài được link = đã phủ (C13) |
| Mục `## Liên kết` (hậu tố "(2)" của heading trùng) | không kiểm "bịa" trong mục này |

Thiếu thật đã bổ sung vào gold (nguyên văn nguồn): bảng thông số + đủ 4 phương án 10 câu hỏi mẫu (exam guide); 3 khối
output CLI Spec Kit; bảng ví dụ chuẩn hoá Table 8-1…8-8, Kimball 8-9…8-11, Data Vault 8-14…8-20, 8-21 (data-modeling);
khối code GRANT/REVOKE, DML, JSON users, event, đường dẫn S3, `WHERE`, `SELECT COUNT(*)` (FoDE); NSC-4653 rủi ro release;
và các chi tiết nhỏ ($500, JavaScript, rating 4.1/4.5, YouTube, 45 giây, CloudNative, PostMapReduce…). Con số do bài tự
suy (tỷ lệ ~0,33; "80/20"; `HubOrder`; `SiteRegion`) được thay bằng đúng chữ của nguồn.

**Kết quả**: 232/232 bài đạt; 62 mô tả silver còn bị báo lệch (đa số index sách thật, công thức viết lại trong backtick).
**Giới hạn còn lại**: verify chỉ so mảnh cứng. 20 bài FoDE vẫn bằng 47–75% số từ nguồn — văn xuôi đã cô đọng chưa được
viết lại đầy đủ theo C10; cần một đợt viết lại riêng.

## R7. `## Liên kết` cho bài sinh tự động (FR-024)

- **Decision**: `compile_dbx_docs.py` sinh một dòng `[[#cha]] **DETAILS** → [[#con]] — <tiêu đề con>` cho mỗi
  heading con trực tiếp. Thêm dòng `**EXPLAINS**` khi đoạn văn của một section có link `#anchor` tới heading khác
  trong cùng trang.
- **Rationale**: chỉ dùng quan hệ có trong cấu trúc trang (luật "không link hơn là đoán link"). `DETAILS` đã có
  trong vocabulary.
- **Alternatives**: để LLM thêm liên kết cho 174 bài. Bị loại vì tốn công mà quan hệ cha–con thì máy biết chắc.
