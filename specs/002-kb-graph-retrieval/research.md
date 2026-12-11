# Research: kb-graph-retrieval

Mỗi mục ghi quyết định, lý do và phương án đã bỏ. Số đo lấy từ vault ngày 2026-12-07 bằng `kblib.gold.read`; nguồn
bên ngoài ghi link. Chỗ nào chưa đo thì nói rõ.

## R1. Dữ liệu link có sẵn

**Đo:** 251 bài, 3.208 section nội dung, 1.523 cạnh section (DETAILS 1.088, USES 79, CONTRASTS_WITH 68,
APPLIES_RULE 57, PREREQUISITE_OF 46, CONSUMES 43, EXAMPLE_OF 32, VERIFIES 27, EXPLAINS 27, TRANSFORMS 27,
RECORDS_CHANGE_OF 12, DEFINES_SCHEMA_OF 11, SCHEDULES 6), mọi đầu mút tìm thấy. 950 cạnh bài ↔ bài, không hỏng,
không mơ hồ, không có link topic trong `## Liên quan` của bài.

**Hub:** `de-learning-resources/databricks-de-associate-doc-links` có 190 cạnh (188 từ `databricks-docs`). Bỏ hub:
760 cạnh, 7 cạnh xuyên topic, 32 thành phần liên thông (lớn nhất 165), 24 bài không còn cạnh, bậc lớn nhất còn 18.

**Hệ quả:** đường đi xuyên topic gần như không có; truy vấn nhiều topic phải dựa vào điểm vào từ nhiều topic. Câu lý do
trong `databricks-docs` là câu cố định "trang gốc có link tới trang X", nghĩa là cạnh biểu diễn link gốc của trang web.

**Chưa đo:** chất lượng câu lý do ngoài một mẫu 14 dòng; 24 bài không có cạnh có thật sự không liên quan hay chỉ chưa
được nối.

## R2. Lưu trữ: một file SQLite, không dịch vụ

**Quyết định (theo yêu cầu của người dùng, 2026-12-07):** một file `tools/_cache/kbgraph/kbgraph.db` chứa graph, chỉ mục
chữ và vector. Dùng module `sqlite3` của stdlib, không Docker, không dịch vụ chạy nền.

| Dữ liệu | Cách lưu trong file |
| --- | --- |
| node bài, node section, cạnh, cạnh bị bỏ | bảng thường có chỉ mục theo `src`, `dst` |
| chỉ mục chữ | bảng ảo FTS5; dùng `bm25()` có sẵn để xếp hạng |
| vector của section | bảng `vectors(section_id, model, dim, sha1, vec BLOB)`, `float32` đóng gói bằng `array('f')` |

**Duyệt graph** không cần truy vấn đệ quy trong SQL: toàn bộ cạnh (khoảng 2.500 dòng) nạp vào dict khi mở file, rồi
duyệt rộng và chạy PPR trong Python. SQLite chỉ lo lưu trữ, tìm chữ và chỗ chứa vector.

**Tìm theo vector** bằng so cosine trực tiếp trên mọi vector: 3.208 vector × 384 chiều. Dùng `numpy` (đi kèm
fastembed, nạp lười trong `retrieve._numpy`) khi có, không thì Python thuần cho cùng kết quả (test
`TestCosines`). Đo 2026-12-08: truy vấn giảm từ 2,2–3,3 s xuống **0,6–0,8 s** sau khi dùng numpy và bỏ đọc lại
front matter của bài có mtime không đổi trong `graph.stale()`; phần còn lại chủ yếu là `stat` 251 file qua `/mnt/c`
(0,53 s).

**Lý do:** đáp ứng yêu cầu "nhẹ, một file"; quy mô nhỏ nên không cần chỉ mục ANN; cùng mô hình file cục bộ với
`silver/_state/*.json` đã có; xoá file là dựng lại được (FR-019).

