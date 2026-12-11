---
topic: rag-retrieval
sources: [deepwiki-treesearch-fts5-vs-vector-embeddings#s0-s24]
updated: 2026-12-10
---

# FTS5 vs Vector Embeddings (TreeSearch)

Trang 3.2 của wiki DeepWiki TreeSearch so sánh hai hướng retrieval: **FTS5 keyword-based** (BM25, zero dependency) với **vector embedding RAG** truyền thống — khác biệt kiến trúc, cơ chế truy xuất, benchmark QASPER + CodeSearchNet và khi nào dùng cái nào. Kết luận: FTS5 nhanh 74–217x, Recall@5 tài liệu cao hơn +29,5%, ngang ngửa trên code; embedding nhỉnh precision ở câu hỏi ngôn ngữ tự nhiên. Wiki last indexed **13 March 2026** (commit `cad5eb`); khung sidebar liệt kê các trang của wiki — trong đó có Search System (PreFilter Protocol and Implementations, GrepFilter and Code Search, FTS5 Scoring and BM25) và Advanced Topics (Creating Custom PreFilters…).

## Mục đích và phạm vi   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s2]

So sánh dựa trên nguồn code: README.md (phần so sánh hai hướng retrieval và phần benchmark), `examples/benchmark/qasper_benchmark.py`, `examples/benchmark/codesearchnet_benchmark.py`; chi tiết cơ chế truy xuất ở các trang Search Pipeline Overview và FTS5 Scoring and BM25 của wiki.

## Khác biệt kiến trúc: tiền xử lý và biểu diễn   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s3] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s4]

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-1.svg]]

Hai pipeline: TreeSearch — Raw Document → **Parser Registry** (MarkdownParser, PythonParser…) → **Hierarchical Tree** (cấu trúc tài liệu: title, level, text, quan hệ cha–con) → **FTS5Index** (SQLite FTS5, BM25); RAG embedding — Raw Document → **Chunk Splitter** (cỡ cố định, vd 512 token) → **Embedding Model** (API call) → **Vector Index** (mảng numpy, cosine similarity).

| Aspect | Vector Embeddings | TreeSearch FTS5 |
| --- | --- | --- |
| Preprocessing | Chunking cỡ cố định phá cấu trúc | Dựng cây giữ cấu trúc |
| Representation | Dense vector (vd 512 chiều) | Inverted index theo token |
| Storage | Mảng numpy in-memory hoặc vector DB | SQLite với FTS5 virtual tables |
| Dependencies | Embedding API + vector DB | Chỉ SQLite (zero external) |
| Indexing Cost | API call cho từng chunk | Tính cục bộ |

## Chunking phá cấu trúc — TreeSearch giữ cấu trúc   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s6] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s7]

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-2.svg]]

`chunk_document_by_paragraph` cắt bài nghiên cứu theo đoạn, tối đa 512 token: mất phân cấp heading (không còn quan hệ cha–con), section dài bị cắt thành mảnh tùy ý, không di chuyển được giữa section liên quan, phải gắn metadata để giữ ngữ cảnh tối thiểu.

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-3.svg]]

Ngược lại, `build_index` dùng parser theo định dạng: `MarkdownParser` trích H1–H6; `PythonParser` trích class/function qua AST (kèm signature); `CodeParser` regex cho Java/Go/JS/C++. Mỗi node giữ: `title` (tên section/hàm), `level` (độ sâu), `text` (nội dung), `line_start`/`line_end` (vị trí nguồn), `parent_node_id` (quan hệ phân cấp).

## Cơ chế truy xuất   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s8] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s9]

**Vector similarity search** — `EmbeddingIndex.search` (trong qasper_benchmark.py): (1) nhúng query thành vector 512 chiều qua API call; (2) cosine similarity với mọi chunk embedding; (3) sort theo điểm, trả top-K. Ưu: bắt ngữ nghĩa (synonym, paraphrase), khớp câu hỏi tự nhiên khác từ vựng. Nhược: API call đắt cho **mỗi query**, mất khớp từ chính xác (tên biến, thuật ngữ), latency 100-200ms.

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-4.svg]]

