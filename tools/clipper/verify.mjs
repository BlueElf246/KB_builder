#!/usr/bin/env node
// Tầng 3 — verification: tải lại trang gốc của từng file bronze, đếm trong HTML rồi so với markdown.
// Bắt những lỗi lint (tầng 2) không thấy được vì cần HTML gốc. Không sửa gì.
//
//   node verify.mjs [path...]       file/thư mục bronze (mặc định: <vault>/bronze/databricks-docs-de-associate)
//   --cache <dir>                   lưu/đọc HTML đã tải (dùng lại khi chạy lại, và để lấy fixture cho test/)
//   --concurrency <n>               mặc định 4
//   --json
// Exit 1 khi có check mức error KHÔNG ĐẠT.
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync, mkdirSync } from 'node:fs';
import { join, resolve, relative, dirname } from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { JSDOM, VirtualConsole } from 'jsdom';
import { parse } from './lib/rules.mjs';
import { codeLangs, isInlineIcon, lazySrc } from './lib/extract.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const VAULT = resolve(HERE, '..', '..');
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0 Safari/537.36';

const norm = s => String(s || '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*_`\\]/g, '').replace(/\s+/g, ' ').trim().toLowerCase();

// ---------- expected values, from the source HTML ----------
export function expectFromHtml(html, url) {
  const doc = new JSDOM(html, { url, virtualConsole: new VirtualConsole() }).window.document;
  const scope = doc.querySelector('article') || doc.querySelector('main') || doc.body;
  // code in a table cell becomes inline code (flattenPrism), so it is not a fenced block
  const pres = [...scope.querySelectorAll('pre')].filter(p => !p.parentElement.closest('pre') && !p.closest('td, th'));
  const admon = [...scope.querySelectorAll('.theme-admonition, div[class^="admonition"], div[class*=" admonition_"]')]
    .filter((a, _, all) => !all.some(b => b !== a && b.contains(a)))
    // judgment (CONSTITUTION.md, Chưa quy định): Defuddle drops legal "subject to the License /
    // Privacy Notice" notes as boilerplate; not technical content, so not expected in the clip
    .filter(a => !/subject to the .*(licen[cs]e|privacy)/i.test(a.textContent));
  // labels may hold &nbsp; ("Catalog\xa0Explorer") while markdown has a plain space
  const tabLabels = [...scope.querySelectorAll('[role="tab"]')].map(t => t.textContent.replace(/\s+/g, ' ').trim());
  // same predicates as the clipper (lib/extract.mjs): lazy-load placeholders are photos, not icons
  const icons = [...scope.querySelectorAll('img')].filter(isInlineIcon).map(i => i.getAttribute('alt').trim());
  // count distinct photos: galleries repeat the same image (slideshow + thumbnail grid)
  const imgUrl = i => { const s = i.getAttribute('src') || ''; return (/^data:/.test(s) ? lazySrc(i) : s).split('?')[0]; };
  const images = new Set([...scope.querySelectorAll('img')].map(imgUrl).filter(Boolean)).size;
  // list items: own text (without nested lists / code) + depth counted in ul/ol, tab strips excluded
  const items = [];
  for (const li of scope.querySelectorAll('li:not([role="tab"])')) {
    if (li.closest('table, pre, nav, [role="tablist"]')) continue;
    let depth = 0;
    for (let p = li.parentElement; p && p !== scope; p = p.parentElement) if (/^(UL|OL)$/.test(p.nodeName)) depth++;
    const clone = li.cloneNode(true);
    for (const x of clone.querySelectorAll('ul, ol, pre, div[class*="codeBlock"], .theme-admonition')) x.remove();
    const text = norm(clone.textContent).slice(0, 40);
    if (text.length >= 12) items.push({ depth, text });
  }
  return { code: pres.length, langs: codeLangs(doc), admonitions: admon.length, tabLabels, icons, images, items };
}

// ---------- actual values, from the markdown ----------
export function actualFromMd(text) {
  const p = parse(text);
  const outside = p.lines.filter((_, i) => !p.inCode[i]);
  const langs = [];
  let open = false;
  for (const l of p.lines) { const m = l.match(/^[ \t>]*```(\S*)\s*$/); if (m) { if (!open) langs.push(m[1]); open = !open; } }
  const items = [];
  for (const raw of outside) {
    const l = raw.replace(/^(?:[ \t]*>[ \t]?)+/, ''); // list inside a callout
    const m = l.match(/^(\t*)(?:[-*+]|\d+\.) (.*)$/);
    if (m) items.push({ depth: m[1].length + 1, text: norm(m[2]) });
  }
  return {
    code: langs.length, langs,
    callouts: outside.filter(l => /^[ \t>]*> \[![\w-]+\]/.test(l)).length,
    bold: new Set(outside.map(l => l.match(/^\s*\*\*([^*]+)\*\*\s*$/)?.[1]?.replace(/\s+/g, ' ').trim()).filter(Boolean)),
    boldText: outside.join('\n'),
    images: (text.match(/!\[\[[^\]]+\]\]|!\[[^\]]*\]\([^)]+\)/g) || []).length,
    items,
  };
}

// ---------- checks (V01–V07), each tied to a law in CONSTITUTION.md ----------
export function compare(exp, act) {
  const res = [];
  const add = (id, law, level, ok, detail) => res.push({ id, law, level, ok, detail });
  add('V01', 'C3', 'error', act.code === exp.code, `khối code: HTML ${exp.code}, md ${act.code}`);
  if (exp.langs && exp.langs.length === act.code) {
    const bad = exp.langs.map((l, i) => [l, act.langs[i]]).filter(([e, a]) => (e || '') !== (a || ''));
    add('V02', 'C4', 'error', !bad.length, bad.length ? `${bad.length} khối sai ngôn ngữ, vd HTML "${bad[0][0]}" md "${bad[0][1]}"` : 'ngôn ngữ khớp');
  }
  add('V03', 'C5', 'error', act.callouts >= exp.admonitions, `hộp ghi chú: HTML ${exp.admonitions}, callout md ${act.callouts}`);
  const missingTabs = [...new Set(exp.tabLabels)].filter(l => !act.bold.has(l));
  add('V04', 'C6', 'error', !missingTabs.length, exp.tabLabels.length ? `tab: ${exp.tabLabels.length} nhãn trong HTML${missingTabs.length ? `, thiếu nhãn ${missingTabs.join(', ')}` : ''}` : 'không có tab');
  const missingIcons = [...new Set(exp.icons)].filter(a => !act.boldText.includes(`**${a}**`));
  add('V05', 'C9', 'error', !missingIcons.length, exp.icons.length ? `icon: ${exp.icons.length}${missingIcons.length ? `, mất ${missingIcons.join(', ')}` : ''}` : 'không có icon');
  // V06: each HTML list item found in md must sit at the same depth
  // only items whose text occurs once on each side: the same bullet text can appear at two depths
  // ("Analytic window functions" under two clauses), and pairing those would be a guess
  let matched = 0; const wrong = [];
  const count = (arr, f) => arr.filter(f).length;
  for (const it of exp.items) {
    if (count(exp.items, x => x.text === it.text) > 1) continue;
    const hits = act.items.filter(a => a.text.startsWith(it.text));
    if (hits.length !== 1) continue;
    const hit = hits[0];
    matched++;
    if (hit.depth !== it.depth) wrong.push(`"${it.text.slice(0, 30)}…" HTML ${it.depth} md ${hit.depth}`);
  }
  add('V06', 'C7', 'error', !wrong.length, `ý danh sách: ${matched}/${exp.items.length} đối chiếu được${wrong.length ? `, ${wrong.length} sai cấp, vd ${wrong[0]}` : ''}`);
  add('V07', 'C8', 'warn', act.images >= exp.images, `ảnh: HTML ${exp.images}, md ${act.images}`);
  return res;
}

// ---------- io ----------
function mdFiles(p) {
  const st = statSync(p);
  if (st.isFile()) return p.endsWith('.md') ? [p] : [];
  return readdirSync(p).flatMap(n => (n === '_superseded' || n === 'attachments') ? [] : mdFiles(join(p, n)));
}
async function getHtml(url, cache) {
  const f = cache && join(cache, createHash('md5').update(url).digest('hex') + '.html');
  if (f && existsSync(f)) return readFileSync(f, 'utf8');
  for (let i = 0; i < 3; i++) {
    try {
      const res = await fetch(url, { headers: { 'User-Agent': UA }, signal: AbortSignal.timeout(30000) });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const html = await res.text();
      if (f) { mkdirSync(cache, { recursive: true }); writeFileSync(f, html); }
      return html;
    } catch (e) { if (i === 2) throw e; await new Promise(r => setTimeout(r, 1500 * (i + 1))); }
  }
}

async function main() {
  const a = process.argv.slice(2);
  const o = { paths: [], cache: null, conc: 4, json: false };
  for (let i = 0; i < a.length; i++) {
    if (a[i] === '--cache') o.cache = resolve(a[++i]);
    else if (a[i] === '--concurrency') o.conc = Math.max(1, +a[++i] || 1);
    else if (a[i] === '--json') o.json = true;
    else o.paths.push(a[i]);
  }
  if (!o.paths.length) o.paths.push(join(VAULT, 'bronze', 'databricks-docs-de-associate'));
  const files = o.paths.flatMap(p => mdFiles(resolve(p)));
  const out = [];
  const queue = [...files];
  await Promise.all(Array.from({ length: Math.min(o.conc, files.length) }, async () => {
    for (let f; (f = queue.shift()); ) {
      const text = readFileSync(f, 'utf8');
      const url = text.match(/^source:\s*"?(.*?)"?\s*$/m)?.[1];
      const file = relative(VAULT, f).replace(/\\/g, '/');
      if (!url) { out.push({ file, error: 'không có source' }); continue; }
      try { out.push({ file, url, checks: compare(expectFromHtml(await getHtml(url, o.cache), url), actualFromMd(text)) }); }
      catch (e) { out.push({ file, url, error: e.message }); }
    }
  }));
  const fails = out.flatMap(r => (r.checks || []).filter(c => !c.ok).map(c => ({ file: r.file, ...c })));
  const errs = out.filter(r => r.error);
  if (o.json) { console.log(JSON.stringify({ files: out.length, fails, errors: errs }, null, 2)); }
  else {
    const ids = ['V01', 'V02', 'V03', 'V04', 'V05', 'V06', 'V07'];
    console.log(`kb-clipper verify — ${out.length} file (tải lại trang gốc)`);
    console.log('| check | luật | đạt | không đạt |\n| --- | --- | --- | --- |');
    for (const id of ids) {
      const cs = out.flatMap(r => (r.checks || []).filter(c => c.id === id));
      console.log(`| ${id} | ${cs[0]?.law ?? ''} | ${cs.filter(c => c.ok).length} | ${cs.filter(c => !c.ok).length}${cs[0]?.level === 'warn' ? ' (cảnh báo)' : ''} |`);
    }
    if (fails.length) { console.log(`\nKhông đạt (${fails.length}):`); for (const x of fails) console.log(`  ${x.id} ${x.level === 'warn' ? '(cảnh báo) ' : ''}${x.file} — ${x.detail}`); }
    if (errs.length) { console.log(`\nLỗi tải (${errs.length}):`); for (const e of errs) console.log(`  ${e.file} — ${e.error}`); }
  }
  return fails.some(x => x.level === 'error') || errs.length ? 1 : 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main().then(c => process.exit(c));
