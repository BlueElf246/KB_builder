# Quickstart: kiểm chứng kb-compile

Chạy từ gốc vault `research_space`. Không cần mạng. Lệnh và mã thoát: [contracts/cli.md](contracts/cli.md).

## 0. Test offline

```
python -I -m unittest discover -s tools/test -v
```

Kỳ vọng: mọi test pass, trong đó có 9 test hồi quy của SC-002 (`test_regression.py`).

Kiểm chứng test (SC-003): đổi tạm điều kiện fence trong `kblib/parse.py` để không nhận `~~~`. Test fence và test
NSC-4653 phải fail. Đặt lại thì pass.

## 1. Tầng 1: bộ tách khớp silver cũ (SC-004)

```
python -I tools/kb_compile.py state --init
```

Đây là bước chạy thử (dry-run). Kỳ vọng: in "khớp 224/225"; file lệch là `lauren-tan-30-agents-overnight-prs`.

## 2. Tầng 1: bronze mới

1. Chép một bronze mẫu từ `tools/test/fixtures/new_doc/` vào một thư mục tạm, rồi chạy
   `python -I tools/kb_compile.py pending --bronze <thư mục tạm>`.
   Kỳ vọng: `NEW … doc_id=…`.
2. Chạy `python -I tools/kb_compile.py silver --bronze <thư mục tạm> --out <thư mục tạm>/silver --apply` hai lần.
   Kỳ vọng: lần hai báo `0 thay đổi` (FR-010). Khoảng dòng phủ kín file.
3. So sha1 mọi file trong `bronze/` trước và sau. Kỳ vọng: giống hệt (SC-007).

## 3. Tầng 2: lint + baseline (SC-005)

```
python -I tools/kb_audit.py --baseline tools/kb_baseline.json
```

Kỳ vọng: chạy dưới 10 giây, mã thoát 0 ("0 vi phạm mới"). Thêm một dòng
`[x](../y.md)` vào một bài gold bản sao trong fixture → mã thoát 1 với `C15`.
Chạy `--update-baseline` lúc đó phải bị từ chối.

## 4. Tầng 3: đối chiếu (SC-006)

```
python -I tools/verify_gold.py --topic data-engineering-fundamentals
```

Kỳ vọng: các bài FoDE thiếu bị báo **KHÔNG ĐẠT**, kèm danh sách mảnh thiếu theo section; FoDE s705/s706 bị báo mô tả lệch.

```
python -I tools/verify_gold.py --article <fixture>
```

Kỳ vọng: đúng 2 chỗ (1 khối code thiếu, 1 con số lạ).

## 5. Sổ sách và C16

```
python -I tools/kb_compile.py changed
python -I tools/kb_compile.py bookkeep
```

Kỳ vọng: trên fixture, đổi đúng section s8 → `changed` liệt kê đúng một bài nhà; `bookkeep` khôi phục ô gold và dòng
index đã xoá.

## 6. C18 cho databricks-docs

Chạy `compile_dbx_docs.py` vào thư mục tạm. Kỳ vọng: mỗi bài có `## Liên kết` gồm các dòng `DETAILS` cha → con;
`kb_audit` 0 link gãy; baseline C18 giảm 174 sau khi thay bản thật.