**FTS5 keyword matching** — `FTS5Index.search` (treesearch/fts.py): (1) tokenization (CJK: jieba/bigram; English: regex + stem); (2) thực thi SQLite FTS5 query có column weighting; (3) BM25 tính điểm theo TF, IDF, chuẩn hoá độ dài tài liệu, trọng số cột: **title 5.0, body 10.0, summary 2.0**. Ưu: **0.9ms/query trung bình trên QASPER**, khớp từ chính xác, không chi phí API, mạnh cho code search. Nhược: lệch từ vựng ("car" vs "automobile"), cần token trùng giữa query và tài liệu.

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-5.svg]]

## Benchmark QASPER: QA bài nghiên cứu   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s11]

50 câu hỏi × 18 bài nghiên cứu (zhipu-embedding-3):

| Metric | Embedding | TreeSearch FTS5 | Thắng |
| --- | --- | --- | --- |
| MRR | 0,4235 | 0,3863 | Embedding (+9,6%) |
| Precision@1 | 0,2553 | 0,1915 | Embedding (+33,3%) |
| Recall@5 | 0,4259 | **0,5514** | FTS5 (+29,5%) |
| NDCG@3 | 0,3053 | 0,2836 | Embedding (+7,7%) |
| F1@3 | 0,2196 | 0,2207 | FTS5 (+0,5%) |
| Index Time | 22.8s | 0.1s | FTS5 (228x) |
| Avg Query Time | 199.7ms | 0.9ms | FTS5 (217x) |

Trade-off precision vs recall: embedding tìm **đúng nhất một cái**; FTS5 lấy được **nhiều nội dung liên quan hơn trong top-5** vì khớp mọi section chứa từ khoá, còn embedding có thể lỡ section dùng từ vựng khác. Về tốc độ: FTS5 query nhanh 217x (0.9ms so với 199.7ms) và index nhanh 228x (0.1s so với 22.8s), không cần API call. Với câu hỏi cần phủ toàn diện ("tìm mọi section nói về methodology"), recall của FTS5 có giá trị; với câu hỏi pinpoint, precision của embedding hơn.

## Benchmark CodeSearchNet: code retrieval   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s12]

50 query × 500 hàm Python — gần như ngang ngửa:

| Metric | Embedding | TreeSearch FTS5 | Thắng |
| --- | --- | --- | --- |
| MRR | 0,8483 | 0,8433 | Embedding (+0,6%) |
| Precision@1 | 0,7800 | **0,8000** | FTS5 (+2,6%) |
| Recall@5 | 0,9400 | 0,9000 | Embedding (+4,4%) |
| Hit@1 | 0,7800 | **0,8000** | FTS5 (+2,6%) |
| Index Time | 33.8s | 3.5s | FTS5 (10x) |
| Avg Query Time | 179.0ms | 2.4ms | FTS5 (74x) |

Lý do ngang ngửa: query và code **dùng chung từ vựng** (tìm "parse JSON" gặp `json`/`parse` trong docstring/code — truy vấn "parse JSON config" khớp trực tiếp def parse_json_config(...)) — BM25 hiệu quả cao; Precision@1 của FTS5 cao hơn (0,80 vs 0,78) cho thấy exact keyword matching mạnh khi thuật ngữ kỹ thuật chính xác.

## Đặc tính hiệu năng   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s14] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s15]

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-6.svg]]

Nguồn chênh lệch query: **network latency** (API call 100-200ms vs cục bộ), **tính toán** (inverted index dựng sẵn vs quét mọi vector), **scale** (FTS5 tăng log theo N, embedding quét O(N)).

![[bronze/attachments/DeepWiki TreeSearch — FTS5 vs Vector Embeddings-7.svg]]

Chi phí index:

| Factor | Embedding | FTS5 |
| --- | --- | --- |
| API Cost | ~$0.10-0.50 / 1M token | $0 |
| Time | 10-30s / 1.000 docs (giới hạn API) | 1-5s / 1.000 docs (giới hạn CPU) |
| Storage | 10-50 MB (dense vector) | 5-20 MB (inverted index) |
| Updates | Re-embed chunk đã đổi | Insert FTS5 incremental |

