# Tuning T034 (nấc 3 — nhúng thân bài) — 2026-12-09

Thước đo: recall chuẩn hoá (SC-001). Nửa `tune` 16 trang, `holdout` 15 trang (đã thêm 2 trang serving
`logic-fact-supplier-leadtime-po`, `logic-fact-supplier-leadtime-level`), `limit` 15, model
`paraphrase-multilingual-MiniLM-L12-v2`, `DEFAULTS` của 2026-12-08 (không đổi tham số xếp hạng).

## Thay đổi (T034)

`tools/kblib/graph.py`:

- `embed_text` thêm phần đầu thân bài: `head - heading. <mô tả silver> <BODY_CHARS ký tự đầu thân bài>`.
- `_body_lead(text, start, end)`: lấy từ dòng sau heading tới **heading kế tiếp bất kỳ cấp** (kể cả
  `## Liên kết`/`## Liên quan`, dùng `bisect` trên `article.headings`), gộp khoảng trắng, cắt ở `BODY_STORE`.
- `SectionNode.body_lead`; schema DB lên `SCHEMA_VERSION = 2` (migration `ALTER TABLE sections ADD COLUMN body_lead`),
  `save_graph`/`load_graph` đọc ghi cột mới. `structure_hash` không đổi (SC-003).
- Test T010 (`test_embed_text`) cập nhật kèm `test_body_lead` (gộp khoảng trắng, không lấy dòng heading,
  cắt `BODY_STORE`, `embed_text` cắt `BODY_CHARS`).

## Kết quả

| Lượt | tune (nền → mới) | holdout (nền → mới) | trang < 30% (tune / holdout) |
| --- | --- | --- | --- |
| Không có thân bài (nền, 30 trang) | 31,6% | 38,3% | 7 / 8 |
| `BODY_CHARS = 200` | **34,0%** | **41,5%** | 6 / 6 |
| `BODY_CHARS = 500` | **34,5%** | **41,2%** | 6 / 6 |

Bỏ sót theo nguyên nhân (tune, 500): `no_entry_point` 1, `seed_cap` 40, `beyond_depth` 134,
`ranked_below_limit` 85 (nền: 1 / 43 / 141 / 83).

**Vi phạm nguyên tắc giữ của T033** ("không trang nào giảm > 10 điểm"): cả 2 lượt đều có **3 trang giảm
đúng 12,5 điểm** — `serving/thap-niem-tin-tung-tang.md` (50 → 37,5), `serving/wms-audit-root-doc-no.md`
(37,5 → 25), `serving/wms-audit-ydc-ycdc.md` (50 → 37,5). Cần người dùng quyết: giữ `BODY_CHARS = 500`
(hiện trạng) hay hoàn lại về không thân bài.

Cải thiện mạnh: `serving/logic-fact-supplier-leadtime-po.md` 33,3 → 60; `lineage-serv-supplier-leadtime-baseline`
20 → 46,7; `all-code-is-slop-y-chinh` 27,3 → 36,4; `wms-audit-uat-table-report-readiness` 30 → 40;
`wms-audit-in-lap-lai-nhieu-dong` 0 → 11,1.

## Ảnh hưởng lên 2 câu hỏi mục tiêu (đo bằng `kb_retrieve`, không `kind`, limit 15)

| Câu hỏi | Nền | `BODY_CHARS = 500` |
| --- | --- | --- |
| "Logic bảng lc_dw.fact_supplier_leadtime_level là gì?" | 4/15 | **7/15** |
| "Logic bảng lc_dw.fact_supplier_leadtime_po là gì?" | 5/16 | **9/16** |

Với câu hỏi bảng level, các bước cốt lõi (`CTE po_sample`, `Bước 1a/1b/1c`, `Bước 2 SELECT cuối`,
`CTE bộ lọc phạm vi`, `Bảng level`) đã có trong kết quả MCP — trước đó phải đọc tay trong bài gold.

## Còn lại

- **T035** (nấc 4-5): đổi model lớn hơn (`paraphrase-multilingual-mpnet-base-v2` ~1 GB,
  `multilingual-e5-large` ~2,2 GB) — cần người dùng cho phép tải; sau đó chỉnh `ppr_restart`, `w_*`,
  `blend_ppr`, `limit`.
