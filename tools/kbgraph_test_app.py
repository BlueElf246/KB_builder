"""App thử US2 — truy xuất heading gold theo câu hỏi (spec 003-kbgraph-test-app).

Chạy từ gốc vault:
    uv run --no-project --with-requirements tools/requirements-kbgraph.txt \
        python -X utf8 -I tools/kbgraph_test_app.py [--port 8765]
Mở http://127.0.0.1:8765 — nhập câu hỏi, chọn strategy/tham số, xem kết quả:
điểm, đường đi, trích dẫn ^[doc_id#sN], nội dung nguyên văn, cờ truncated, notes, stale.
Chỉ đọc: không ghi vào gold/silver/serving hay tools/_cache (FR-006 của spec 002).
Lần gọi đầu chậm: nạp model ~2,6 s; `global` nhúng tóm tắt bài một lần lần đầu (~13–14 s),
các lần sau trong cùng tiến trình < 1 s (vector tóm tắt cache trên Index).
Nút "Đọc full nội dung": chạy lại truy xuất gần nhất với max_chars=20000 — mọi hit hiện hết văn bản
(khi bị cắt ở max_chars mặc định 1200).
API thuần nằm ở `kbgraph_app_api.py` (tầng 1, test bằng FakeEmbedder).
"""
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from kbgraph_app_api import _typed, api_info, api_retrieve  # noqa: E402

PORT = 8765
if "--port" in sys.argv:
    PORT = int(sys.argv[sys.argv.index("--port") + 1])