## Khi nào dùng cái nào   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s17] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s18] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s19]

**Dùng FTS5 khi**: code search (trùng từ vựng cao); technical documentation (thuật ngữ cần khớp chính xác); yêu cầu zero-cost; query volume lớn (sub-millisecond); cập nhật incremental:

```
Query: "parse JSON config"
Code: def parse_json_config(...) → Direct keyword match
```

```
Query: "Redis connection pooling"
Doc: Contains exact phrase → High relevance
```

Hạn chế: lệch từ vựng (synonym "automobile"/"car"), khoảng trống ngữ nghĩa, câu hỏi hội thoại kém hiệu quả.

**Dùng vector embeddings khi**: semantic search (query khác từ vựng tài liệu); câu hỏi ngôn ngữ tự nhiên; cross-lingual; domain fine-tuned:

```
Query: "How to speed up training?"
Doc: "Techniques for accelerating model convergence" → Semantic match
```

```
Query: "What causes high memory usage?"
Doc: "The system consumes excessive RAM due to..." → Embedding finds this
```

Hạn chế: chi phí API ($0.10-0.50/1M token), latency 100-200ms/query, lỡ exact match, cần vector DB khi scale.

**Hybrid — `CombinedScorer`** (treesearch/search.py): gộp **GrepFilter** (literal/regex cho symbol chính xác) + **FTS5 scorer** (BM25 cho ngữ cảnh rộng) — có cả precision (exact match) lẫn recall (biến thể từ khoá):

```
# Hybrid: GrepFilter (exact) + FTS5 (keyword)
from treesearch import search
results = await search(
    query="authentication token validation",
    documents=docs,
    pre_filter="combined",  # Uses CombinedScorer
)
```

## Chi tiết hiện thực   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s21] ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s22]

`EmbeddingIndex` (trong qasper_benchmark.py) minh hoạ cách embedding — chunk embedding giữ dưới dạng mảng numpy float32 (N×512), chuẩn hoá L2 rồi cosine là dot product:

```
class EmbeddingIndex:
    def __init__(self, embedding_client, cache_dir):
        self.client = embedding_client  # ZhipuEmbeddingClient
        self.chunks: list[Chunk] = []
        self.embeddings: np.ndarray = None  # (N, 512) float32

    def index_chunks(self, chunks):
        texts = [c.text for c in chunks]
        # API calls for each chunk
        embeddings = self.client.embed(texts)
        self.embeddings = np.array(embeddings)
        # L2 normalization for cosine similarity
        norms = np.linalg.norm(self.embeddings, axis=1, keepdims=True)
        self.embeddings = self.embeddings / (norms + 1e-9)

    def search(self, query, top_k):
        # API call for query
        query_emb = self.client.embed_single(query)
        query_emb = query_emb / (np.linalg.norm(query_emb) + 1e-9)
        # Cosine similarity (dot product after normalization)
        similarities = self.embeddings @ query_emb
        # Top-K indices
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        return results
```

`FTS5Index` (treesearch/fts.py): FTS5 virtual table với các cột có trọng số, search là một câu SQL gọi bm25 chấm điểm:

```
class FTS5Index:
    def __init__(self, db_path=None):
        self.db_path = db_path or ":memory:"
        # SQLite FTS5 virtual table with column weights
        # CREATE VIRTUAL TABLE fts_nodes USING fts5(
        #   title, summary, body, code_blocks, front_matter,
        #   tokenize='porter unicode61'
        # )

    def index_documents(self, documents):
        for doc in documents:
            # Extract text from tree nodes
            nodes = flatten_tree(doc.structure)
            for node in nodes:
                # Tokenize and insert into FTS5
                self._insert_node(node)

    def search(self, query, top_k):
        # Tokenize query
        tokens = self.tokenizer.tokenize(query)
        # FTS5 query with BM25 ranking
        sql = """
            SELECT node_id, bm25(fts_nodes, 5.0, 2.0, 10.0, 1.0, 2.0) AS fts_score
            FROM fts_nodes
            WHERE fts_nodes MATCH ?
            ORDER BY fts_score
            LIMIT ?
        """
        # Column weights: title=5.0, summary=2.0, body=10.0, etc.
        return self.db.execute(sql, (query, top_k))
```

