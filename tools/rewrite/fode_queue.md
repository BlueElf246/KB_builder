# Hàng đợi viết lại FoDE (chạy trong job nightly)

Các bài gold *Fundamentals of Data Engineering* vẫn là bản cô đọng (văn xuôi chỉ ~50–75% nguồn), cần viết lại thành bản
**diễn giải đủ ý** theo luật C10 (người dùng chọn 2026-12-01: không có ngoại lệ "cô đọng"). Cách làm: [fode_brief.md](fode_brief.md).
Bài mẫu đã duyệt: `gold/data-engineering-fundamentals/queries.md`.

**Quy tắc cho nightly**
- Mỗi đêm làm **tối đa 2 bài** `pending`, theo thứ tự bảng (từ trên xuống).
- Xong một bài (verify pass, heading và các mục cuối giữ nguyên, ratio trong khoảng 0,9–1,3): đổi `status` thành
  `done <YYYY-MM-DD>` và ghi `ratio sau`.
- Không đạt sau 2 lần sửa: khôi phục bản cũ, đổi `status` thành `blocked <YYYY-MM-DD>` và ghi lý do vào báo cáo nightly
  (mục Open issues).
- Bảng hết `pending` thì bỏ qua bước này.

| # | Bài (`gold/data-engineering-fundamentals/…`) | Từ nguồn | Ratio trước | Ratio sau | status |
| --- | --- | --- | --- | --- | --- |
| 1 | `storage-raw-ingredients-and-systems` | 9592 | 0.50 | 1.27 | done 2026-12-02 |
| 2 | `transformations` | 10300 | 0.52 | 1.23 | done 2026-12-02 |
| 3 | `data-modeling` | 7146 | 0.56 | 1.13 | done 2026-12-03 |
| 4 | `source-systems-practical-details` | 8299 | 0.57 | 1.16 | done 2026-12-03 |
| 5 | `serving-data` | 11022 | 0.59 | 1.16 | done 2026-12-09 |
| 6 | `ways-to-ingest-data` | 7403 | 0.59 | 1.21 | done 2026-12-09 |
| 7 | `storage-abstractions-and-trends` | 6149 | 0.63 | 1.25 | done 2026-12-10 |
| 8 | `serialization-compression-network` | 3519 | 0.74 | 1.30 | done 2026-12-10 |
| 9 | `source-systems-main-ideas` | 3454 | 0.75 | 1.29 | done 2026-12-11 |

Đã xong trước khi có hàng đợi (2026-12-02, phiên tay): queries, data-architecture-principles, choosing-data-technologies,
build-buy-monolith-serverless, data-architecture-concepts-and-types, data-engineering-described, de-lifecycle-stages,
future-of-data-engineering, ingestion-considerations, de-lifecycle-undercurrents, security-and-privacy.
