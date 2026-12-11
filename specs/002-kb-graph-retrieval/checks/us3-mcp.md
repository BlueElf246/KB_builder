# `checks/us3-mcp.md` — test MCP end-to-end (T042)

Chạy ngày 2026-12-10, server MCP `kb-tools` (chạy trong môi trường `uv` có `fastembed`; số đo gồm cả thời
gian khởi động tiến trình lần đầu).

## Gọi tool

| Tool | Kết quả | Thời gian |
| --- | --- | --- |
| `kb_graph_build(apply=false)` | giống `build` CLI: 266 bài, 3.316 section, 1.604 cạnh section, 981 cạnh bài↔bài, 0 cạnh bị bỏ; `vector cần tính: 0/3316` | 6,9 s (lần đầu, kể cả nạp tiến trình) |
| `kb_retrieve("Mỗi khi dev tính năng mới thì làm theo kế hoạch nào", limit=10)` | `status=ok`, 10 hit, `strategy=default` | lần 1 **2,96 s** (nạp model + Index), lần 2 **0,69 s** |
| `kb_retrieve("SDD khac thap niem tin the nao", kind="comparison", limit=10)` | `ok`, 10 hit; top 3: `trusted-agent-environment#Tháp niềm tin`, … | — |
| `kb_retrieve("zzzz khong co trong vault", limit=10)` | `status=ok` (KHÔNG phải `no_entry_point`) — đã ghi ở `checks/us2-query.md`: cosine của MiniLM với đoạn không liên quan vẫn 0,31–0,39 > `min_cos` 0,30 | — |
| `kb_graph_eval(page="serving/blueprint-dev-tinh-nang-moi.md")` | exit 0, ghi `reports/kbgraph-eval-2026-12-10.md` (report một trang) | — |

- Hai lần gọi `kb_retrieve` cùng câu hỏi cho **cùng `Result`**: FR-009 ✅.
- `Result` qua MCP khớp cấu trúc CLI (`status`, `params` gồm `strategy`/`limit`, `hits` kèm `path` và `text`): FR-016 ✅.
- Tham số sai (question rỗng, `limit=0`, `strategy` lạ) trả `ValueError` có thông báo rõ: test T039 ✅.

## Ghi nhận

- Server MCP **từ chối gọi song song 2 lần** (`anyio.BrokenResourceError`, process thoát) — gọi tuần tự thì ổn.
- `kb_graph_eval` ghi đè `reports/kbgraph-eval-<ngày>.md` của ngày đó — chạy eval đầy đủ sau nếu cần giữ báo cáo đầy đủ.
- Lần gọi `kb_retrieve` đầu trong tiến trình mất ~3 s (nạp model 2,6 s + Index 0,2 s); các lần sau < 1 s (SC-002).
- **T041** (người dùng): thêm `--with fastembed` vào `args` của `kb-tools` trong `~/.kiro/settings/mcp.json` và config
  Claude Code tương ứng cho môi trường chưa có `fastembed`; môi trường hiện tại đã có sẵn nên tool chạy được.