(Lưu ý: hai khối code trên trang gốc được dồn về một dòng; giữ nguyên như clip — xem `^` nguồnsilver để đối chiếu.)

## Tổng kết   ^[deepwiki-treesearch-fts5-vs-vector-embeddings#s23]

| FTS5 mạnh | Embedding mạnh |
| --- | --- |
| Tốc độ: query nhanh 74–217x, index nhanh 10–228x | Precision câu hỏi tự nhiên (+9,6% MRR QASPER) |
| Chi phí: 0 API, không dependency ngoài | Linh hoạt từ vựng: đồng nghĩa, paraphrase |
| Code search: ngang ngửa (MRR 0,84 vs 0,85) | Cross-lingual |
| Recall tài liệu: +29% QASPER | Fine-tune theo domain |
| Exact matching khi query/tài liệu cùng từ vựng | |

Khuyến nghị của trang: **FTS5** cho code search, technical documentation, khối lượng query lớn (tốc độ + chi phí); **embedding** cho semantic search ngôn ngữ tự nhiên khi precision của câu hội thoại đáng giá cái giá. Với đa số use case technical docs + codebase, FTS5 cho độ chính xác tương đương với hiệu năng 100x+ và zero dependency.

## Liên kết

- [[#Mục đích và phạm vi]] **DETAILS** → [[#Khác biệt kiến trúc: tiền xử lý và biểu diễn]] — phạm vi so sánh nêu rõ chỗ khác biệt căn bản là preprocessing và representation
- [[#Khác biệt kiến trúc: tiền xử lý và biểu diễn]] **EXPLAINS** → [[#Chunking phá cấu trúc — TreeSearch giữ cấu trúc]] — bảng kiến trúc giải thích vì sao một bên mất cấu trúc, một bên giữ
- [[#Cơ chế truy xuất]] **PREREQUISITE_OF** → [[#Benchmark QASPER: QA bài nghiên cứu]] — hiểu BM25 vs cosine trước khi đọc số benchmark
- [[#Benchmark QASPER: QA bài nghiên cứu]] **CONTRASTS_WITH** → [[#Benchmark CodeSearchNet: code retrieval]] — embedding thắng precision trên tài liệu tự nhiên, FTS5 ngang ngửa/thắng trên code
- [[#Đặc tính hiệu năng]] **EXPLAINS** → [[#Benchmark QASPER: QA bài nghiên cứu]] — nguồn chênh lệch latency giải thích con số 0.9ms vs 199.7ms
- [[#Khi nào dùng cái nào]] **DETAILS** → [[#Tổng kết]] — bảng khuyến nghị là rút gọn của ba mục trade-off
- [[#Chi tiết hiện thực]] **VERIFIES** → [[#Cơ chế truy xuất]] — code thật của hai index chứng minh cơ chế đã mô tả

## Key Takeaways

- Chunking phá cấu trúc (mất phân cấp heading, cắt tùy ý); TreeSearch giữ cấu trúc bằng cây (title/level/text/line/parent).
- BM25 + trọng số cột (title 5.0, body 10.0, summary 2.0) cho **0.9ms/query**; embedding 100-200ms/query do API call.
- QASPER: embedding thắng Precision@1 (+33,3%), FTS5 thắng Recall@5 (+29,5%); CodeSearchNet: ngang ngửa, FTS5 thắng Precision@1 (+2,6%).
- FTS5 index nhanh 10–228x, chi phí 0, cập nhật incremental; `CombinedScorer` gộp GrepFilter + FTS5 để có cả precision lẫn recall.

## Liên quan

- [[treesearch-overview]] — tổng quan kiến trúc TreeSearch: cây + FTS5, các subsystem, nguyên tắc thiết kế
- [[graphrag-retrievers]] — các retriever mẫu trong GraphRAG (họ embedding/graph); đối chiếu với hướng thuần từ khoá
- [[advanced-retriever-techniques]] — naive, parent document, self query, contextual compression — các kỹ thuật retriever không graph

## Nguồn

- [[deepwiki-treesearch-fts5-vs-vector-embeddings]] (silver) — https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings
