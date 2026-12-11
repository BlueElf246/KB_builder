// Hồi quy — mỗi bug đã gặp là một test, chạy offline trên HTML lưu sẵn (test/fixtures/).
// Mỗi fixture đi qua đúng đường của clip.mjs (lib/extract.mjs), rồi:
//   1. assert triệu chứng của chính bug đó không quay lại,
//   2. lint tầng 2 (lib/rules.mjs) không có error,
//   3. verification tầng 3 (verify.mjs) đạt mọi check mức error.
// Chạy: npm test
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { extract } from '../lib/extract.mjs';
import { lintText } from '../lib/rules.mjs';
import { expectFromHtml, actualFromMd, compare } from '../verify.mjs';

const FX = join(dirname(fileURLToPath(import.meta.url)), 'fixtures');
const cache = new Map();
async function clipFixture(name) {
  if (!cache.has(name)) {
    const html = readFileSync(join(FX, `${name}.html`), 'utf8');
    const url = readFileSync(join(FX, `${name}.url`), 'utf8').trim();
    const { r, body } = await extract(html, url);
    // same front matter shape as clip.mjs (lint L01 needs it)
    const md = `---\ntitle: ${JSON.stringify(r.title)}\nsource: ${JSON.stringify(url)}\ncreated: 2026-11-30\ntags:\n  - "clippings"\n---\n${body}\n`;
    cache.set(name, { html, url, title: r.title, body, md });
  }
  return cache.get(name);
}
const fences = md => [...md.matchAll(/^[ \t>]*```(\S*)\s*$/gm)].map(m => m[1]).filter((_, i) => i % 2 === 0);

// generic gate: tầng 2 + tầng 3 on every fixture
const ALL = ['copy-into-tabs', 'file-arrival-nested-list', 'grant-deep-list', 'join-short-title', 'dataframes-icon',
  'variant-digit-output', 'update-schema-table-code', 'bundles-resources-truncation', 'query-json-text-fence', 'cli-license-note',
  'vnexpress-lazy-images'];
for (const name of ALL) {
  test(`${name}: lint tầng 2 không có error`, async () => {
    const { md } = await clipFixture(name);
    const errs = lintText(md).filter(v => v.level === 'error');
    assert.deepEqual(errs.map(v => `${v.rule} L${v.line}: ${v.msg}`), []);
  });
  test(`${name}: verification tầng 3 đạt`, async () => {
    const { html, url, md } = await clipFixture(name);
    const bad = compare(expectFromHtml(html, url), actualFromMd(md)).filter(c => c.level === 'error' && !c.ok);
    assert.deepEqual(bad.map(c => `${c.id}: ${c.detail}`), []);
  });
}

// --- one test per bug (CONSTITUTION.md, "Lỗi đã gặp") ---
test('C6 tabs: COPY INTO giữ đủ 12 khối code, mỗi tab có nhãn và đúng ngôn ngữ', async () => {
  const { body } = await clipFixture('copy-into-tabs');
  assert.equal(fences(body).length, 12);
  for (const l of ['sql', 'python', 'r', 'scala']) assert.equal(fences(body).filter(f => f === l).length, 3, `3 khối ${l}`);
  for (const l of ['SQL', 'Python', 'R', 'Scala']) assert.match(body, new RegExp(`^\\*\\*${l}\\*\\*$`, 'm'));
  assert.doesNotMatch(body, /^- SQL\n- Python/m);
});

test('C5 callouts: không còn [!-secondary], có [!note] và [!warning]', async () => {
  const { body } = await clipFixture('copy-into-tabs');
  assert.doesNotMatch(body, /\[!-/);
  assert.match(body, /^> \[!note\]$/m);
  assert.match(body, /^> \[!warning\]$/m);
});

test('C7 danh sách lồng: ý ngang hàng cùng cấp (file arrival limitations)', async () => {
  const { body } = await clipFixture('file-arrival-nested-list');
  assert.match(body, /^\t- There no limits on the number of files/m);
  assert.match(body, /^\t- Triggers can error on time out/m);   // was \t\t-
  assert.match(body, /^\t- If an existing file is modified/m);    // was \t\t-
});

test('C7 danh sách lồng sâu: GRANT parameters', async () => {
  const { body } = await clipFixture('grant-deep-list');
  assert.match(body, /^\t- \*\*`ALL PRIVILEGES`\*\*$/m);
  assert.match(body, /^\t- \*\*\[privilege type\]/m); // sibling of ALL PRIVILEGES, was \t\t-
});

test('C2 title: trang tên ngắn lấy <h1>, không phải tên site', async () => {
  const { title } = await clipFixture('join-short-title');
  assert.equal(title, 'join');
  const { title: t2 } = await clipFixture('query-json-text-fence');
  assert.doesNotMatch(t2, /Databricks on AWS/);
});

test('C9 icon: "clicking the **New Icon** icon"', async () => {
  const { body } = await clipFixture('dataframes-icon');
  assert.match(body, /Open a new notebook by clicking the \*\*New Icon\*\*/);
});

test('C3 code: khối kết quả chỉ có chữ số ("25") không bị coi là cột số dòng', async () => {
  const { body } = await clipFixture('variant-digit-output');
  assert.match(body, /^```\n25\n```$/m);
});

test('C3 code trong ô bảng: thành code inline, không có ``` trong dòng bảng', async () => {
  const { body } = await clipFixture('update-schema-table-code');
  assert.doesNotMatch(body, /^\|.*```/m);
  assert.match(body, /^\| .*`MERGE INTO target_table t USING source_table s ON t\.key = s\.key WHEN MATCHED THEN UPDATE SET \* WHEN NOT MATCHED THEN INSERT \*` \|/m);
});

test('C3 không bị cắt trang: ô bảng chứa `comment` không kích hoạt cắt boilerplate', async () => {
  const { body } = await clipFixture('bundles-resources-truncation');
  // before the fix the page stopped at "## catalogs" (4 h2 of 45)
  for (const h of ['catalogs', 'cluster', 'job', 'pipeline', 'volume \\(Unity Catalog\\)', 'Common objects']) assert.match(body, new RegExp(`^## ${h}\\s*$`, 'm'), `thiếu ## ${h}`);
  assert.ok((body.match(/^## /gm) || []).length >= 40);
  assert.ok(fences(body).length >= 100, `chỉ ${fences(body).length} khối code`);
});

test('C4 ngôn ngữ: khối text không bị gắn ```markdown', async () => {
  const { body } = await clipFixture('query-json-text-fence');
  assert.ok(!fences(body).includes('markdown'));
});

// --- site thứ hai: vnexpress.net (không phải Docusaurus) ---
test('C8 lazy-load: ảnh vnexpress lấy URL thật từ data-src, không mất ảnh', async () => {
  const { body } = await clipFixture('vnexpress-lazy-images');
  assert.match(body, /!\[Học sinh Hà Nội thi tốt nghiệp THPT 2026\. Ảnh: Hoàng Giang\]\(https:\/\/i1-vnexpress\.vnecdn\.net\/[^)]+\.jpg/);
  assert.doesNotMatch(body, /!\[[^\]]*\]\(data:/);
});

test('C9 không nhầm ảnh chờ lazy-load là icon: chú thích không bị lặp in đậm', async () => {
  const { body } = await clipFixture('vnexpress-lazy-images');
  assert.doesNotMatch(body, /\*\*Học sinh Hà Nội thi tốt nghiệp THPT 2026\. Ảnh: Hoàng Giang\*\*/);
});

test('trang không phải Docusaurus vẫn giữ bước dọn boilerplate của Defuddle', async () => {
  const { html } = await clipFixture('vnexpress-lazy-images');
  const { JSDOM, VirtualConsole } = await import('jsdom');
  const { isDocusaurus } = await import('../lib/extract.mjs');
  assert.equal(isDocusaurus(new JSDOM(html, { virtualConsole: new VirtualConsole() }).window.document), false);
});
