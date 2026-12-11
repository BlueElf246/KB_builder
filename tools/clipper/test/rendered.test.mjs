// Tầng 1 spec 004-clipper-rendered-html: SVG client-side "đáng lưu" thành attachment + embed đúng vị trí.
// Fixture: test/fixtures/rendered-svg.html — SVG Mermaid lớn (id ngẫu nhiên, foreignObject, style hex),
// icon 16px không text, <img> thường, 1 bảng. Chạy: npm test
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { JSDOM, VirtualConsole } from 'jsdom';
import { extractDiagrams } from '../lib/svg-diagrams.mjs';
import { extract } from '../lib/extract.mjs';

const FX = join(dirname(fileURLToPath(import.meta.url)), 'fixtures');
const html = readFileSync(join(FX, 'rendered-svg.html'), 'utf8');
const URLX = 'https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings';

function dom() {
  // fixture là XHTML (mô phỏng artifact từ browser XMLSerializer) — parse đúng chế độ như extract() làm
  return new JSDOM(html, { url: URLX, contentType: 'application/xhtml+xml' }).window.document;
}

const SLUG = 'deepwiki-treesearch-fts5-vs-vector-embeddings';
const caches = new Map();
async function clipThrough() {
  if (!caches.has('x')) {
    const { r, body, files } = await extract(html, URLX, { xhtml: true });
    caches.set('x', { title: r.title, body, files });
  }
  return caches.get('x');
}

test('[unit] hai SVG lớn được xuất thành file, icon 16px bị bỏ qua', () => {
  const d = dom();
  const { files } = extractDiagrams(d, { slug: SLUG });
  assert.equal(files.length, 2);
  assert.deepEqual(files.map(f => f.name), [`${SLUG}-1.svg`, `${SLUG}-2.svg`]);
  // svg gốc được thay bằng node embed; icon nhỏ còn nguyên
  assert.equal(d.querySelectorAll('p > strong.kb-svg-embed, p:only-child').length > 0, true);
  const remaining = [...d.querySelectorAll('svg')];
  assert.equal(remaining.length, 1, 'chỉ icon 16px còn lại trong DOM');
  assert.equal(remaining[0].getAttribute('viewBox'), '0 0 16 16');
});

test('[unit] svg được thay bằng embed đúng vị trí DOM (giữa hai đoạn văn lân cận)', () => {
  const d = dom();
  extractDiagrams(d, { slug: SLUG });
  const texts = [...d.querySelector('main').children].map(n => n.textContent.trim());
  assert.deepEqual(texts[2], `![[${SLUG}-1.svg]]`);
  assert.deepEqual(texts[8], `![[${SLUG}-2.svg]]`);
});

test('[unit] serialize giữ style hex, foreignObject, viewBox — id chuẩn hoá thành mermaid-N', () => {
  const { files } = extractDiagrams(dom(), { slug: SLUG });
  const [f1, f2] = files;
  assert.match(f1.svg, /viewBox="0 0 1028\.30 478"/);
  assert.match(f1.svg, /<style>/);
  assert.match(f1.svg, /foreignObject/);
  assert.match(f1.svg, /mermaid-1/);
  assert.doesNotMatch(f1.svg, /mermaid-pva4lkcw1z/);
  assert.match(f2.svg, /mermaid-2/);
  assert.doesNotMatch(f2.svg, /secondDiagram-9z/);
  assert.match(f1.svg, /^<svg[^>]*xmlns="http:\/\/www\.w3\.org\/2000\/svg"/);
});

// hồi quy (bug 2): SVG nạp qua <img> cần XML hợp lệ — outerHTML kiểu HTML làm `<br>` hở trong foreignObject
test('[unit] mỗi file SVG parse được như XML (không parsererror), kể cả <br> trong foreignObject', () => {
  const { files } = extractDiagrams(dom(), { slug: SLUG });
  const win = new JSDOM('').window;
  for (const f of files) {
    const doc = new win.DOMParser().parseFromString(f.svg, 'image/svg+xml');
    const err = doc.querySelector('parsererror');
    assert.ok(!err, `${f.name}: XML lỗi — ${(err?.textContent || '').slice(0, 120)}`);
  }
  assert.match(files.map(f => f.svg).join('\n'), /<br\s*\/>/, 'br phải tự đóng kiểu XML');
});

test('[unit] id Mermaid ngẫu nhiên mỗi render → hai DOM khác id cho cùng output', () => {
  const a = extractDiagrams(dom(), { slug: SLUG });
  const b = extractDiagrams(dom(), { slug: SLUG });
  const doc2 = dom();
  doc2.querySelector('svg#mermaid-pva4lkcw1z').setAttribute('id', 'mermaid-khac-7f');
  const c = extractDiagrams(doc2, { slug: SLUG });
  assert.deepEqual(a.files.map(f => f.svg), b.files.map(f => f.svg));
  assert.deepEqual(b.files.map(f => f.svg), c.files.map(f => f.svg), 'id khác → sau chuẩn hoá vẫn giống');
});

