# Demo: draft gold tự động (múi 1 của spec 007-fast-compile)

File: `data-mesh-auto-draft.md` — bản nháp **máy sinh** cho
`bronze/How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh.md`,
topic `data-engineering-fundamentals`, nhận 23 section (`sources: ...#s0-s22`).

## Nó làm gì

- Mỗi section → một heading `## <heading gốc>   ^[doc_id#sN]` + **toàn bộ nội dung nguyên văn**
  (bảng, code, ảnh, con số, định danh còn nguyên). Heading trùng tên thì thêm `(2)`, `(3)`.
- `## Liên kết`: máy sinh quan hệ cha → con (`DETAILS`) từ cây heading — 21/23 heading được liên kết.
- `## Nguồn`: tự sinh từ front matter của bronze.
- **Không** sinh `## Liên quan` (cần phán đoán; luật cho phép không link hơn là đoán).

## Kết quả verify (chạy trên vault giả, `verify_gold.py --root`)

```
status: pass
missing: []            maybe_invented: []
link_ratio: 21/23      orphans: "Giới thiệu", "The paradigm shift towards a data mesh"
desc_drift: 2 (s0 19%, s6 13%) — chỉ là số đo, không phải fail
```

→ Bản nháp **qua cổẩn phủ đủ / không bịa** mà không cần LLM viết lại. Đây là điểm mục tiêu của mũi 1:
bỏ ~250 s viết gold, thay bằng ~0 s.

## So với bài viết tay (`gold/data-engineering-fundamentals/data-mesh.md`)

| | Bài viết tay | Bản nháp máy sinh |
| --- | --- | --- |
| Ngôn ngữ | tiếng Việt, viết lại | nguyên văn tiếng Anh |
| Heading | đặt theo subject | heading gốc |
| `## Liên kết` | quan hệ đúng nghĩa | cha→con tự động |
| `## Liên quan` | có | không |
| Dẫn đầu | có tóm tắt | 1 dòng mô tả gốc |
| Thởi gian | ~250 s | ~0 s |

## Điều kiện để áp mà không hỏng

1. Chỉ áp cho **section mới/đổi**; bài viết tay có sẵn giữ nguyên.
2. `## Liên quan` vẫn do người/agent đặt.
3. `kb_audit` vẫn bắt C11/C13/C15/C18; C13 (trùng nội dung) chỉ báo rồi người quyết.
4. Mô tả silver bám section — gắn với mũi 2 (draft mô tả tự động).

## Sinh lại

```
python -I <temp>/gen_demo.py     # ghi đè data-mesh-auto-draft.md
```

(script sinh nằm ngoài vault, chỉ để demo.)