- **T041/T042**: thêm `--with fastembed` vào config MCP `kb-tools` (người dùng), test MCP end-to-end
  (`checks/us3-mcp.md`). Ghi nhận: MCP `kb_retrieve` thoát sớm khi gọi song song 2 lần; gọi tuần tự thì ổn.
- **T046**: walkthrough trên 1 câu hỏi mới để sửa luật chọn `kind` (case bảng level: bỏ `kind` tốt hơn
  `how_it_works`/ `definition` — 7/15 so với 2/15).
- **T038**: người dùng review US2.

## Bổ sung 2026-12-09 (đêm): `strategy="rerank"` (mục 1) — sửa lại: **pool của `traverse` + rerank**

Lần đầu `rerank` dùng pool của `default`: 51,2%/33,0% — không tốt hơn `traverse`. Nguyên nhân: thứ tự "cũ" dựa
trên RRF (chỉ có điểm vào) nên pool rỗng/thiểu. Đổi lại: `rerank` lấy **pool ứng viên kiểu `traverse`** (seed vector
hẹp, duyệt hết section của bài kề, kéo heading cha) rồi rerank theo `rerank_w_graph`/`rerank_w_cos`/`rerank_w_seed`
(`rerank_k` mặc định 0 = rerank toàn bộ pool).

| `strategy` (limit 25) | tune | holdout |
| --- | --- | --- |
| `default` | 51,0% | 34,2% |
| `traverse` | 53,8% | 36,5% |
| **`rerank`** | **55,3%** | **38,0%** |

Limit 50: `default` 62,4/48,6 · `traverse` 61,2/53,6 · **`rerank` 61,4/47,3**.
Trên 2 trang serving của người dùng: PO 12/16, level 11/15.

⇒ `rerank` tốt nhất ở `limit` 25 (cả hai nửa đều tăng so với `traverse`). Thử thêm các biến thể "global" (mục 2:
chọn bài theo tóm tắt bài; tách mệnh đề rồi gộp; hợp nhất `traverse` + ứng viên theo tóm tắt bài) — **không** biến
thể nào cải thiện (tune 39,6–47,9%, holdout 25,6–29,7%); trang rộng vẫn 0–10/63. Không đưa vào code.

SC-001 vẫn **chưa đạt**.


## Bổ sung 2026-12-09 (tối): `strategy="traverse"` (T052, đề xuất "điểm vào hẹp → duyệt cạnh")

Thử nghiệm trước khi làm (script nháp trên đúng `retrieve` + graph): nới đường duyệt mà không đổi cách xếp hạng
thì **không** cải thiện (`depth=3`: tune 51,0% giữ nguyên, holdout 34,2% → 31,2%; `neighbor_sections=8`: 51,9%/32,2%;
`blend_ppr=0.6`: 55,0%/33,0%). Thêm cosine cho mọi ứng viên cũng tệ hơn (52,4–52,9% / 30,3–31,7%). Chỉ bộ
"seed vector hẹp + duyệt hết section của bài kề + heading cha + xếp hạng theo quan hệ" cải thiện **cả hai** nửa.

Đã đưa vào code (`tools/kblib/retrieve.py`, `STRATEGIES = ("default", "traverse")`, hàm `_retrieve_traverse`,
`_ancestors`; CLI `--strategy` ở `query`/`eval`/`check-serving`; MCP `kb_retrieve(strategy=...)`):

| `strategy` | tune (limit 25) | holdout (limit 25) | trang < 30% (tune/holdout) |
| --- | --- | --- | --- |
| `default` (như cũ) | 51,0% | 34,2% | 5 / 6 |
| **`traverse`** | **53,8%** | **36,5%** | 6 / 7 |

`traverse` không đổi kết quả 2 trang serving PO/level (vẫn 6/4 heading thiếu ở `check-serving`), vì các heading
còn thiếu là heading cấp bài của **bài kia** (`Tham số dùng chung`, `Quy tắc nghiệp vụ`, `Luồng dữ liệu`) — duyệt
tới được nhưng PPR xếp thấp; thử "giữ chỗ" (slot) cho heading cấp bài cũng không cải thiện (đổi chỗ khác). Nghẽn vẫn
là **xếp hạng**, không phải liên kết.

SC-001 vẫn **chưa đạt** (53,8% / 36,5% so với ngưỡng 60% / không trang < 30%).