PAGE = r"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<title>App thử US2 — kb-graph-retrieval</title>
<style>
  :root { --bg:#0f1220; --panel:#181c2e; --ink:#e8eaf6; --dim:#9aa3c7; --acc:#7aa2ff; --ok:#7ee2a8; --warn:#ffd479; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--ink); font:14px/1.5 "Segoe UI",system-ui,sans-serif; }
  header { padding:14px 20px; border-bottom:1px solid #262b45; display:flex; gap:14px; align-items:baseline; }
  header h1 { font-size:16px; margin:0; }
  header .m { color:var(--dim); font-size:12px; }
  main { padding:16px 20px; display:grid; grid-template-columns:340px 1fr; gap:16px; align-items:start; }
  .panel { background:var(--panel); border:1px solid #262b45; border-radius:10px; padding:12px; }
  label { display:block; font-size:12px; color:var(--dim); margin:8px 0 3px; }
  textarea, input, select { width:100%; background:#0d1020; color:var(--ink); border:1px solid #2c3355;
    border-radius:6px; padding:6px 8px; font:13px/1.4 inherit; }
  textarea { min-height:64px; resize:vertical; }
  .row { display:flex; gap:8px; } .row > div { flex:1; }
  button { margin-top:12px; width:100%; padding:8px 10px; border:0; border-radius:6px; cursor:pointer;
    background:var(--acc); color:#0b1030; font-weight:600; }
  button.ghost { background:#232849; color:var(--ink); }
  .stat { font-size:12px; color:var(--dim); margin-top:8px; }
  .hit { border:1px solid #2c3355; border-radius:8px; padding:10px 12px; margin:10px 0; background:#141830; }
  .hit h3 { margin:0 0 4px; font-size:14px; color:var(--acc); word-break:break-word; }
  .meta { font-size:12px; color:var(--dim); }
  .bar { height:4px; background:#232849; border-radius:2px; margin:6px 0; }
  .bar > i { display:block; height:4px; border-radius:2px; background:var(--acc); }
  .path { font-size:12px; color:var(--dim); margin:4px 0; }
  .cites span { display:inline-block; background:#232849; border-radius:4px; padding:1px 6px; margin:2px 4px 2px 0;
    font:11px/1.6 ui-monospace,monospace; }
  pre.text { white-space:pre-wrap; word-break:break-word; margin:6px 0 0; padding:8px; background:#0d1020;
    border:1px solid #232849; border-radius:6px; font:12.5px/1.5 ui-monospace,Consolas,monospace; }
  .trunc { color:var(--warn); font-size:12px; }
  .seed { color:var(--ok); font-size:11px; margin-left:6px; }
  .notes { color:var(--warn); font-size:12px; margin-top:8px; white-space:pre-wrap; }
  .stale { color:#ff9b9b; font-size:12px; }
  .cols { display:grid; grid-template-columns:1fr 1fr; gap:12px; }
  h2 { font-size:13px; margin:14px 0 6px; color:var(--dim); text-transform:uppercase; letter-spacing:.05em; }
  .json { font:11px/1.4 ui-monospace,monospace; white-space:pre-wrap; color:var(--dim); }
</style></head>
<body>
<header><h1>App thử US2 — kb-graph-retrieval</h1><span class="m" id="modelinfo"></span></header>
<main>
  <div class="panel">
    <label>Câu hỏi</label>
    <textarea id="q">Mỗi khi dev tính năng mới thì làm theo kế hoạch nào</textarea>
    <div class="row">
      <div><label>strategy</label>
        <select id="strategy"><option>default</option><option>global</option></select></div>
      <div><label>kind (trống = mọi kiểu cạnh)</label>
        <select id="kind"><option value=""></option><option>definition</option><option>comparison</option>
        <option>example</option><option>how_it_works</option></select></div>
    </div>
    <div class="row">
      <div><label>seeds</label><input id="seeds" type="number" value="5" min="1" max="20"></div>
      <div><label>depth</label><input id="depth" type="number" value="2" min="0" max="4"></div>
      <div><label>limit</label><input id="limit" type="number" value="25" min="1" max="50"></div>
    </div>
    <div class="row">
      <div><label>max_chars</label><input id="max_chars" type="number" value="1200" min="200" max="20000"></div>
      <div><label>include_hubs</label><select id="include_hubs"><option value="false">false</option>
        <option value="true">true</option></select></div>
    </div>
    <button onclick="go()">Truy xuất</button>
    <button class="ghost" onclick="compare()">So sánh default vs global</button>
    <button class="ghost" onclick="readFull()">Đọc full nội dung</button>
    <div class="stat" id="stat"></div>
    <label style="margin-top:14px">JSON</label>
    <div class="json" id="json">—</div>
  </div>
  <div><div id="out"><div class="panel">Nhập câu hỏi rồi bấm <b>Truy xuất</b>.</div></div></div>
</main>
<script>
const $ = id => document.getElementById(id);
function esc(s){ const d = document.createElement("div"); d.textContent = s ?? ""; return d.innerHTML; }

async function call(url, opts){
  const r = await fetch(url, opts);
  if (!r.ok) { const e = await r.json().catch(()=>({})); throw new Error(e.error || ("HTTP " + r.status)); }
  return r.json();
}

function renderHits(data){
  return data.hits.map(h => `
    <div class="hit">
      <h3>${esc(h.heading)} <span class="seed">${h.is_seed ? "điểm vào" : ""}</span></h3>
      <div class="meta">${esc(h.article)} · cập nhật ${esc(h.updated)} · điểm ${h.score}</div>
      <div class="bar"><i style="width:${Math.max(2, Math.round(h.score*100))}%"></i></div>
      <div class="path">${esc((h.path||[]).map(p => `${p.rel || p.kind || "?"} ← ${p.from}`).join("  ·  ") || "(điểm vào)")}</div>
      <div class="meta">${h.parent && h.parent.title ? `↳ thuộc mục: ${esc(h.parent.title)}` : ""}</div>
      <div class="cites">${(h.cites||[]).map(c => `<span>${esc(c)}</span>`).join("") || '<span class="meta">không ghi nguồn</span>'}</div>
      <pre class="text">${esc(h.text)}${h.truncated ? `\n\n<span class="trunc">… [cắt, đầy đủ ${h.text_chars} ký tự — bấm "Đọc full" để xem hết]</span>` : ""}</pre>
    </div>`).join("");
}

function renderOne(tag, data){
  if (data.error) return `<div class="panel notes">Lỗi: ${esc(data.error)}${data.fix ? " — " + esc(data.fix) : ""}</div>`;
  let s = `<div class="panel">
    <h2>${esc(tag)} — ${esc(data.status)} · ${data.hits.length} heading · ${data.elapsed}s</h2>
    ${renderHits(data)}
    ${data.seeds?.length ? `<h2>Điểm vào</h2>` + data.seeds.map(s =>
      `<div class="meta">• ${esc(s.section)} — cos ${s.cos ?? "—"} / rrf ${s.rrf ?? "—"}</div>`).join("") : ""}
    ${data.stale?.length ? `<div class="stale">⚠ graph cũ hơn gold: ${esc(data.stale.join(", "))}</div>` : ""}
    ${data.notes?.length ? `<div class="notes">${data.notes.map(esc).join("<br>")}</div>` : ""}
  </div>`;
  return s;
}

let lastCtx = null;   // tham số lần truy xuất gần nhất — để "Đọc full" chạy lại với max_chars lớn

async function go(){
  const p = new URLSearchParams({ question: $("q").value, strategy: $("strategy").value,
    kind: $("kind").value, seeds: $("seeds").value, depth: $("depth").value, limit: $("limit").value,
    max_chars: $("max_chars").value, include_hubs: $("include_hubs").value });
  lastCtx = { mode: "go", params: p };
  $("out").innerHTML = '<div class="panel">đang truy xuất…</div>';
  try {
    const d = await call("/api/retrieve?" + p);
    $("out").innerHTML = renderOne("Kết quả", d);
    $("stat").textContent = `${d.status} · ${d.hits.length} heading · ${d.elapsed}s · chiến lược ${d.params.strategy}`;
    $("json").textContent = JSON.stringify({...d, hits: d.hits.map(h => ({section: h.section, score: h.score}))}, null, 1);
  } catch (e) { $("out").innerHTML = `<div class="panel notes">Lỗi: ${esc(e.message)}</div>`; }
}

async function compare(){
  const p = new URLSearchParams({ question: $("q").value, kind: $("kind").value, seeds: $("seeds").value,
    depth: $("depth").value, max_chars: $("max_chars").value, include_hubs: $("include_hubs").value });
  lastCtx = { mode: "compare", params: p };
  $("out").innerHTML = '<div class="panel">đang so sánh…</div>';
  try {
    const body = Object.fromEntries(p);
    const d = await call("/api/compare", { method: "POST", headers: { "Content-Type": "application/json" },
                                       body: JSON.stringify(body) });
    $("out").innerHTML = `<div class="cols">${renderOne("default", d.default)}${renderOne("global", d.global)}</div>`;
    $("stat").textContent = `default: ${d.default.hits.length} heading / ${d.default.elapsed}s · ` +
      `global: ${d.global.hits.length} heading / ${d.global.elapsed}s`;
  } catch (e) { $("out").innerHTML = `<div class="panel notes">Lỗi: ${esc(e.message)}</div>`; }
}

// "Đọc full": chạy lại đúng lần truy xuất gần nhất nhưng max_chars=20000 — mọi hit hiện hết văn bản.
async function readFull(){
  if (!lastCtx) return;
  const p = new URLSearchParams(lastCtx.params);
  p.set("max_chars", "20000");
  if (lastCtx.mode === "compare") {
    $("out").innerHTML = '<div class="panel">đang đọc full…</div>';
    try {
      const d = await call("/api/compare?" + p);
      $("out").innerHTML = `<div class="cols">${renderOne("default", d.default)}${renderOne("global", d.global)}</div>`;
      $("stat").textContent = `full · default: ${d.default.hits.length} heading · global: ${d.global.hits.length} heading`;
    } catch (e) { $("out").innerHTML = `<div class="panel notes">Lỗi: ${esc(e.message)}</div>`; }
    return;
  }
  $("out").innerHTML = '<div class="panel">đang đọc full…</div>';
  try {
    const d = await call("/api/retrieve?" + p);
    $("out").innerHTML = renderOne("Kết quả", d);
    $("stat").textContent = `${d.status} · ${d.hits.length} heading · ${d.elapsed}s · đọc full (max_chars=20000)`;
  } catch (e) { $("out").innerHTML = `<div class="panel notes">Lỗi: ${esc(e.message)}</div>`; }
}

(async () => {
  const info = await call("/api/info");
  $("modelinfo").textContent = `model ${info.model} · ${info.sections} section · graph dựng ${info.built}`;
})();
</script>
</body></html>
"""


def api_retrieve(args: dict, *, context=None, params=None) -> dict:  # re-export cho test cũ (nếu có)
    from kbgraph_app_api import api_retrieve as _fn  # noqa: PLC0415
    return _fn(args, context=context, params=params)


def _typed(q: dict) -> dict:  # re-export cho handler
    from kbgraph_app_api import _typed as _fn  # noqa: PLC0415
    return _fn(q)


def api_info(*, context=None) -> dict:  # re-export cho handler
    from kbgraph_app_api import api_info as _fn  # noqa: PLC0415
    return _fn(context=context)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"   # giữ kết nối: mọi response đều có Content-Length

    def log_message(self, *a):  # im lặng, không ghi log ra stdout
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            body = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if u.path == "/api/info":
            self._json(api_info())
            return
        if u.path == "/api/retrieve":
            q = {k: v[0] for k, v in parse_qs(u.query, keep_blank_values=True).items()}
            try:
                self._json(api_retrieve(_typed(q)))
            except ValueError as ex:
                self._json({"error": str(ex)}, 400)
            return
        self._json({"error": f"không có {u.path}"}, 404)

    def do_POST(self):
        if self.path != "/api/compare":
            self._json({"error": f"không có {self.path}"}, 404)
            return
        n = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(n).decode("utf-8", "replace")
        try:
            args = _typed(json.loads(raw))
        except ValueError as ex:
            self._json({"error": f"body không phải JSON hợp lệ: {ex}"}, 400)
            return
        try:
            self._json({"default": api_retrieve({**args, "strategy": "default"}),
                        "global": api_retrieve({**args, "strategy": "global"})})
        except ValueError as ex:
            self._json({"error": str(ex)}, 400)

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"app thử US2 — mở http://127.0.0.1:{PORT}  (Ctrl+C để dừng; chỉ đọc)", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
