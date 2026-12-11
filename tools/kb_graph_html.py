"""kb_graph_html — xuất graph trong kbgraph.db ra một file HTML tự chứa để xem bằng trình duyệt.

Đọc đúng các bảng articles / sections / edges / meta mà `kb_graph.py build --apply` ghi.
Không gọi mạng, không cần CDN: toàn bộ dữ liệu nhúng trong file, mở bằng file:// là chạy.

    python -I tools/kb_graph_html.py                      # ghi reports/kbgraph.html
    python -I tools/kb_graph_html.py --out <path.html>
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "tools/_cache/kbgraph/kbgraph.db"
DEFAULT_OUT = ROOT / "reports/kbgraph.html"


def build_payload(db: Path) -> dict:
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    meta = {r["key"]: r["value"] for r in con.execute("select key, value from meta")}

    articles = [
        {
            "id": r["id"],
            "topic": r["topic"],
            "title": r["title"],
            "updated": r["updated"],
            "hub": r["hub"],
            "deg": r["article_degree"],
        }
        for r in con.execute("select * from articles order by id")
    ]
    article_topic = {a["id"]: a["topic"] for a in articles}

    sections = []
    for r in con.execute("select id, article, title, level, description from sections order by id"):
        sections.append(
            {
                "id": r["id"],
                "article": r["article"],
                "topic": article_topic.get(r["article"], ""),
                "title": r["title"],
                "level": r["level"],
                "desc": r["description"] or "",
            }
        )

    edges = []
    for r in con.execute("select src, dst, kind, rel, reason, hub from edges"):
        edges.append(
            {
                "src": r["src"],
                "dst": r["dst"],
                "kind": "A" if r["kind"] == "ARTICLE_REL" else "S",
                "rel": r["rel"],
                "reason": r["reason"] or "",
                "hub": r["hub"],
            }
        )
    con.close()

    report = {}
    try:
        report = json.loads(meta.get("report", "{}"))
    except json.JSONDecodeError:
        pass

    return {
        "meta": {
            "built": meta.get("built", ""),
            "version": meta.get("version", ""),
            "params": meta.get("params", ""),
            "report": report,
        },
        "articles": articles,
        "sections": sections,
        "edges": edges,
    }


def render(payload: dict, template: str) -> str:
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return template.replace("__KBGRAPH_DATA__", data)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db", default=str(DEFAULT_DB), help="file kbgraph.db")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="file .html đầu ra")
    args = ap.parse_args(argv)

    db = Path(args.db)
    if not db.is_file():
        print(f"Không thấy {db}; chạy: python -I tools/kb_graph.py build --apply", file=sys.stderr)
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = build_payload(db)
    html = render(payload, TEMPLATE)
    out.write_text(html, encoding="utf-8", newline="\n")
    print(
        f"đã ghi {out} ({out.stat().st_size / 1024:.0f} KB): "
        f"{len(payload['articles'])} bài, {len(payload['sections'])} section, {len(payload['edges'])} cạnh"
    )
    return 0


TEMPLATE = r"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>research_space — knowledge graph</title>
<style>
  :root {
    --bg: #0d121c; --panel: #121a28; --panel2: #0f1622; --line: #223047;
    --text: #dbe6f7; --muted: #8497b4; --accent: #5b8ff9;
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; height: 100%; background: var(--bg); color: var(--text);
    font: 13px/1.45 Inter, "Segoe UI", system-ui, -apple-system, sans-serif; overflow: hidden; }
  #app { display: flex; height: 100%; }
  #side { width: 268px; min-width: 268px; background: var(--panel); border-right: 1px solid var(--line);
    display: flex; flex-direction: column; overflow: hidden; }
  #center { flex: 1; position: relative; min-width: 0; }
  #detail { width: 320px; min-width: 320px; background: var(--panel); border-left: 1px solid var(--line);
    overflow-y: auto; }
  h1 { font-size: 14px; margin: 0; letter-spacing: .02em; }
  .head { padding: 14px 14px 10px; border-bottom: 1px solid var(--line); }
  .head .sub { color: var(--muted); font-size: 11px; margin-top: 3px; }
  .section { padding: 11px 14px; border-bottom: 1px solid var(--line); }
  .section h2 { font-size: 10.5px; text-transform: uppercase; letter-spacing: .09em;
    color: var(--muted); margin: 0 0 8px; font-weight: 600; }
  .tabs { display: flex; gap: 6px; }
  .tabs button { flex: 1; padding: 7px 8px; border-radius: 7px; border: 1px solid var(--line);
    background: var(--panel2); color: var(--muted); cursor: pointer; font: inherit; font-size: 12px; }
  .tabs button.on { background: #1c2b45; border-color: #34517c; color: #eaf2ff; }
  .tabs button:hover { border-color: #3d5b8a; }
  input[type=search] { width: 100%; padding: 7px 9px; border-radius: 7px; border: 1px solid var(--line);
    background: var(--panel2); color: var(--text); font: inherit; outline: none; }
  input[type=search]:focus { border-color: #3d5b8a; }
  .hint { color: var(--muted); font-size: 11px; margin-top: 6px; }
  .row { display: flex; gap: 6px; margin-top: 8px; flex-wrap: wrap; }
  .btn { padding: 6px 9px; border-radius: 7px; border: 1px solid var(--line);
    background: var(--panel2); color: var(--text); cursor: pointer; font: inherit; font-size: 11.5px; }
  .btn:hover { border-color: #3d5b8a; }
  label.chk { display: flex; align-items: center; gap: 7px; padding: 4px 0; cursor: pointer;
    color: var(--text); font-size: 12px; user-select: none; }
  label.chk input { accent-color: var(--accent); }
  .list { max-height: 220px; overflow-y: auto; padding-right: 4px; }
  .topic { display: flex; align-items: center; gap: 7px; padding: 3px 0; cursor: pointer;
    font-size: 12px; border-radius: 5px; }
  .topic:hover { background: #172235; }
  .topic .dot { width: 9px; height: 9px; border-radius: 50%; flex: none; }
  .topic .n { color: var(--muted); font-size: 11px; margin-left: auto; }
  .topic.solo { background: #1b2942; }
  .swatch { width: 10px; height: 10px; border-radius: 3px; background: #6a86b8; flex: none; }
  .relrow { display: flex; align-items: center; gap: 7px; padding: 2px 0; font-size: 12px;
    cursor: pointer; color: var(--text); }
  .relrow input { accent-color: var(--accent); }
  .relrow .cnt { margin-left: auto; color: var(--muted); font-size: 11px; }
  #stats { color: var(--muted); font-size: 11px; }
  #stats b { color: var(--text); font-weight: 600; }
  canvas { display: block; width: 100%; height: 100%; cursor: grab; }
  canvas.dragging { cursor: grabbing; }
  #toolbar { position: absolute; top: 10px; left: 10px; display: flex; gap: 6px; z-index: 3; }
  #toolbar .btn { background: rgba(18,26,40,.88); backdrop-filter: blur(4px); }
  #hover { position: absolute; z-index: 5; pointer-events: none; max-width: 340px;
    background: rgba(10,16,26,.96); border: 1px solid #2e4566; border-radius: 8px;
    padding: 7px 9px; font-size: 12px; color: var(--text); display: none;
    box-shadow: 0 8px 24px rgba(0,0,0,.45); }
  #hover .t { font-weight: 600; }
  #hover .m { color: var(--muted); font-size: 11px; margin-top: 2px; }
  #detail .empty { padding: 16px 14px; color: var(--muted); font-size: 12px; }
  #detail .dhead { padding: 14px; border-bottom: 1px solid var(--line); }
  #detail .dhead .ttl { font-size: 14px; font-weight: 600; line-height: 1.35; }
  #detail .dhead .meta { color: var(--muted); font-size: 11px; margin-top: 6px; display: flex; gap: 8px;
    flex-wrap: wrap; }
  #detail .dhead .badge { border: 1px solid #3a4d6b; border-radius: 999px; padding: 1px 7px; font-size: 10.5px; }
  #detail a { color: #8fb6ff; text-decoration: none; font-size: 11.5px; }
  #detail a:hover { text-decoration: underline; }
  #detail .desc { padding: 12px 14px; color: #b9c8de; font-size: 12px; border-bottom: 1px solid var(--line); }
  #detail .ngroup { padding: 10px 14px; border-bottom: 1px solid var(--line); }
  #detail .ngroup .gl { font-size: 10.5px; text-transform: uppercase; letter-spacing: .08em;
    color: var(--muted); margin-bottom: 6px; display: flex; justify-content: space-between; }
  .chip { display: block; width: 100%; text-align: left; border: 1px solid #24344d; background: #101a2a;
    color: #c9d7ec; padding: 5px 8px; border-radius: 6px; font: inherit; font-size: 11.5px;
    margin-bottom: 4px; cursor: pointer; }
  .chip:hover { border-color: #3d5b8a; background: #16243a; }
  #legendbox { position: absolute; bottom: 10px; left: 10px; z-index: 3; color: var(--muted);
    font-size: 11px; background: rgba(13,18,28,.8); border: 1px solid var(--line);
    border-radius: 8px; padding: 7px 10px; }
  .sep { height: 1px; background: var(--line); margin: 8px 0; }
  .muted { color: var(--muted); }
  @media (max-width: 1100px) { #detail { display: none; } }
  @media (max-width: 760px) { #side { width: 210px; min-width: 210px; } }
</style>
</head>
<body>
<div id="app">
  <div id="side">
    <div class="head">
      <h1>Knowledge graph</h1>
      <div class="sub">research_space · gold wiki · <span id="built"></span></div>
    </div>

    <div class="section">
      <div class="tabs">
        <button id="tabArticles" class="on">Bài ↔ bài</button>
        <button id="tabSections">Section ↔ section</button>
      </div>
      <div class="hint" id="viewStats"></div>
    </div>

    <div class="section">
      <h2>Tìm</h2>
      <input id="q" type="search" placeholder="tìm theo tiêu đề, topic…" autocomplete="off">
      <div class="hint" id="qhint">Enter: chọn kết quả đầu tiên · Esc: xoá</div>
      <div class="row">
        <button class="btn" id="fit">Fit</button>
        <button class="btn" id="reheat">Sắp xếp lại</button>
        <button class="btn" id="png">PNG</button>
      </div>
      <label class="chk"><input type="checkbox" id="phys" checked> chạy mô phỏng lực</label>
      <label class="chk"><input type="checkbox" id="labels" checked> hiện nhãn khi đủ zoom</label>
    </div>

    <div class="section">
      <h2>Quan hệ <span class="muted" id="relhint"></span></h2>
      <div id="rels"></div>
    </div>

    <div class="section" style="flex:1; overflow:hidden; display:flex; flex-direction:column;">
      <h2>Topic <span class="muted" id="topicHint">(bấm để chỉ xem một topic)</span></h2>
      <div class="list" id="topics"></div>
    </div>
  </div>

  <div id="center">
    <canvas id="cv"></canvas>
    <div id="toolbar">
      <button class="btn" id="clearSel">bỏ chọn</button>
    </div>
    <div id="hover"></div>
    <div id="legendbox">
      <div><span class="swatch" style="display:inline-block"></span> kéo nền để pan · lăn chuột để zoom · bấm nút để xem chi tiết</div>
    </div>
  </div>

  <div id="detail">
    <div class="empty" id="detailEmpty">
      Chưa chọn nút nào.<br><br>
      Bấm một nút trên đồ thị để xem tiêu đề, mô tả và các quan hệ của nó. Các nút lân cận được tô sáng.
    </div>
    <div id="detailBody" style="display:none"></div>
  </div>
</div>

<script type="application/json" id="kbgraph-data">__KBGRAPH_DATA__</script>
<script>
'use strict';
const RAW = JSON.parse(document.getElementById('kbgraph-data').textContent);
const META = RAW.meta || {};
const REPORT = META.report || {};

const PALETTE = ['#5b8ff9','#61ddaa','#f6bd16','#7262fd','#78d3f8','#9661bc','#f6903d','#008685',
  '#f08bb4','#e8684a','#6dc8ec','#9270ca','#ff9d4d','#269a99','#ff99c3','#a0d911','#2f9e44',
  '#e8590c','#7048e8','#0ca678'];

const topics = [...new Set(RAW.articles.map(a => a.topic))].sort();
const TOPIC_COLOR = {};
topics.forEach((t, i) => { TOPIC_COLOR[t] = PALETTE[i % PALETTE.length]; });
const topicCount = {};
RAW.articles.forEach(a => { topicCount[a.topic] = (topicCount[a.topic] || 0) + 1; });

const $ = s => document.querySelector(s);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

const state = {
  view: 'articles',
  k: 0.5, ox: 0, oy: 0,
  alpha: 1, running: true, forceDraw: true,
  hover: -1, selected: null,
  query: '',
  soloTopic: null,
  hiddenRels: new Set(),
  showPhysics: true, showLabels: true
};

let G = null;
let P = null;
const viewCache = {};

/* ---------- graph model ---------- */

function buildGraph() {
  const isArt = state.view === 'articles';
  const src = isArt ? RAW.articles : RAW.sections;
  const idx = new Map();
  const nodes = src.map((n, i) => { idx.set(n.id, i); return n; });
  const edges = [];
  for (const e of RAW.edges) {
    if (e.kind !== (isArt ? 'A' : 'S')) continue;
    const s = idx.get(e.src), d = idx.get(e.dst);
    if (s == null || d == null) continue;
    edges.push({ s, d, rel: e.rel, reason: e.reason, hub: e.hub });
  }
  const adj = nodes.map(() => []);
  edges.forEach((e, i) => {
    adj[e.s].push({ i: e.d, rel: e.rel, e: i });
    adj[e.d].push({ i: e.s, rel: e.rel, e: i });
  });
  G = { nodes, edges, adj, deg: adj.map(a => a.length), idx, isArt };
  ensurePositions();
  updateRelFilter();
}

function ensurePositions() {
  const key = state.view;
  if (viewCache[key]) { P = viewCache[key]; return; }
  const n = G.nodes.length;
  const xs = new Float32Array(n), ys = new Float32Array(n);
  const vx = new Float32Array(n), vy = new Float32Array(n);
  const TAU = Math.PI * 2;

  if (G.isArt) {
    // topic -> bài, topic trên vòng tròn lớn
    const groups = new Map();
    G.nodes.forEach((node, i) => {
      if (!groups.has(node.topic)) groups.set(node.topic, []);
      groups.get(node.topic).push(i);
    });
    const keys = [...groups.keys()].sort();
    const outerR = 160 + 30 * keys.length;
    keys.forEach((g, gi) => {
      const a = (gi / keys.length) * TAU;
      const cx = Math.cos(a) * outerR, cy = Math.sin(a) * outerR;
      const members = groups.get(g);
      const rr = 10 + 10 * Math.sqrt(members.length);
      members.forEach((i, j) => {
        const b = (j / members.length) * TAU + gi * 1.7;
        const r2 = rr * Math.sqrt((j + 0.5) / members.length);
        xs[i] = cx + Math.cos(b) * r2;
        ys[i] = cy + Math.sin(b) * r2;
      });
    });
  } else {
    // topic -> bài -> section
    const topicArts = new Map();
    G.nodes.forEach((node, i) => {
      if (!topicArts.has(node.topic)) topicArts.set(node.topic, new Map());
      const arts = topicArts.get(node.topic);
      if (!arts.has(node.article)) arts.set(node.article, []);
      arts.get(node.article).push(i);
    });
    const tkeys = [...topicArts.keys()].sort();
    const R1 = 180 + 35 * tkeys.length;
    tkeys.forEach((t, ti) => {
      const a = (ti / tkeys.length) * TAU;
      const tcx = Math.cos(a) * R1, tcy = Math.sin(a) * R1;
      const arts = [...topicArts.get(t).entries()];
      const r1 = 24 + 15 * Math.sqrt(arts.length);
      arts.forEach(([, idxs], ai) => {
        const b = (ai / arts.length) * TAU + ti;
        const acx = tcx + Math.cos(b) * r1;
        const acy = tcy + Math.sin(b) * r1;
        const r2 = 6 + 6 * Math.sqrt(idxs.length);
        idxs.forEach((i, si) => {
          const c = (si / idxs.length) * TAU + ai;
          const rr = r2 * Math.sqrt((si + 0.5) / idxs.length);
          xs[i] = acx + Math.cos(c) * rr;
          ys[i] = acy + Math.sin(c) * rr;
        });
      });
    });
  }
  for (let i = 0; i < n; i++) vx[i] = vy[i] = 0;
  P = { xs, ys, vx, vy };
  viewCache[key] = P;
}

function otherTopicsVisible(topic) {
  return !state.soloTopic || state.soloTopic === topic;
}

/* ---------- physics ---------- */

function tick() {
  const n = G.nodes.length;
  const { xs, ys, vx, vy } = P;
  const alpha = state.alpha;

  const CELL = 85;
  const grid = new Map();
  for (let i = 0; i < n; i++) {
    const key = Math.floor(xs[i] / CELL) + ',' + Math.floor(ys[i] / CELL);
    let arr = grid.get(key);
    if (!arr) { arr = []; grid.set(key, arr); }
    arr.push(i);
  }
  const REP = 950;
  for (let i = 0; i < n; i++) {
    const gx = Math.floor(xs[i] / CELL), gy = Math.floor(ys[i] / CELL);
    for (let cx = gx - 1; cx <= gx + 1; cx++) {
      for (let cy = gy - 1; cy <= gy + 1; cy++) {
        const arr = grid.get(cx + ',' + cy);
        if (!arr) continue;
        for (const j of arr) {
          if (j <= i) continue;
          let dx = xs[j] - xs[i], dy = ys[j] - ys[i];
          let d2 = dx * dx + dy * dy;
          if (d2 > CELL * CELL * 2.2) continue;
          if (d2 < 0.01) { dx = Math.random() - 0.5; dy = Math.random() - 0.5; d2 = 0.01; }
          const d = Math.sqrt(d2);
          const f = Math.min(REP * alpha / d2, 9);
          vx[i] -= (dx / d) * f; vy[i] -= (dy / d) * f;
          vx[j] += (dx / d) * f; vy[j] += (dy / d) * f;
        }
      }
    }
  }

  const len = G.isArt ? 90 : 55;
  for (const e of G.edges) {
    const i = e.s, j = e.d;
    let dx = xs[j] - xs[i], dy = ys[j] - ys[i];
    const d = Math.hypot(dx, dy) || 0.01;
    const f = (d - len) * 0.02 * alpha;
    const fx = (dx / d) * f, fy = (dy / d) * f;
    vx[i] += fx; vy[i] += fy;
    vx[j] -= fx; vy[j] -= fy;
  }

  for (let i = 0; i < n; i++) {
    vx[i] += -xs[i] * 0.0009 * alpha;
    vy[i] += -ys[i] * 0.0009 * alpha;
  }

  for (let i = 0; i < n; i++) {
    vx[i] *= 0.74; vy[i] *= 0.74;
    const v = Math.hypot(vx[i], vy[i]);
    if (v > 30) { vx[i] *= 30 / v; vy[i] *= 30 / v; }
    xs[i] += vx[i]; ys[i] += vy[i];
  }

  state.alpha *= 0.994;
  if (state.alpha < 0.004) state.running = false;
}

/* ---------- rendering ---------- */

const canvas = $('#cv');
const ctx = canvas.getContext('2d');
let W = 0, H = 0, DPR = 1;

function resize() {
  DPR = Math.min(window.devicePixelRatio || 1, 2);
  const r = canvas.getBoundingClientRect();
  W = Math.max(1, r.width); H = Math.max(1, r.height);
  canvas.width = Math.round(W * DPR);
  canvas.height = Math.round(H * DPR);
  state.forceDraw = true;
}

function nodeRadius(i) {
  return (G.isArt ? 3.4 : 2.3) + Math.sqrt(G.deg[i] || 0) * (G.isArt ? 1.6 : 1.15);
}

function nodeTitle(node) {
  return node.title || node.id;
}

function matchesNode(node, q) {
  return (nodeTitle(node) + ' ' + (node.topic || '')).toLowerCase().includes(q);
}

function draw() {
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  ctx.clearRect(0, 0, W, H);
  const k = state.k;
  ctx.translate(state.ox, state.oy);
  ctx.scale(k, k);

  const { xs, ys } = P;
  const sel = state.selected != null ? G.idx.get(state.selected) : null;
  const adjSet = new Set();
  if (sel != null) G.adj[sel].forEach(a => adjSet.add(a.i));
  const q = state.query.trim().toLowerCase();
  const matches = q ? new Set() : null;
  if (matches) G.nodes.forEach((nd, i) => { if (matchesNode(nd, q)) matches.add(i); });

  /* edges */
  ctx.lineWidth = 1 / k;
  for (const e of G.edges) {
    if (state.hiddenRels.has(e.rel)) continue;
    let alpha = e.hub ? 0.30 : 0.17;
    if (state.soloTopic && !(otherTopicsVisible(G.nodes[e.s].topic) || otherTopicsVisible(G.nodes[e.d].topic))) alpha *= 0.25;
    const touches = sel != null && (e.s === sel || e.d === sel);
    if (sel != null && !touches && !(adjSet.has(e.s) && adjSet.has(e.d))) alpha *= 0.25;
    if (matches && matches.size && !touches) {
      const m = (matches.has(e.s) ? 1 : 0) + (matches.has(e.d) ? 1 : 0);
      if (m < 2) alpha *= 0.3;
    }
    ctx.strokeStyle = e.hub ? 'rgba(255,184,92,' + alpha + ')' : 'rgba(126,166,228,' + alpha + ')';
    ctx.beginPath();
    ctx.moveTo(xs[e.s], ys[e.s]);
    ctx.lineTo(xs[e.d], ys[e.d]);
    ctx.stroke();
  }

  /* nodes */
  const maxLabels = G.isArt ? 400 : 260;
  let labels = 0;
  const labelAll = state.showLabels && k >= (G.isArt ? 0.5 : 1.7);
  for (let i = 0; i < G.nodes.length; i++) {
    const node = G.nodes[i];
    const r = nodeRadius(i);
    const color = TOPIC_COLOR[node.topic] || '#7e93bb';
    const isSel = i === sel;
    const isHover = i === state.hover;
    const isMatch = matches != null && matches.has(i);
    const isNear = sel != null && adjSet.has(i);
    let a = 1;
    if (state.soloTopic && state.soloTopic !== node.topic) a = 0.10;
    if (sel != null && !isSel && !isNear) a = Math.min(a, 0.16);
    if (matches && matches.size && !isMatch && !isSel && !isNear) a = Math.min(a, 0.10);

    ctx.globalAlpha = a;
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.arc(xs[i], ys[i], r, 0, Math.PI * 2);
    ctx.fill();

    if (isSel || isHover || isMatch) {
      ctx.lineWidth = 1.8 / k;
      ctx.strokeStyle = isSel ? '#ffffff' : (isHover ? '#ffe08a' : '#ffd166');
      ctx.beginPath();
      ctx.arc(xs[i], ys[i], r + 2.5 / k, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.globalAlpha = 1;

    const wantLabel = isSel || isHover || isMatch || isNear ||
      (labelAll && G.deg[i] >= (G.isArt ? 2 : 4));
    if (wantLabel && labels < maxLabels && a > 0.3) {
      labels++;
      ctx.font = (11 / k) + 'px Inter, "Segoe UI", system-ui, sans-serif';
      ctx.textBaseline = 'middle';
      ctx.lineWidth = 3 / k;
      ctx.strokeStyle = 'rgba(8,12,20,0.9)';
      const tx = xs[i] + r + 4 / k;
      ctx.strokeText(nodeTitle(node), tx, ys[i]);
      ctx.fillStyle = (isSel || isHover) ? '#ffffff' : '#cfdcf0';
      ctx.fillText(nodeTitle(node), tx, ys[i]);
    }
  }
}

/* ---------- interactions ---------- */

function screenToWorld(sx, sy) {
  return [(sx - state.ox) / state.k, (sy - state.oy) / state.k];
}

function pick(sx, sy) {
  const [wx, wy] = screenToWorld(sx, sy);
  const { xs, ys } = P;
  let best = -1, bd = Infinity;
  for (let i = 0; i < G.nodes.length; i++) {
    const dx = wx - xs[i], dy = wy - ys[i];
    const rr = nodeRadius(i) + 7 / state.k;
    const d = dx * dx + dy * dy;
    if (d < rr * rr && d < bd) { bd = d; best = i; }
  }
  return best;
}

let drag = null;
let dragWasRunning = false;
let panning = false;
let moved = false;
let downXY = [0, 0];

canvas.addEventListener('mousedown', e => {
  const rect = canvas.getBoundingClientRect();
  const sx = e.clientX - rect.left, sy = e.clientY - rect.top;
  downXY = [sx, sy];
  moved = false;
  const hit = pick(sx, sy);
  if (hit >= 0) {
    drag = hit;
    dragWasRunning = state.running;
    state.running = false;
    canvas.classList.add('dragging');
  } else {
    panning = true;
  }
});

window.addEventListener('mousemove', e => {
  const rect = canvas.getBoundingClientRect();
  const sx = e.clientX - rect.left, sy = e.clientY - rect.top;
  const inside = sx >= 0 && sy >= 0 && sx <= W && sy <= H;

  if (drag != null) {
    if (Math.hypot(sx - downXY[0], sy - downXY[1]) > 3) moved = true;
    const [wx, wy] = screenToWorld(sx, sy);
    P.xs[drag] = wx; P.ys[drag] = wy;
    P.vx[drag] = P.vy[drag] = 0;
    state.forceDraw = true;
    return;
  }
  if (panning) {
    moved = true;
    state.ox += e.movementX;
    state.oy += e.movementY;
    state.forceDraw = true;
    return;
  }
  if (!inside) { hideHover(); return; }

  const hit = pick(sx, sy);
  if (hit !== state.hover) {
    state.hover = hit;
    state.forceDraw = true;
    if (hit >= 0) showHover(hit, e.clientX, e.clientY);
    else hideHover();
  } else if (hit >= 0) {
    moveHover(e.clientX, e.clientY);
  }
});

window.addEventListener('mouseup', () => {
  if (drag != null && !moved) selectNode(G.nodes[drag].id);
  if (drag != null && dragWasRunning && state.alpha > 0.01) state.running = true;
  drag = null;
  dragWasRunning = false;
  panning = false;
  canvas.classList.remove('dragging');
});

canvas.addEventListener('wheel', e => {
  e.preventDefault();
  const rect = canvas.getBoundingClientRect();
  const sx = e.clientX - rect.left, sy = e.clientY - rect.top;
  const [wx, wy] = screenToWorld(sx, sy);
  const factor = Math.exp(-e.deltaY * 0.0016);
  state.k = clamp(state.k * factor, 0.04, 9);
  state.ox = sx - wx * state.k;
  state.oy = sy - wy * state.k;
  state.forceDraw = true;
}, { passive: false });

/* hover tooltip */

const hoverEl = $('#hover');
function showHover(i, cx, cy) {
  const node = G.nodes[i];
  hoverEl.innerHTML = '<div class="t">' + esc(nodeTitle(node)) + '</div>' +
    '<div class="m">' + esc(node.topic || '') + (G.isArt ? ' · bài' : ' · section') +
    ' · ' + G.deg[i] + ' cạnh</div>';
  hoverEl.style.display = 'block';
  moveHover(cx, cy);
}
function moveHover(cx, cy) {
  const rect = canvas.getBoundingClientRect();
  let x = cx - rect.left + 14, y = cy - rect.top + 14;
  if (x + 340 > W) x = cx - rect.left - 350;
  if (y + 70 > H) y = cy - rect.top - 70;
  hoverEl.style.left = x + 'px';
  hoverEl.style.top = y + 'px';
  hoverEl.style.position = 'absolute';
}
function hideHover() { hoverEl.style.display = 'none'; state.hover = -1; }

/* ---------- selection panel ---------- */

function selectNode(id) {
  state.selected = id;
  state.forceDraw = true;
  const i = G.idx.get(id);
  renderPanel(i);
}

function esc(s) {
  return String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
}

function relLabel(rel) { return rel; }

function renderPanel(i) {
  if (i == null || i < 0) {
    $('#detailEmpty').style.display = '';
    $('#detailBody').style.display = 'none';
    return;
  }
  const node = G.nodes[i];
  const isS = G.isArt === false;
  const article = isS ? node.article : node.id;
  $('#detailEmpty').style.display = 'none';
  const boxes = [];
  boxes.push('<div class="dhead"><div class="ttl">' + esc(nodeTitle(node)) + '</div><div class="meta">' +
    '<span>' + esc(node.topic) + '</span>' +
    (node.updated ? '<span class="badge">' + esc(node.updated) + '</span>' : '') +
    (node.hub ? '<span class="badge">hub</span>' : '') +
    '<span>' + G.deg[i] + ' cạnh</span>' +
    '</div>' +
    '<div style="margin-top:8px"><a href="../gold/' + esc(article) + '.md" target="_blank">mở gold article</a>' +
    (isS ? ' · <span class="muted">' + esc(node.article) + '</span>' : '') +
    '</div></div>');

  if (isS && node.desc) boxes.push('<div class="desc">' + esc(node.desc) + '</div>');

  const groups = new Map();
  for (const a of G.adj[i]) {
    if (state.hiddenRels.has(a.rel)) continue;
    if (!groups.has(a.rel)) groups.set(a.rel, []);
    groups.get(a.rel).push(a.i);
  }
  if (!groups.size) boxes.push('<div class="ngroup muted">không có cạnh hiện</div>');
  const order = [...groups.keys()].sort((a, b) => groups.get(b).length - groups.get(a).length);
  for (const rel of order) {
    const arr = groups.get(rel);
    boxes.push('<div class="ngroup"><div class="gl"><span>' + esc(relLabel(rel)) + '</span><span>' + arr.length + '</span></div>');
    for (const j of arr.slice(0, 40)) {
      boxes.push('<button class="chip" data-goto="' + esc(G.nodes[j].id) + '">' + esc(nodeTitle(G.nodes[j])) + '</button>');
    }
    if (arr.length > 40) boxes.push('<div class="muted" style="font-size:11px">+ ' + (arr.length - 40) + ' nữa</div>');
    boxes.push('</div>');
  }
  const body = $('#detailBody');
  body.innerHTML = boxes.join('');
  body.style.display = '';
  body.querySelectorAll('[data-goto]').forEach(b => {
    b.addEventListener('click', () => selectNode(b.getAttribute('data-goto')));
  });
}

/* ---------- left sidebar ---------- */

function updateRelFilter() {
  const rels = new Map();
  for (const e of G.edges) {
    if (state.hiddenRels.has(e.rel)) continue;
    rels.set(e.rel, (rels.get(e.rel) || 0) + 1);
  }
  const counts = new Map();
  for (const e of G.edges) counts.set(e.rel, (counts.get(e.rel) || 0) + 1);
  const box = $('#rels');
  box.innerHTML = '';
  for (const [rel, n] of [...counts.entries()].sort((a, b) => b[1] - a[1])) {
    const checked = !state.hiddenRels.has(rel);
    const row = document.createElement('label');
    row.className = 'relrow';
    row.innerHTML = '<input type="checkbox" ' + (checked ? 'checked' : '') + '> <span>' + esc(rel) + '</span><span class="cnt">' + n + '</span>';
    row.querySelector('input').addEventListener('change', ev => {
      if (ev.target.checked) state.hiddenRels.delete(rel);
      else state.hiddenRels.add(rel);
      state.forceDraw = true;
      updateViewStats();
      const sel = state.selected != null ? G.idx.get(state.selected) : null;
      if (sel != null) renderPanel(sel);
    });
    box.appendChild(row);
  }
  updateViewStats();
}

function updateViewStats() {
  const shown = G.edges.filter(e => !state.hiddenRels.has(e.rel)).length;
  $('#viewStats').textContent = G.nodes.length + ' nút · ' + shown + ' / ' + G.edges.length + ' cạnh';
  const a = REPORT.articles ? ' · build ' + (META.built || '') : '';
  $('#stats') && ($('#stats').textContent = a);
}

function renderTopics() {
  const box = $('#topics');
  box.innerHTML = '';
  for (const t of topics) {
    const row = document.createElement('div');
    row.className = 'topic' + (state.soloTopic === t ? ' solo' : '');
    row.innerHTML = '<span class="dot" style="background:' + TOPIC_COLOR[t] + '"></span><span>' +
      esc(t) + '</span><span class="n">' + (topicCount[t] || 0) + '</span>';
    row.addEventListener('click', () => {
      state.soloTopic = state.soloTopic === t ? null : t;
      renderTopics();
      state.forceDraw = true;
    });
    box.appendChild(row);
  }
}

/* ---------- view switching ---------- */

function setView(view) {
  if (state.view === view) return;
  state.view = view;
  state.selected = null;
  state.hover = -1;
  state.query = '';
  $('#q').value = '';
  $('#tabArticles').classList.toggle('on', view === 'articles');
  $('#tabSections').classList.toggle('on', view === 'sections');
  buildGraph();
  renderPanel(-1);
  state.alpha = 1;
  state.running = true;
  state.k = view === 'articles' ? 0.5 : 0.32;
  state.ox = W / 2; state.oy = H / 2;
  updateRelFilter();
  state.forceDraw = true;
}

function fit() {
  const { xs, ys } = P;
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (let i = 0; i < xs.length; i++) {
    if (xs[i] < minx) minx = xs[i];
    if (xs[i] > maxx) maxx = xs[i];
    if (ys[i] < miny) miny = ys[i];
    if (ys[i] > maxy) maxy = ys[i];
  }
  const pad = 70;
  const k = clamp(Math.min((W - pad * 2) / Math.max(1, maxx - minx), (H - pad * 2) / Math.max(1, maxy - miny)), 0.04, 2.4);
  state.k = k;
  state.ox = W / 2 - ((minx + maxx) / 2) * k;
  state.oy = H / 2 - ((miny + maxy) / 2) * k;
  state.forceDraw = true;
}

function focusNode(id) {
  const i = G.idx.get(id);
  if (i == null) return;
  state.k = Math.max(state.k, G.isArt ? 0.9 : 1.6);
  state.ox = W / 2 - P.xs[i] * state.k;
  state.oy = H / 2 - P.ys[i] * state.k;
  selectNode(id);
}

/* ---------- wiring ---------- */

$('#tabArticles').addEventListener('click', () => setView('articles'));
$('#tabSections').addEventListener('click', () => setView('sections'));
$('#fit').addEventListener('click', fit);
$('#reheat').addEventListener('click', () => {
  state.alpha = 1; state.running = true; state.forceDraw = true;
});
$('#png').addEventListener('click', () => {
  const a = document.createElement('a');
  a.download = 'kbgraph-' + state.view + '.png';
  a.href = canvas.toDataURL('image/png');
  a.click();
});
$('#phys').addEventListener('change', e => {
  state.showPhysics = e.target.checked;
  if (state.showPhysics) state.forceDraw = true;
});
$('#labels').addEventListener('change', e => {
  state.showLabels = e.target.checked;
  state.forceDraw = true;
});
$('#clearSel').addEventListener('click', () => { state.selected = null; renderPanel(-1); state.forceDraw = true; });

$('#q').addEventListener('input', e => {
  state.query = e.target.value;
  state.forceDraw = true;
  const q = state.query.trim().toLowerCase();
  if (!q) { $('#qhint').textContent = 'Enter: chọn kết quả đầu tiên · Esc: xoá'; return; }
  const n = G.nodes.filter(nd => matchesNode(nd, q)).length;
  $('#qhint').textContent = n + ' nút khớp · Enter: chọn kết quả đầu tiên · Esc: xoá';
});
$('#q').addEventListener('keydown', e => {
  if (e.key === 'Enter') {
    const q = state.query.trim().toLowerCase();
    const hit = G.nodes.find(nd => matchesNode(nd, q));
    if (hit) focusNode(hit.id);
  }
  if (e.key === 'Escape') { $('#q').value = ''; state.query = ''; state.forceDraw = true; $('#q').blur(); }
});
window.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    state.selected = null; state.soloTopic = null;
    renderTopics(); renderPanel(-1); state.forceDraw = true;
  }
  if (e.key === '/' && document.activeElement !== $('#q')) { e.preventDefault(); $('#q').focus(); }
});

$('#built').textContent = META.built ? META.built.replace('T', ' ') : '';
if (REPORT.relations) {
  const total = Object.values(REPORT.relations).reduce((a, b) => a + b, 0);
  $('#legendbox').innerHTML = '<div>' + REPORT.articles + ' bài · ' + REPORT.sections + ' section · ' +
    REPORT.article_edges + ' cạnh bài · ' + REPORT.section_edges + ' cạnh section (' + total + ' quan hệ có tên)' +
    ' · kéo nền pan, lăn chuột zoom</div>';
}

resize();
new ResizeObserver(resize).observe(canvas);
buildGraph();
renderTopics();
renderPanel(-1);
state.ox = W / 2; state.oy = H / 2;
state.forceDraw = true;

function frame() {
  if (state.running && state.showPhysics) tick();
  if (state.running || state.forceDraw) { draw(); state.forceDraw = false; }
  requestAnimationFrame(frame);
}
frame();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    raise SystemExit(main())
