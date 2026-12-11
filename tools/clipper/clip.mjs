#!/usr/bin/env node
// Batch web clipper for research_space/bronze — writes the same front matter as the
// Obsidian Web Clipper default template, using Defuddle (the Clipper's extraction engine).
//
//   node clip.mjs <url> [url...]          clip URLs
//   node clip.mjs -f urls.txt             clip every URL in a file (one per line, # = comment)
//   node clip.mjs --from-html <file.html> --source <url>
//                                         clip a page ALREADY RENDERED by a browser (DeepWiki etc. that
//                                         blocks plain fetchers with 429, and client-side SVG diagrams)
//   options: --out <dir>  (default: <vault>/bronze)   --tag <t> (repeatable, adds to "clippings")
//            --dry-run    --new-version (clip even if a bronze file already has this source)
//            --no-images  (keep image links online instead of saving to <out>/attachments)
//            --concurrency <n> (default 3)
//            --strict     (do not write a page that fails tầng-2 lint; see CONSTITUTION.md)

import { readFileSync, writeFileSync, readdirSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { join, dirname, resolve, relative, isAbsolute } from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { extract } from './lib/extract.mjs';
import { lintText } from './lib/rules.mjs';

const VAULT = resolve(dirname(fileURLToPath(import.meta.url)), '..', '..');
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0 Safari/537.36';
const MIN_WORDS = 150;

// ---------- args ----------
function parseArgs(argv) {
  const o = { urls: [], out: join(VAULT, 'bronze'), tags: [], dryRun: false, newVersion: false, images: true, concurrency: 3, strict: false, fromHtml: '', source: '' };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '-f' || a === '--file') o.urls.push(...readUrlFile(argv[++i]));
    else if (a === '--out') o.out = resolve(argv[++i]);
    else if (a === '--tag') o.tags.push(argv[++i]);
    else if (a === '--dry-run') o.dryRun = true;
    else if (a === '--new-version') o.newVersion = true;
    else if (a === '--from-html') o.fromHtml = resolve(argv[++i]);
    else if (a === '--source') o.source = argv[++i];
    else if (a === '--no-images') o.images = false;
    else if (a === '--strict') o.strict = true;
    else if (a === '--concurrency') o.concurrency = Math.max(1, parseInt(argv[++i], 10) || 1);
    else if (a === '-h' || a === '--help') { printHelp(); process.exit(0); }
    else if (a.startsWith('-')) { console.error(`Unknown option: ${a}`); process.exit(2); }
    else o.urls.push(a);
  }
  o.urls = [...new Set(o.urls.map(u => u.trim()).filter(Boolean))];
  if (o.fromHtml) {
    if (!o.urls.length && !o.source) { console.error('--from-html cần --source <url gốc>'); process.exit(2); }
    if (!o.source) o.source = o.urls[0];
    o.urls = [o.source]; // một artifact = một trang
  }
  return o;
}
function readUrlFile(p) {
  return readFileSync(p, 'utf8').split(/\r?\n/).map(l => l.replace(/#.*$/, '').trim()).filter(l => /^https?:\/\//i.test(l));
}
function printHelp() {
  console.log(readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 11).map(l => l.replace(/^\/\/ ?/, '')).join('\n'));
}

// ---------- helpers ----------
function normUrl(u) {
  try {
    const x = new URL(u);
    x.hash = '';
    for (const k of [...x.searchParams.keys()]) if (/^(utm_|fbclid|gclid|ref$|source$)/i.test(k)) x.searchParams.delete(k);
    return (x.origin + x.pathname.replace(/\/+$/, '') + (x.search || '')).toLowerCase();
  } catch { return u.trim().toLowerCase(); }
}

// sources already in bronze (live + _superseded) -> file name, to avoid clipping the same page twice
function existingSources(dir) {
  const map = new Map();
  const walk = d => {
    if (!existsSync(d)) return;
    for (const name of readdirSync(d)) {
      const p = join(d, name);
      if (statSync(p).isDirectory()) { if (name !== 'attachments') walk(p); continue; }
      if (!name.endsWith('.md')) continue;
      const head = readFileSync(p, 'utf8').slice(0, 3000);
      const m = head.match(/^source:\s*"?([^"\r\n]+)"?\s*$/m);
      if (m) map.set(normUrl(m[1]), p);
    }
  };
  walk(dir);
  return map;
}

