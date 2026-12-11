#!/usr/bin/env node
// Tầng 2 — lint file bronze theo CONSTITUTION.md, có baseline kiểu ratchet.
//
//   node check.mjs [path...]            lint file/thư mục (mặc định: <vault>/bronze, bỏ _superseded)
//   --baseline <file>                   mặc định: lint-baseline.json cạnh script
//   --init-baseline                     tạo baseline từ vi phạm hiện có (chỉ khi chưa có baseline)
//   --update-baseline                   bỏ khỏi baseline các vi phạm đã sửa; KHÔNG thêm vi phạm mới
//   --json                              in kết quả dạng JSON
// Exit 1 khi có vi phạm mức error chưa nằm trong baseline.
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, resolve, relative, dirname } from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { lintText } from './lib/rules.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const VAULT = resolve(HERE, '..', '..');

function mdFiles(p) {
  const st = statSync(p);
  if (st.isFile()) return p.endsWith('.md') ? [p] : [];
  return readdirSync(p).flatMap(n => (n === '_superseded' || n === 'attachments' || n.startsWith('.')) ? [] : mdFiles(join(p, n)));
}
const rel = p => relative(VAULT, p).replace(/\\/g, '/');
// stable key: file + rule + content of the offending line (line numbers move when files change)
const keyOf = v => `${v.file}::${v.rule}::${createHash('sha1').update(v.text || '').digest('hex').slice(0, 10)}`;

// cross-file rule: several files with the same title but different sources = title is the site name (C2)
function duplicateTitles(files) {
  const by = new Map();
  for (const { file, text } of files) {
    const t = text.match(/^title:\s*"?(.*?)"?\s*$/m)?.[1], s = text.match(/^source:\s*"?(.*?)"?\s*$/m)?.[1];
    if (!t || !s) continue;
    if (!by.has(t)) by.set(t, new Map());
    by.get(t).set(s, file);
  }
  const out = [];
  for (const [t, srcs] of by) if (srcs.size > 2) for (const file of srcs.values())
    out.push({ file, rule: 'L02', level: 'error', law: 'C2', line: 2, text: t, msg: `${srcs.size} file khác nguồn cùng title "${t}" — title đang là tên site; sửa fixTitle()` });
  return out;
}

// the constitution governs web clips only (tag `clippings`, written by clip.mjs or the Obsidian
// Web Clipper); DRDs / PDF exports dropped into bronze are out of scope unless named explicitly
const isClip = text => /^tags:\s*\n(?:\s+- .*\n)*?\s+- "?clippings"?\s*$/m.test(text.replace(/\r/g, ''));

export function lintFiles(paths) {
  const files = paths.flatMap(p => {
    const abs = resolve(p);
    const explicitFile = statSync(abs).isFile();
    return mdFiles(abs).map(f => ({ f, explicitFile }));
  }).map(({ f, explicitFile }) => ({ file: rel(f), text: readFileSync(f, 'utf8'), explicitFile }))
    .filter(x => x.explicitFile || isClip(x.text));
  const vs = files.flatMap(({ file, text }) => lintText(text, { vault: VAULT }).map(v => ({ file, ...v })));
  vs.push(...duplicateTitles(files));
  return { files: files.length, violations: vs };
}

function main() {
  const a = process.argv.slice(2);
  const opt = { paths: [], baseline: join(HERE, 'lint-baseline.json'), init: false, update: false, json: false };
  for (let i = 0; i < a.length; i++) {
    if (a[i] === '--baseline') opt.baseline = resolve(a[++i]);
    else if (a[i] === '--init-baseline') opt.init = true;
    else if (a[i] === '--update-baseline') opt.update = true;
    else if (a[i] === '--json') opt.json = true;
    else if (a[i] === '-h' || a[i] === '--help') { console.log(readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 10).map(l => l.replace(/^\/\/ ?/, '')).join('\n')); return 0; }
    else opt.paths.push(a[i]);
  }
  if (!opt.paths.length) opt.paths.push(join(VAULT, 'bronze'));

  const { files, violations } = lintFiles(opt.paths);
  const errors = violations.filter(v => v.level === 'error');
  const baseline = existsSync(opt.baseline) ? new Set(JSON.parse(readFileSync(opt.baseline, 'utf8')).keys) : null;

  if (opt.init) {
    if (baseline) { console.error(`baseline đã có (${opt.baseline}) — dùng --update-baseline để rút ngắn`); return 2; }
    const keys = [...new Set(errors.map(keyOf))].sort();
    writeFileSync(opt.baseline, JSON.stringify({ note: 'vi phạm cũ đã biết; chỉ được ngắn đi (CONSTITUTION.md)', created: new Date().toLocaleDateString('sv-SE'), keys }, null, 2) + '\n');
    console.log(`baseline: ${keys.length} vi phạm cũ ghi vào ${rel(opt.baseline)}`);
    return 0;
  }
  const known = baseline ?? new Set();
  const fresh = errors.filter(v => !known.has(keyOf(v)));
  const fixed = [...known].filter(k => !errors.some(v => keyOf(v) === k));
  if (opt.update && baseline) {
    const keep = [...known].filter(k => !fixed.includes(k)); // only shrink
    const old = JSON.parse(readFileSync(opt.baseline, 'utf8'));
    writeFileSync(opt.baseline, JSON.stringify({ ...old, keys: keep }, null, 2) + '\n');
    console.log(`baseline: bỏ ${fixed.length} vi phạm đã sửa, còn ${keep.length}${fresh.length ? ` — ${fresh.length} vi phạm MỚI không được thêm vào baseline, hãy sửa` : ''}`);
  }

  if (opt.json) { console.log(JSON.stringify({ files, new: fresh, baselined: errors.length - fresh.length, warnings: violations.filter(v => v.level === 'warn'), fixed }, null, 2)); return fresh.length ? 1 : 0; }

  const byRule = {};
  for (const v of violations) (byRule[v.rule] ??= { error: 0, warn: 0, new: 0 })[v.level]++;
  for (const v of fresh) byRule[v.rule].new++;
  console.log(`kb-clipper check — ${files} file`);
  console.log('| rule | error | mới (ngoài baseline) | cảnh báo |\n| --- | --- | --- | --- |');
  for (const r of Object.keys(byRule).sort()) console.log(`| ${r} | ${byRule[r].error} | ${byRule[r].new} | ${byRule[r].warn} |`);
  if (fresh.length) {
    console.log(`\nVi phạm mới (${fresh.length}):`);
    for (const v of fresh.slice(0, 50)) console.log(`  ${v.file}:${v.line}  ${v.rule}/${v.law}  ${v.msg}${v.text ? `\n      ${v.text}` : ''}`);
    if (fresh.length > 50) console.log(`  … và ${fresh.length - 50} vi phạm nữa (--json để xem hết)`);
  }
  if (fixed.length && !opt.update) console.log(`\n${fixed.length} vi phạm trong baseline đã được sửa — chạy --update-baseline để rút ngắn baseline.`);
  return fresh.length ? 1 : 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) process.exit(main());