**Đã bỏ:**
- *FalkorDB, Neo4j.* Cần dịch vụ chạy nền hoặc container; người dùng đã loại.
- *`sqlite-vec`.* Phần mở rộng vector cho SQLite, README ghi rõ còn pre-v1 và có thể đổi API
  ([README](https://github.com/asg017/sqlite-vec/blob/main/README.md)); nạp extension còn phụ thuộc bản Python có bật
  `enable_load_extension` hay không. Với 3.208 vector, so trực tiếp là đủ, không cần chấp nhận cả hai rủi ro đó.
- *`networkx`.* PPR chỉ khoảng 25 dòng ở quy mô này.
- *File JSON thay SQLite* (bản plan trước). Bỏ vì phải có chỗ lưu vector và chỉ mục chữ, SQLite gom cả ba vào một file.

**Chưa đo:** bản Python trong WSL có biên dịch FTS5 hay không (thường có). Kiểm ở bước 1 bằng
`CREATE VIRTUAL TABLE ... USING fts5`; nếu không có thì dừng và báo người dùng, không âm thầm đổi thiết kế.

## R3. Điểm vào: từ khoá (FTS5) kết hợp embedding

**Quyết định:** hai bảng xếp hạng độc lập rồi gộp bằng Reciprocal Rank Fusion (RRF, hằng số 60).
1. **Từ khoá:** FTS5 với `bm25()` trên ba cột có trọng số: heading (×3), mô tả silver (×1,5), tên bài (×1). Chữ được
   chuẩn hoá trước khi vào chỉ mục (chữ thường, bỏ dấu qua NFD, `đ` → `d`, bỏ ký tự không phải chữ/số), cả lúc đưa vào
   lẫn lúc truy vấn. Làm vậy vì `đ` không tách thành chữ cái cộng dấu nên bộ bỏ dấu sẵn của FTS5 không xử lý được, và
   cần cùng một cách chuẩn hoá cho cả hai phía.
2. **Vector:** cosine giữa vector câu hỏi và vector từng section; vector của section tính từ chuỗi
   `"<tên bài> — <heading>. <mô tả silver>"`. Chưa đưa nội dung thân bài vào chuỗi này (xem R7, nấc 3).
3. Gộp bằng RRF lấy `seeds` section đầu bảng. Một section được nhận làm điểm vào nếu có điểm từ khoá > 0 hoặc cosine ≥
   `min_cos` (mặc định 0,30; chưa có căn cứ đo, thuộc nấc tuning 1). Cả hai đều không đạt cho mọi section: trả
   `no_entry_point` (FR-012).

**Model embedding.** Chạy cục bộ bằng ONNX Runtime qua thư viện `fastembed`, không cần PyTorch
([fastembed](https://github.com/qdrant/fastembed)). Danh sách model đa ngôn ngữ fastembed hỗ trợ
([danh sách](https://qdrant.github.io/fastembed/examples/Supported_Models/)):

| Model | Chiều | Dung lượng tải |
| --- | --- | --- |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | 384 | khoảng 0,22 GB |
| `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | 768 | khoảng 1,0 GB |
| `intfloat/multilingual-e5-large` | 1024 | khoảng 2,24 GB |

Bắt đầu bằng MiniLM (nhỏ nhất) và đo; chỉ chuyển sang model lớn hơn khi `eval` cho thấy cần (R7, nấc 4). Danh sách
của fastembed không nêu model nào tốt cho tiếng Việt, nên **chưa có căn cứ** rằng MiniLM đủ tốt cho tiếng Việt; đây là
giả thuyết cần đo, không phải điều đã biết. Họ `e5` cần tiền tố `query:` / `passage:` cho câu hỏi và văn bản; wrapper
phải thêm tiền tố đó khi model là `e5`.

**Lưu vector:** trong bảng `vectors` cùng file SQLite, kèm `model` và `sha1` của chuỗi đã nhúng. Dựng lại chỉ tính
vector cho section có `sha1` hoặc `model` khác (FR-021).

**Phụ thuộc và mạng:**
- `fastembed` là phụ thuộc **bắt buộc** của `build`, `query` và `eval`, ghim phiên bản trong
  `tools/requirements-kbgraph.txt`. Không có phương án lùi về từ khoá (người dùng quyết 2026-12-07: phương án lùi làm
  kết quả kém đi mà vẫn trông như bình thường). Thiếu `fastembed` hoặc model: dừng với thông báo nêu lệnh sửa (FR-020).
  Tầng 1–2 (unit test, `kb_audit`) không cần nó vì test dùng embedder giả.
- Tải model là việc duy nhất cần mạng, do lệnh tường minh `kb_graph.py model --download` (FR-007); sau đó chạy offline
  từ thư mục cache của model.
- `kb_mcp.py` chạy qua `uv run --with "mcp~=1.0"`, nên tiến trình con kế thừa môi trường đó. Để các tool mới chạy được
  trong MCP, phải thêm `--with fastembed` vào lệnh trong `mcp.json` (cấu hình của người dùng, tôi không tự sửa).

**Đã bỏ:**
- *Chỉ từ khoá* (bản plan trước). Không bắt được câu hỏi dùng từ khác heading; người dùng muốn có embedding.
- *Embedding qua API* (OpenAI, Azure...). Vi phạm FR-007 (mạng ở mỗi truy vấn) và đưa nội dung vault ra ngoài.
- *Chỉ vector.* Kém với tên riêng, tên bảng, mã định danh; từ khoá bổ sung đúng chỗ đó.
- *`sentence-transformers`.* Kéo theo PyTorch, nặng hơn nhiều so với ONNX cho cùng một model.
- *Cộng điểm có trọng số thay RRF.* Điểm BM25 và cosine không cùng thang; RRF chỉ dùng thứ hạng nên không cần chuẩn hoá.

**Rủi ro:** thời gian tải model và tính 3.208 vector lần đầu chưa đo; MiniLM có đủ cho tiếng Việt chưa biết. Vì không
còn phương án lùi, mọi máy chạy `kb_graph.py` (kể cả môi trường MCP) phải cài được `fastembed`; nếu không cài được thì
tính năng không dùng được ở máy đó.

## R4. Mở rộng và xếp hạng

**Quyết định:** các bước tất định sau khi có điểm vào từ R3.
1. Duyệt rộng từ các điểm vào tới `depth` (2). Một bước = một cạnh section hoặc một cạnh bài ↔ bài. Đi giữa bài và
   section của nó không tốn bước. Cạnh hub bị bỏ trừ khi `include_hubs`. Khi truy vấn có `kind`, chỉ đi theo các kiểu
   cạnh section của kind đó (bảng trong data-model). Khi đến một bài mới qua cạnh bài ↔ bài, chỉ thêm tối đa 3 section
   của bài đó có điểm RRF cao nhất.
2. Chạy Personalized PageRank (restart 0,5, 20 vòng) trên tập đã duyệt; cạnh section trọng số 1,0, cạnh bài ↔ bài 0,5,
   bài ↔ section của nó 0,3; vector khởi đầu tỉ lệ điểm RRF của các điểm vào.
3. Điểm cuối = 0,7 × PPR chuẩn hoá + 0,3 × RRF chuẩn hoá. Lấy `limit` (15) section đầu bảng; hoà điểm thì xếp theo id.
4. Với mỗi section, ghi đường đi ngắn nhất từ một điểm vào (cạnh, kiểu, câu lý do).

**Lý do:** PPR chịu graph thưa và không cần kiểu cạnh, phù hợp vì cạnh bài ↔ bài không có kiểu và graph vỡ nhiều thành
phần. Cách này theo HippoRAG, dùng PPR từ các node khớp câu hỏi để lấy thông tin nhiều bước một lượt
([HippoRAG](https://arxiv.org/pdf/2405.14831),
[bài AWS](https://aws.amazon.com/blogs/machine-learning/hipporag-neurobiologically-inspired-rag-using-amazon-bedrock-amazon-neptune-and-personalized-pagerank/)).
Mẫu "tìm để chọn điểm vào, rồi mở rộng bằng graph" cũng là mẫu hybrid phổ biến
([ví dụ](https://activewizards.com/blog/graph-rag-neo4j-knowledge-graphs-agent-memory/)).

**Các hằng số** được chỉnh bằng vòng tuning R7 ngày 2026-12-08 (`reports/kbgraph-tuning-2026-12-08.md`, 45 lần thử):
`max_seeds_per_article` 2 → **3**, `blend_ppr` 0,7 → **0,3** (điểm cuối = 0,3 × PPR + 0,7 × RRF). Các hằng còn lại
(restart 0,5, trọng số cạnh 1,0 / 0,5 / 0,3, 3 section mỗi bài láng giềng, `min_cos` 0,30, trọng số cột FTS5) giữ
nguyên vì không giá trị nào thử được tốt hơn. Recall chuẩn hoá trên `tune`: 39,4% → 41,8%; chưa đạt SC-001.
Phát hiện chính: tăng độ mở rộng chỉ chuyển bỏ sót từ `beyond_depth` sang `ranked_below_limit`; điểm nghẽn là xếp
hạng trong tập ứng viên, không phải đường đi trên graph.

**Đã bỏ:**
- *Chỉ BFS theo độ sâu.* Không xếp hạng được, kéo cả cụm khi một bài có nhiều láng giềng.
- *Community detection kiểu Microsoft GraphRAG (global search).* Ngoài phạm vi spec; `_master-index` và `_index` đã
  đóng vai tóm tắt toàn cục.

## R5. Đo chất lượng: dùng `based_on` của serving làm đáp án chuẩn

**Quyết định:** `eval` lấy `question` và `based_on` từ front matter của mỗi trang `serving/*.md` (trừ `_index`), chạy
truy xuất, và đo `recall@limit` = số heading chuẩn có trong kết quả / số heading chuẩn. Báo cáo theo từng trang và
trung bình. Với mỗi heading chuẩn bị bỏ sót, ghi **nguyên nhân** (FR-022):

| Nguyên nhân | Nghĩa | Chỉ về nấc tuning |
| --- | --- | --- |
| `no_entry_point` | heading không khớp câu hỏi (không trong top FTS/vector) và không có đường từ điểm vào tới nó ở độ sâu bất kỳ | 1, 3, 4 |
| `seed_cap` | heading khớp câu hỏi (trong top FTS/vector) nhưng không được chọn làm điểm vào vì giới hạn `seeds` hoặc `max_seeds_per_article` | 1, 2 |
| `beyond_depth` | có đường từ điểm vào tới heading, nhưng sâu hơn `depth` hoặc bị giới hạn `neighbor_sections` | 2, 6 |
| `ranked_below_limit` | có trong tập đã duyệt nhưng xếp dưới `limit` | 5 |
| `invalid_ref` | `based_on` ghi heading không có trong gold; không tính vào mẫu số | sửa dữ liệu, không tuning |

Mỗi heading bỏ sót còn có cờ `connected` (có đường từ điểm vào ở độ sâu bất kỳ, tối đa 10 bước). Nếu phần lớn bỏ
sót có `connected = false` thì graph không nối được tới đáp án, đúng trường hợp "không có đường tới" ở bước 6 của R7.

**Hạn chế phải nói rõ:**
- Các trang serving do Claude viết, nên đáp án chuẩn mang thiên lệch của cách Claude đang gom heading.
- 28 trang là mẫu nhỏ; tham số chỉnh trên toàn bộ sẽ quá khớp. Cách xử lý: chia trang theo thứ tự tên, chỉnh tham số
  trên nửa chẵn (`tune`), báo cáo số cuối trên nửa lẻ (`holdout`).
- `based_on` ghi `topic/slug#heading`; heading ghi ở đó phải khớp đúng heading gold.

**Chưa có:** số đo nền. Ngưỡng 60% / 30% của SC-001 là đề xuất, sẽ được người dùng xác nhận sau lần chạy đầu.

## R6. Nội dung heading và giới hạn

**Quyết định:** nội dung heading = các dòng từ dòng heading tới trước heading tiếp theo cùng cấp hoặc cao hơn (gồm
các heading con), đọc nguyên văn từ file gold. Giới hạn mặc định 4.000 ký tự mỗi heading; vượt thì trả phần đầu kèm
`truncated: true` và số ký tự đầy đủ. Không tóm tắt, không viết lại. Văn bản này **không** lưu trong file SQLite
(giữ một nguồn duy nhất là file gold, C13); chỉ đọc lại lúc truy vấn.

**Lý do:** luật "chỉ từ gold" cần nội dung nguyên văn; giới hạn giữ kết quả vừa ngữ cảnh. Cờ cắt để Claude biết khi nào
cần mở thêm bài. Tham số `max_chars` cho phép nâng giới hạn.

**Chưa đo:** phân bố độ dài heading trong gold; 4.000 chỉ là giá trị tạm, sẽ thống kê ở bước 1.

## R7. Vòng tuning khi kết quả `eval` chưa đạt

**Khi nào chạy:** sau lần `eval` đầu (số đo nền), nếu `tune` thấp hơn ngưỡng SC-001 đã được người dùng xác nhận.

**Quy tắc:**
1. Đọc báo cáo `eval`, đếm nguyên nhân bỏ sót (R5). **Chọn nấc theo nguyên nhân chiếm nhiều nhất**, không đi tuần tự mù quáng.
2. Mỗi lần chỉ đổi **một** nấc, đo lại trên `tune`, ghi vào `reports/kbgraph-tuning-<ngày>.md`: nấc, giá trị cũ → mới,
   recall `tune` trước và sau, nguyên nhân bỏ sót trước và sau.
3. Giữ thay đổi chỉ khi recall `tune` tăng và không có trang nào giảm quá 10 điểm phần trăm. Không thì hoàn lại.
4. `holdout` chỉ đo hai lần: sau nấc 3 và khi dừng. Không dùng nó để chọn nấc.
5. Dừng khi `tune` đạt ngưỡng, hoặc khi hai nấc liên tiếp không cải thiện được, hoặc hết nấc 6.
6. Hết nấc mà chưa đạt: báo người dùng nguyên nhân còn lại thay vì tiếp tục chỉnh. Nếu phần lớn bỏ sót là
   bỏ sót có `connected = false`, vấn đề nằm ở dữ liệu liên kết của gold (R1), không ở tham số; đề xuất của tôi khi đó là quay lại
   câu hỏi cạnh xuyên topic, và việc đó cần người dùng quyết vì đổi luật C15.

**Các nấc (theo thứ tự rẻ → đắt):**

| Nấc | Đổi gì | Tham số |
| --- | --- | --- |
| 1 | Cách gộp điểm vào | trọng số cột FTS5, hằng số RRF, `min_cos`, số điểm vào mỗi bài tối đa |
| 2 | Số điểm vào và độ sâu | `seeds` (3–10), `depth` (1–3) |
| 3 | Chuỗi được nhúng | thêm phần đầu nội dung thân bài (200–500 ký tự) vào chuỗi nhúng của mỗi section |
| 4 | Model embedding | MiniLM → mpnet → e5-large, mỗi lần tính lại toàn bộ vector và đo thời gian, dung lượng |
| 5 | Xếp hạng sau khi duyệt | restart PPR, trọng số cạnh, tỉ lệ 0,7/0,3, `limit` |
| 6 | Đường đi | chính sách hub, số section tối đa mỗi bài láng giềng, cho phép đi theo kiểu cạnh nào |

**Rủi ro nói trước:** với 28 trang và đáp án chuẩn do Claude viết, tuning có thể làm công cụ khớp với thói quen của
Claude hơn là với nhu cầu thật. Số `holdout` và việc người dùng tự thử vài câu hỏi mới là kiểm tra cuối.
