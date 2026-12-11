# Contract: hàm công khai của tầng 1

Lõi chỉ stdlib và `kblib`. `fastembed` chỉ được import lười bên trong `embed.py`. Không hàm nào ghi file ngoài
`store`. Không hàm nào gọi mạng, trừ `embed.download_model()`.

## `kblib/textindex.py`

```python
def normalize(s: str) -> str
```
Chữ thường, NFD rồi bỏ dấu kết hợp, `đ` → `d`, ký tự không phải chữ/số → khoảng trắng, gộp khoảng trắng.
`normalize("Vòng lặp 4 pha") == "vong lap 4 pha"`.

```python
def tokens(s: str) -> list[str]            # normalize(s).split()
def fts_query(question: str) -> str        # chuỗi MATCH an toàn: các token đặt trong dấu nháy, nối bằng OR
```
`fts_query` không bao giờ để ký tự đặc biệt của cú pháp FTS5 lọt vào; câu hỏi không có token trả chuỗi rỗng.

## `kblib/embed.py`

```python
class Embedder(Protocol):
    name: str
    dim: int
    def embed(self, texts: list[str], kind: str = "passage") -> list[list[float]]   # kind: "passage" | "query"

def get_embedder(model: str = DEFAULT_MODEL) -> Embedder             # ném EmbedderUnavailable (có lệnh sửa trong thông báo) khi thiếu fastembed hoặc chưa tải model
def download_model(model: str = DEFAULT_MODEL) -> None               # NGUỒN MẠNG DUY NHẤT
def pack(vec: list[float]) -> bytes                                  # float32 qua array('f')
def unpack(blob: bytes) -> list[float]
def cosine(a: list[float], b: list[float]) -> float
```
- `DEFAULT_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"`.
- Với model họ `e5`, `embed` tự thêm tiền tố `query: ` hoặc `passage: ` theo `kind`; model khác không thêm.
- `embed` tất định: cùng văn bản và cùng model cho cùng vector trên cùng máy.
- Test dùng `FakeEmbedder` (băm văn bản ra vector, không cần model) có trong `tools/test/helpers.py`.

## `kblib/store.py`

```python
SCHEMA_VERSION = 3        # 3: sections.parent_id (spec 005 US2); 2: body_lead (T034)
def open_db(path: Path, *, create: bool = False) -> sqlite3.Connection    # kiểm FTS5; thiếu thì ném StoreError
def save_graph(con, graph: Graph) -> None                                 # thay toàn bộ bảng cấu trúc trong một giao dịch
def load_graph(con) -> Graph
def upsert_vectors(con, rows: list[tuple[str, str, int, str, bytes]]) -> None   # (section_id, model, dim, sha1, vec)
def load_vectors(con, model: str) -> dict[str, list[float]]
def structure_hash(con) -> str                                            # mã băm cấu trúc, xem data-model
def fts_search(con, match, *, w_heading=3.0, w_desc=1.5, w_title=1.0, limit=50) -> list[tuple[str, float]]
```
`save_graph` không đụng bảng `vectors`. Vector của section không còn tồn tại bị xoá cùng lúc.
Migration giữ nguyên vector; hỗ trợ hạ bản (4→3) khi bỏ US1 (chỉ `DROP TABLE fts_code`).

## `kblib/graph.py`

```python
HUB_DEGREE_DEFAULT = 40
RELATIONS: frozenset[str]          # từ vựng 13 quan hệ section

def build(vault: Path, *, hub_degree: int = HUB_DEGREE_DEFAULT, hubs: frozenset[str] = frozenset()) -> Graph
def embed_text(section: SectionNode, article: ArticleNode) -> str         # "<tên bài> - <heading>. <mô tả silver> <phần đầu thân bài>" (T034)
def stale(graph: Graph, vault: Path) -> list[str]                         # bài đổi updated/mtime, bài mới, bài mất
def neighbors(graph: Graph, node: str, *, rels: frozenset[str] | None, include_hubs: bool) -> list[Edge]
```
`build` đọc mọi `gold/<topic>/<slug>.md` (bỏ file bắt đầu bằng `_`) bằng `kblib.gold.read`, đọc silver bằng
`kblib.silver.read` để lấy `desc`. Không ghi gì. Bài không đọc được: ghi vào `report.unreadable`, không làm hỏng cả
lần dựng.

## `kblib/retrieve.py`

```python
def retrieve(con, vault: Path, question: str, *, embedder: Embedder, kind: str | None = None,
             seeds: int = 5, depth: int = 2, limit: int = 25, include_hubs: bool = False,
             max_chars: int = 4000, strategy: str = "default", params: dict | None = None,
             index: "Index | None" = None, trace: bool = False) -> Result
 # strategy: "default" | "global" (global: default với duyệt tối thiểu 3 bước + bổ sung bài theo tóm tắt — GraphRAG global)
def seeds_rrf(fts_ranked: list[str], cos_ranked: list[str], *, k: int = 60, top: int) -> list[tuple[str, float]]
def ppr(adj: dict[str, list[tuple[str, float]]], start: dict[str, float], *, restart: float = 0.5,
        iters: int = 20) -> dict[str, float]
def section_text(vault: Path, section: SectionNode, max_chars: int) -> tuple[str, bool, int]
```
- `retrieve` ném `ValueError` khi tham số ngoài giới hạn trong `data-model.md`.
- Điểm vào luôn gộp từ khoá và vector. DB thiếu vector của model đang dùng: ném `StoreError` nêu lệnh `build --apply`.
- `Hit.parent` = `{"id", "title"}` của section cha trong bài (theo cấp heading), `{}` nếu không có —
  metadata, không tốn slot hit (spec 005 US2).
- Tham số `w_code`/`w_front`/`code_rrf_k` **không còn** (US1 đã bỏ 2026-12-11 — 3 lần đo không tăng recall).
- `Result.stale` tính bằng `stale(graph, vault)`.
- `ppr`: lặp luỹ thừa; node không có cạnh ra giữ khối lượng ở chính nó; tất định.
- `section_text` trả `(text, truncated, full_length)`; văn bản lấy nguyên văn từ dòng heading tới trước heading tiếp
  theo cùng cấp hoặc cao hơn, bỏ `\r` như `gold.read`.

## Bất biến

1. `build` hai lần trên gold không đổi cho cùng `structure_hash`, và lần hai không gọi `Embedder.embed`.
2. `retrieve` chỉ đọc file `.db` và file gold; không ghi gì.
3. Mọi `Hit.text` là chuỗi con nối tiếp từ đầu của đoạn mô tả ở `section_text`.
4. Cùng câu hỏi, cùng DB, cùng embedder: cùng `Result` (FR-009).