test('[tích hợp] qua extract(): embed đúng vị trí trong markdown, img + bảng nguyên vẹn', async () => {
  const { body, files } = await clipThrough();
  const i1 = body.indexOf('Para one before diagram.');
  const e1 = body.indexOf(`![[${SLUG}-1.svg]]`) >= 0 || body.indexOf('![[kb-svg-1.svg]]') >= 0;
  const eName = body.match(/!\[\[([^\]]+?)\.svg\]\]/g) || [];
  assert.equal(eName.length, 2, `2 embed svg trong markdown, thấy: ${eName}`);
  const i2 = body.indexOf('Para two after diagram.');
  const i3 = body.indexOf('Para three after second diagram.');
  const pos = eName.map(e => body.indexOf(e));
  assert.ok(i1 < pos[0] && pos[0] < i2, 'embed 1 giữa hai đoạn');
  assert.ok(i2 < pos[1] && pos[1] < i3, 'embed 2 giữa hai đoạn');
  assert.ok(e1);
  assert.match(body, /https:\/\/example\.com\/pic\.png/);
  assert.match(body, /Aspect/);
  assert.equal(files.length, 2);
  assert.deepEqual(files.map(f => f.name), ['kb-svg-1.svg', 'kb-svg-2.svg']);
});

test('[tích hợp] tất định: hai lần extract trên cùng HTML cho cùng markdown + files', async () => {
  const a = await extract(html, URLX, { xhtml: true });
  const b = await extract(html, URLX, { xhtml: true });
  assert.equal(a.body, b.body);
  assert.deepEqual(a.files, b.files);
});

// hồi quy (bug 3): Defuddle làm rơi inline <code> không nằm trong link — tên class/tham số biến mất
test('[tích hợp] inline <code> được giữ lại thành `text`, không mất identifier', async () => {
  const { body } = await clipThrough();
  assert.match(body, /`TreeSearch`/);
  assert.match(body, /`max_nodes_per_doc`/);
  assert.ok(!/- : Default 5/.test(body), 'dòng "- : Default 5" (mất tên) không được xuất hiện');
});

// hồi quy (bug 4): code block lồng trong <li> với class Tailwind trên pre/code bị Defuddle đánh rơi
test('[tích hợp] code trong <li> với class trang trí không bị rơi', async () => {
  const { body } = await clipThrough();
  assert.match(body, /def parse_json_config\(\.\.\.\)/, 'code trong li phải còn trong markdown');
  assert.match(body, /Query: "parse JSON config"/);
});

// hồi quy (bug bắt được trên clip thật DeepWiki): sơ đồ nằm trong <pre> — Defuddle biến thành fence code
// làm embed không render → cả pre chỉ chứa svg phải được thay bằng embed
test('[tích hợp] embed svg không được nằm trong fence code', async () => {
  const { body } = await clipThrough();
  const lines = body.split('\n');
  for (const [i, l] of lines.entries()) {
    if (/!\[\[[^\]]+\.svg\]\]/.test(l)) {
      const prev = lines.slice(0, i).reverse().find(x => x.trim());
      assert.ok(!/^\s*```/.test(prev ?? ''), `embed dòng ${i + 1} nằm ngay sau fence: ${prev}`);
      const next = lines.slice(i + 1).find(x => x.trim());
      assert.ok(!/^\s*```/.test(next ?? ''), `embed dòng ${i + 1} nằm ngay trước fence: ${next}`);
    }
  }
});

// ---- tầng 2 (spec 004): scan tĩnh — module SVG/embed không được gọi mạng; --from-html chỉ đọc file ----
test('[tầng 2] lib/svg-diagrams.mjs và lib/extract.mjs không gọi mạng', () => {
  const HERE = dirname(fileURLToPath(import.meta.url));
  for (const f of ['svg-diagrams.mjs', 'extract.mjs']) {
    const src = readFileSync(join(HERE, '..', 'lib', f), 'utf8');
    assert.ok(!/\bfetch\s*\(/.test(src), `${f} không được gọi fetch`);
    assert.ok(!/from\s+['"](node:)?(https?|undici|axios|got)['"]/.test(src), `${f} không được import module mạng`);
    assert.ok(!/createConnection|XMLHttpRequest/.test(src), `${f} không được mở socket`);
  }
});

test('[tầng 2] đường --from-html trong clip.mjs chỉ đọc file (readFileSync), không fetch', () => {
  const src = readFileSync(join(dirname(fileURLToPath(import.meta.url)), '..', 'clip.mjs'), 'utf8');
  // chỉ nhánh `if (item.html) {...}` của clip() — chấm dứt trước đường fetch cũ (let res;)
  const branch = src.slice(src.indexOf('if (item.html)'), src.indexOf('let res;'));
  assert.ok(branch.length < 800 && branch.length > 100, `nhánh tách đúng (độ dài ${branch.length})`);
  assert.ok(!/fetch\(/.test(branch), 'nhánh --from-html không được gọi fetch');
  assert.match(branch, /await extract\(/);
  // fetch cũ vẫn phải ở lại cho đường URL trực tiếp (không phá FR-4)
  assert.match(src, /await fetch\(/);
});