## Bổ sung 2026-12-10: `strategy="global"` (mục 2) — cho câu hỏi rộng gom nhiều bài

Thêm `global`: lấy kết quả của `default` (duyệt tối thiểu **3** bước), rồi bổ sung tối đa `global_top` (10) **bài**
có tóm tắt bài (tiêu đề + đoạn tóm tắt đầu của file gold) giống câu hỏi nhất mà chưa có hit; mỗi bài bổ sung trả về
**section giống câu hỏi nhất** của bài đó, đường đi ghi `ARTICLE_SUMMARY` (nhại lớp community summary của
GraphRAG global — From Local to Global).

Đo (limit 50, MiniLM + thân bài 500, 32 trang):

| `strategy` | recall chuẩn hoá TB | recall bài TB (SC-001 mới) | trang <30% (chuẩn hoá / bài) |
| --- | --- | --- | --- |
| `default` | 62,4% (tune) / 48,6% (holdout) | 84,2% / 83,7% | 4 / 1 |
| **`global`** | 59,3% / 46,7% | **85,9% / 85,8%** | 5 / 1 |

Trang còn dưới 30% ở mức bài (3): `on-tap-module-2-lakeflow-jobs` 28,6% (cần 14 bài),
`on-tap-module-3-spark-declarative-pipelines` 16,7% (cần 12), `use-case-lakeflow-connect-postgresql-free-edition`
25,0% (cần 12) — các bài cần **không nối được** từ điểm vào (BFS ≤ 3 bước giữa các bài), là giới hạn kết nối của
`## Liên quan` trong gold (spec để out of scope: không sửa link gold).


## Bổ sung 2026-12-09 (chiều): nâng `limit` 15 → 25 và T035 (đổi model)

### Nâng `limit` lên 25 (người dùng quyết)
Sửa default `limit` 15 → 25 ở `kblib/retrieve.py`, `kb_graph.py` (query/eval/check-serving), `kb_mcp.py`;
cập nhật FR-010 và SC-001 trong `spec.md`, `contracts/kblib-api.md`, `contracts/mcp.md`.

Ảnh hưởng (MiniLM + thân bài 500): `check-serving` PO 11 → 7 heading thiếu (ở limit 15), 6 (ở 25);
level 11 → 8 (ở 15), 4 (ở 25). Câu hỏi mục tiêu: level 7/15 → **11/15**; PO 9/16 → **10/16**.

### T035 — nấc 4: đổi model (chạy rồi, **không giữ**)

| Model | Dung lượng cache | Chiều | Thời gian dựng 3.281 vector | tune (limit 25) | holdout (limit 25) |
| --- | --- | --- | --- | --- | --- |
| `paraphrase-multilingual-MiniLM-L12-v2` (nền, giữ) | 240,5 MB | 384 | **5,21 phút** | **51,0%** | **34,2%** |
| `paraphrase-multilingual-mpnet-base-v2` | 1.074,9 MB | 768 | **42,88 phút** | 45,8% | 31,8% |

- Tải mpnet: 80,4 s. Bỏ sót ở tune/holdout: MiniLM 2/2 `no_entry_point`, 35/37 `seed_cap`,
  71/138 `beyond_depth`, 38/68 `ranked_below_limit`; mpnet 3/15, 25/53, 86/119, 41/58.
- **Kết luận: mpnet không tốt hơn MiniLM** (tune −5,2 điểm, holdout −2,4) mà dựng chậm 8 lần; `no_entry_point`
  15 ở holdout nghi là `min_cos` 0,3 chưa hợp với phân bố cosine của model mới → nếu chọn mpnet phải tune lại
  `min_cos`. Người dùng đồng ý **giữ MiniLM**, không tải `multilingual-e5-large` (~2,2 GB) vì MiniLM đã thắng
  model lớn hơn một bậc.
- **Ràng buộc vận hành phát hiện**: `vectors.section_id` là `PRIMARY KEY` nên DB chỉ giữ **một model tại một
  thời điểm** — dựng lại bằng model khác sẽ thay vector của model cũ (không so sánh được song song, phải dựng lại
  khi đổi). Đề xuất nấc sau: khóa `(section_id, model)` nếu cần duy trì/thử nghiệm nhiều model.
- SC-001 vẫn **chưa đạt** (MiniLM@25: tune 51,0%, holdout 34,2% so với ngưỡng 60% / không trang <30%).