// same file-name rules as the Clipper: drop characters Obsidian/Windows can't use
function safeName(title) {
  const s = title.replace(/[\\/:*?"<>|#^[\]]/g, '').replace(/\s+/g, ' ').trim().slice(0, 200).replace(/[. ]+$/, '');
  return s || 'Untitled';
}
function uniquePath(dir, base, taken) {
  let p = join(dir, `${base}.md`), n = 1;
  while (existsSync(p) || taken.has(p)) p = join(dir, `${base} ${n++}.md`);
  taken.add(p);
  return p;
}

// vault rule: every clip inside bronze/ (sub-folders included) keeps its images in bronze/attachments
function attachmentsDir(out) {
  const bronze = join(VAULT, 'bronze');
  const rel = relative(bronze, out);
  const inside = rel === '' || (!rel.startsWith('..') && !isAbsolute(rel)); // other drive -> absolute rel
  return inside ? join(bronze, 'attachments') : join(out, 'attachments');
}

function shortPath(p) {
  const r = relative(VAULT, p);
  return r.startsWith('..') ? p : r;
}

const q = s =>JSON.stringify(String(s ?? ''));            // YAML-safe double-quoted string
const today = () => new Date().toLocaleDateString('sv-SE'); // YYYY-MM-DD, local time
function isoDate(s) {
  if (!s) return '';
  const m = String(s).match(/\d{4}-\d{2}-\d{2}/);
  if (m) return m[0];
  const d = new Date(s);
  return isNaN(d) ? '' : d.toLocaleDateString('sv-SE');
}
function authors(s) {
  return String(s || '').split(/\s*(?:,|;|\band\b|&)\s*/i).map(a => a.trim()).filter(Boolean);
}

function frontMatter(r, url, extraTags, captured) {
  const lines = ['---', `title: ${q(r.title)}`, `source: ${q(url)}`];
  if (captured) lines.push(`captured: ${q(captured)}`);
  const au = authors(r.author);
  lines.push('author:', ...au.map(a => `  - ${q(`[[${a}]]`)}`));
  const pub = isoDate(r.published);
  lines.push(`published:${pub ? ' ' + pub : ''}`, `created: ${today()}`, `description: ${q(r.description)}`, 'tags:');
  for (const t of ['clippings', ...extraTags]) lines.push(`  - ${q(t)}`);
  lines.push('---');
  return lines.join('\n');
}

// ---------- images: download like the vault's clips do ----------
// ![alt](https://...) -> ![[bronze/attachments/<md5>_MD5.<ext>]]\n[Source](https://...)
const IMG_EXT = { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/gif': 'gif', 'image/webp': 'webp', 'image/svg+xml': 'svg', 'image/avif': 'avif' };
async function localizeImages(md, attDir, dryRun) {
  const re = /!\[([^\]]*)\]\((https?:\/\/[^)\s]+)(?:\s+"[^"]*")?\)/g;
  const urls = [...new Set([...md.matchAll(re)].map(m => m[2]))];
  const local = new Map();
  let failed = 0;
  for (const u of urls) {
    try {
      const res = await fetch(u, { headers: { 'User-Agent': UA }, signal: AbortSignal.timeout(20000) });
      const type = (res.headers.get('content-type') || '').split(';')[0].trim();
      if (!res.ok || !IMG_EXT[type]) throw new Error();
      const buf = Buffer.from(await res.arrayBuffer());
      if (buf.length > 15 * 1024 * 1024) throw new Error();
      const name = `${createHash('md5').update(buf).digest('hex')}_MD5.${IMG_EXT[type]}`;
      if (!dryRun) { mkdirSync(attDir, { recursive: true }); const p = join(attDir, name); if (!existsSync(p)) writeFileSync(p, buf); }
      local.set(u, relative(VAULT, join(attDir, name)).replace(/\\/g, '/'));
    } catch { failed++; } // keep the online link
  }
  const out = md.replace(re, (all, _alt, u) => local.has(u) ? `![[${local.get(u)}]]\n[Source](${u})` : all);
  return { md: out, saved: local.size, failed };
}

// ---------- clip one ----------
// item = { url, html? }: có `html` (từ --from-html) thì parse trực tiếp, KHÔNG fetch (FR-1)
async function clip(item) {
  if (item.html) {
    const { r, body, files } = await extract(item.html, item.url, { xhtml: true }); // tầng 1: lib/extract.mjs
    if (!body) throw new Error('no content extracted');
    return { r, body, svgFiles: files, captured: createHash('sha1').update(Buffer.from(item.html, 'utf8')).digest('hex').slice(0, 12) };
  }
  let res;
  try {
    res = await fetch(item.url, {
      headers: { 'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml', 'Accept-Language': 'vi,en;q=0.8' },
      redirect: 'follow',
      signal: AbortSignal.timeout(30000),
    });
  } catch (e) {
    throw new Error(`không tải được trang: ${e.cause?.code || e.cause?.message || e.message}`);
  }
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const type = res.headers.get('content-type') || '';
  if (!/html|xml/i.test(type)) throw new Error(`not an HTML page (${type})`);
  const html = await res.text();
  const { r, body, files } = await extract(html, res.url); // tầng 1: lib/extract.mjs
  if (!body) throw new Error('no content extracted');
  return { r, body, svgFiles: files, captured: '' };
}

// ---------- main ----------
async function main() {
  const o = parseArgs(process.argv.slice(2));
  if (!o.urls.length) { printHelp(); process.exit(2); }
  if (!o.dryRun) mkdirSync(o.out, { recursive: true });

  const seen = existingSources(o.out);
  const taken = new Set();
  const results = { ok: [], skipped: [], failed: [], thin: [], lint: [] };

  const queue = o.fromHtml ? [{ url: o.urls[0], html: readFileSync(o.fromHtml, 'utf8') }] : o.urls.map(u => ({ url: u }));
  async function worker() {
    for (let item; (item = queue.shift()); ) {
      const url = item.url;
      const dup = seen.get(normUrl(url));
      if (dup && !o.newVersion) { results.skipped.push(`${url}  (đã có: ${shortPath(dup)})`); continue; }
      try {
        const { r, body: raw, svgFiles = [], captured = '' } = await clip(item);
        // SVG diagrams: đổi tên giữ chỗ `kb-svg-N.svg` theo tên bài (slug = tên file md), ghi file thật;
        // embed đưa về đường vault-relative như localizeImages (luật C8/L08 đòi bronze/attachments/)
        const base = safeName(r.title || new URL(item.url).hostname);
        const attDir = attachmentsDir(o.out);
        const svgRel = name => relative(VAULT, join(attDir, name)).replace(/\\/g, '/');
        let svgMd = raw.replace(/kb-svg-(\d+)\.svg/g, (_, n) => `${base}-${n}.svg`)
          .replace(/!\[\[([^/\]]+\.svg)\]\]/g, (_, name) => `![[${svgRel(name)}]]`);
        for (const f of svgFiles) {
          const name = f.name.replace(/^kb-svg-(\d+)\.svg$/, `${base}-$1.svg`);
          if (!o.dryRun) { mkdirSync(attDir, { recursive: true }); writeFileSync(join(attDir, name), f.svg, 'utf8'); }
        }
        const img = o.images ? await localizeImages(svgMd, attDir, o.dryRun) : { md: svgMd, saved: 0, failed: 0 };
        const title = r.title || new URL(item.url).hostname;
        const path = uniquePath(o.out, base, taken);
        const text = `${frontMatter({ ...r, title }, item.url, o.tags, captured)}\n${img.md}\n`;
        const rel = shortPath(path);
        // tầng 2 ngay sau khi clip (như hook): lint đúng file sắp ghi
        const errs = lintText(text, { vault: VAULT }).filter(v => v.level === 'error');
        for (const v of errs) results.lint.push(`${rel}:${v.line}  ${v.rule}/${v.law}  ${v.msg}`);
        if (errs.length && o.strict) throw new Error(`lint: ${errs.length} lỗi (${[...new Set(errs.map(v => v.rule))].join(', ')}) — --strict nên không ghi file`);
        if (!o.dryRun) writeFileSync(path, text, 'utf8');
        const svgNote = svgFiles.length ? `, ${svgFiles.length} sơ đồ SVG` : '';
        const imgNote = o.images && (img.saved || img.failed) ? `, ${img.saved} ảnh tải về${img.failed ? `, ${img.failed} ảnh giữ link online` : ''}` : '';
        results.ok.push(`${rel}  (${r.wordCount ?? '?'} từ${svgNote}${imgNote})`);
        if ((r.wordCount ?? 0) < MIN_WORDS) results.thin.push(`${rel} — chỉ ${r.wordCount ?? 0} từ: có thể trang cần đăng nhập/paywall hoặc dựng bằng JavaScript`);
        console.log(`${errs.length ? '⚠' : '✔'} ${url}\n   → ${rel}${errs.length ? `  (lint: ${errs.map(v => v.rule).join(', ')})` : ''}`);
      } catch (e) {
        results.failed.push(`${url}  — ${e.message}`);
        console.log(`✘ ${url}  — ${e.message}`);
      }
    }
  }
  await Promise.all(Array.from({ length: Math.min(o.concurrency, o.urls.length) }, worker));

  const sec = (h, a) => a.length && console.log(`\n${h} (${a.length}):\n  ${a.join('\n  ')}`);
  console.log(`\n=== ${o.dryRun ? 'DRY RUN — ' : ''}${results.ok.length} clipped, ${results.skipped.length} skipped, ${results.failed.length} failed ===`);
  sec('Đã clip', results.ok); sec('Bỏ qua (trùng source)', results.skipped);
  sec('Cảnh báo nội dung mỏng', results.thin); sec('Lint tầng 2 (CONSTITUTION.md)', results.lint); sec('Lỗi', results.failed);
  if (results.ok.length) console.log('\nKiểm tiếp tầng 3 (so với trang gốc): npm run verify -- <thư mục>');
  process.exit(results.failed.length || results.lint.length ? 1 : 0);
}

main();
