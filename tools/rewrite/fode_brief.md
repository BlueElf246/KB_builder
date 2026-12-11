# Brief: viết lại đầy đủ một bài gold FoDE (Fundamentals of Data Engineering)

Dùng cho hàng đợi [fode_queue.md](fode_queue.md). Vault: `C:\Users\DatLM11\Documents\research_space`. Chạy mọi lệnh từ gốc
vault, Python bằng `python -I`. Mỗi lần chỉ sửa **đúng một file**: `gold/data-engineering-fundamentals/<ARTICLE>.md`.

## Mục tiêu

Bài hiện tại là bản cô đọng. Viết lại thành bản **diễn giải đủ ý** bằng tiếng Việt: giữ **mọi** luận điểm, lập luận "vì
sao", ví dụ, giai thoại, con số, tên người / công cụ / sản phẩm, danh sách, bảng và code của các section nguồn; chỉ bỏ câu
đệm, câu lặp, lời dẫn kiểu "như đã nói", "let's look at". **Không dịch từng chữ**: viết lại theo ý, gom đoạn so sánh thành
bảng khi giúp dễ đọc. Thuật ngữ kỹ thuật giữ tiếng Anh như bài hiện tại (data warehouse, ingestion, schema…).

**Đo được**: `ratio` = số từ bài (`split()`) / số từ các section nguồn mà bài nhận, phải trong khoảng **0,9–1,3**
(bài mẫu queries = 1,03; vượt 1,3 là đang dịch sát / viết thừa — rút gọn lại), và `verify_gold` đạt.

Giọng văn và mức chi tiết: xem **bài mẫu** `gold/data-engineering-fundamentals/queries.md` — chỉ đọc 2 mục đầu
(`sed -n '1,70p'`), không cần đọc cả bài.

## Luật cứng (grounding — không được vi phạm)

1. **Chỉ viết những gì nguồn ghi.** Mọi fact, số, tên, ví dụ phải có trong các section nguồn. Không thêm kiến thức ngoài,
   không suy luận, không tự tính tỉ lệ / con số mới. Nguồn mơ hồ thì giữ nguyên mức mơ hồ.
2. **Giữ nguyên cấu trúc**:
   - front matter: giữ `topic`, `sources` y nguyên; đặt `updated: <ngày chạy>`;
   - tiêu đề `#` và đoạn tóm tắt đầu bài (2–3 câu);
   - **mọi heading `##`/`###` giữ nguyên chữ và trích dẫn `^[...]`** (trang khác link tới); không thêm, xoá, đổi tên heading
     (ý con dùng dòng in đậm `**…**`, không dùng heading mới);
   - mục `## Liên kết`, `## Liên quan`, `## Nguồn` giữ nguyên; `## Key Takeaways` chỉ sửa câu chữ nếu cần, không thêm fact.
3. **Giữ mọi bảng và khối code đang có** (nhiều khối là nguyên văn nguồn để đạt verify). Viết thêm văn xuôi quanh chúng.
4. Ghi số hình/bảng của sách khi nhắc tới hình (vd. "Figure 5-3").
5. Không sửa file nào khác.

## Các bước (tiết kiệm token)

```bash
A=<ARTICLE>; F=gold/data-engineering-fundamentals/$A.md
cp "$F" "$TEMP/$A.bak.md"                                   # để khôi phục nếu không đạt
# 1. Trích nguồn ra file tạm (đọc file này bằng Read, một lần)
python -I - "$A" > "$TEMP/${A}_src.txt" <<'EOF'
import sys; sys.path.insert(0, "tools"); sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from kblib import gold, silver
a = gold.read(Path(f"gold/data-engineering-fundamentals/{sys.argv[1]}.md"))
si = silver.read(Path("silver/data-engineering-fundamentals/fundamentals-of-data-engineering.md"))
B = Path(si.meta["bronze"]).read_text(encoding="utf-8").split("\n")
for d, s in a.sources:
    r = si.row(s)
    if d != "fundamentals-of-data-engineering" or not r or not r.span or r.gold.startswith("skip"):
        continue
    print(f"\n===== {s} | {r.section}")
    print("\n".join(l for l in B[r.span[0]-1:r.span[1]] if l.strip() and not l.startswith(("[Source]", "![["))))
EOF
```

2. Đọc bài hiện tại (`$F`) và file nguồn tạm, mỗi file một lần.
3. Viết cả bài mới **một lần** bằng Write (không sửa từng đoạn nhiều lần).
4. Kiểm một lần:

```bash
python -I tools/verify_gold.py --article data-engineering-fundamentals/$A --json   # "status": "pass"
python -I tools/kb_audit.py --baseline tools/kb_baseline.json --changed "$F"       # mã thoát 0
diff <(grep '^##' "$TEMP/$A.bak.md") <(grep '^##' "$F") && echo headings-same
python -I - "$A" <<'EOF'
import sys; sys.path.insert(0, "tools")
from pathlib import Path
from kblib import gold, silver
p = Path(f"gold/data-engineering-fundamentals/{sys.argv[1]}.md"); a = gold.read(p)
si = silver.read(Path("silver/data-engineering-fundamentals/fundamentals-of-data-engineering.md"))
B = Path(si.meta["bronze"]).read_text(encoding="utf-8").split("\n"); src = 0
for d, s in a.sources:
    r = si.row(s)
    if d == "fundamentals-of-data-engineering" and r and r.span and not r.gold.startswith("skip"):
        src += sum(len(l.split()) for l in B[r.span[0]-1:r.span[1]])
print("ratio", round(len(p.read_text(encoding="utf-8").split()) / src, 2))
EOF
```

5. Verify báo "missing": bổ sung đúng nội dung nguồn. Báo "maybe_invented": sửa cho khớp chữ nguồn. Tối đa 2 lần sửa;
   vẫn không đạt thì `cp "$TEMP/$A.bak.md" "$F"` (khôi phục) và đánh dấu `blocked` trong hàng đợi.
6. Cập nhật dòng của bài trong `tools/rewrite/fode_queue.md` (status, ratio sau). Trang serving dựa trên bài sẽ thành
   "stale" vì `updated` mới: heading không đổi nên làm mới bằng safe fix `stale_serving` như thường lệ.
