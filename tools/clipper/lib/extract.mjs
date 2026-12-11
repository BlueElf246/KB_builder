// Tầng 1 — đường đúng là đường mặc định.
// extract(html, url) -> { r, body }: HTML trang -> markdown đã sửa. Không gọi mạng, nên clip.mjs,
// test/ và verify.mjs cùng đi qua đúng một đường xử lý. Luật C1–C11: xem ../CONSTITUTION.md.
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';
import { extractDiagrams } from './svg-diagrams.mjs';

export async function extract(html, url, { xhtml = false } = {}) {
  // xhtml=true chỉ cho đường --from-html (artifact do browser XMLSerializer sinh, chắc chắn well-formed):
  // parse như XHTML để `<br/>` trong foreignObject không bị luật "breakout" của HTML parser phá vỡ SVG
  // (bug 2, spec 004). Heuristic xmlns là không an toàn — một số trang HTML thường cũng dán xmlns.
  const dom = new JSDOM(html, { url, virtualConsole: new VirtualConsole(),
    contentType: xhtml ? 'application/xhtml+xml' : 'text/html' });
  const doc = dom.window.document;
  // --- sửa DOM trước Defuddle ---
  unfoldTabs(doc);   // C6
  inlineIcons(doc);  // C9 (before lazy images get a real src, icons are judged on the original DOM)
  resolveLazyImages(doc); // C8
  flattenPrism(doc); // C3
  stripCodeDecor(doc); // spec 004 bug 4: class Tailwind trên pre/code làm Defuddle rơi code trong <li>
  inlineCode(doc);   // spec 004 bug 3: Defuddle làm rơi inline <code> không nằm trong link — đổi thành `text`
  // spec 004: SVG client-side "đáng lưu" → thay bằng embed giữ chỗ trước Defuddle (giữ vị trí trong markdown)
  const { files: svgFiles } = extractDiagrams(doc);
  const h1 = doc.querySelector('article h1, main h1, h1')?.textContent.trim() || '';
  const docTitle = doc.title;
  const langs = codeLangs(doc); // C4
  // --- Defuddle ---
  // C3 — Defuddle's "content patterns" truncate everything after a boilerplate-looking element: on
  // docs pages a table cell holding just `comment` (a config key) matched /^Comments?$/ and cut 140 of
  // 154 sections. Docs sites have no comment/related-post blocks to strip, so skip that pass there.
  const opts = { markdown: true };
  if (isDocusaurus(doc)) opts.removeContentPatterns = false;
  const r = await Defuddle(dom, url, opts);
  // --- sửa markdown sau Defuddle ---
  let body = (r.contentMarkdown ?? r.content ?? '').trim();
  body = fixCallouts(body);                    // C5
  body = labelTabFences(body);                 // C4
  // spec 004: Defuddle escape các dấu ngoặc của embed SVG giữ chỗ (`!\[\[kb-svg-1.svg\]\]`) — bỏ escape
  body = body.replace(/!\\\[\\\[([^\s\]]+\.svg)\\\]\\\]/g, '![[$1]]');
  // spec 004 bug 3: backtick do inlineCode chèn bị Defuddle escape thành \` — bỏ escape (backtick do mình chèn)
  body = body.replace(/\\`/g, '`');
  // trong span backtick do mình chèn, Defuddle còn escape `\_` và `\*` (code span do Defuddle tự tạo thì không)
  body = body.replace(/`([^`\n]+)`/g, (m, c) => '`' + c.replace(/\\_/g, '_').replace(/\\\*/g, '*') + '`');
  if (langs) body = relabelFences(body, langs); // C4
  r.title = fixTitle(r.title, r.site, h1, docTitle); // C2
  return { r, body, files: svgFiles };
}

export function isDocusaurus(doc) {
  return !!(doc.getElementById('__docusaurus') || doc.querySelector('meta[name="generator"][content^="Docusaurus"]'));
}

// C6 — Docusaurus tabs: only the active panel is visible, the rest carry `hidden` and get dropped by
// Defuddle. Unfold every panel under its tab label and remove the tab strip.
export function unfoldTabs(doc) {
  for (const list of doc.querySelectorAll('[role="tablist"]')) {
    const box = list.closest('.tabs-container') || list.parentElement;
    const labels = [...list.querySelectorAll('[role="tab"]')].map(t => t.textContent.trim());
    // only this container's own panels, not those of tabs nested inside a panel
    const panels = [...box.querySelectorAll('[role="tabpanel"]')]
      .filter(p => (p.parentElement.closest('.tabs-container') || box) === box);
    if (!labels.length || labels.length !== panels.length) continue;
    const out = doc.createElement('div');
    panels.forEach((p, i) => {
      const h = doc.createElement('p'); const b = doc.createElement('strong');
      b.textContent = labels[i]; h.appendChild(b); out.appendChild(h);
      p.removeAttribute('hidden');
      while (p.firstChild) out.appendChild(p.firstChild);
    });
    box.replaceWith(out);
  }
  // code block title bars ("SQL", "Python") duplicate the language already on the fence
  for (const t of doc.querySelectorAll('[class*="codeBlockTitle"]')) t.remove();
}

// C3 — Prism renders each code line as <div class="token-line">…<br></div>. Defuddle's code
// standardizer reads digit-only lines as a line-number gutter and drops output blocks such as "25".
// Rebuild each block as a plain <pre><code> (language class kept) before Defuddle sees it; code
// inside a table cell becomes inline code on one line (a markdown cell cannot hold a fenced block).
// spec 004 bug 3 — Defuddle làm rơi inline `<code>` không nằm trong link (trang DeepWiki mất tên class,
// tên tham số cấu hình). Đổi inline code thành text `` `x` `` trước Defuddle; code KHÔNG nằm trong <pre>
// (khối code `pre > code` Defuddle tự xử thành fence, không đụng).
export function inlineCode(doc) {
  for (const c of [...doc.querySelectorAll('code')]) {
    if (c.closest('pre')) continue;
    const t = doc.createTextNode('`' + c.textContent + '`');
    c.replaceWith(t);
  }
}

// spec 004 bug 4 — Defuddle đánh rơi code block lồng trong `<li>` khi phần tử `<code>` (con của `<pre>`)
// mang class Tailwind (`rounded-sm bg-[#e5e5e5] dark:bg-[#484848]/30` — trang DeepWiki; probe: code có
// class Tailwind = drop, code không class = giữ; class của `<pre>` vô hại). Chỉ bỏ token chứa `[` hoặc
// `:` khỏi class của `pre > code`; token thường giữ nguyên (không đổi hành vi ở trang khác).
export function stripCodeDecor(doc) {
  for (const code of doc.querySelectorAll('pre > code')) {
    const cls = code.getAttribute('class') || '';
    if (!cls) continue;
    const tokens = cls.split(/\s+/).filter(Boolean);
    const clean = tokens.filter(c => !/[[\]:]/.test(c));
    if (clean.length === tokens.length) continue;
    if (clean.length) code.setAttribute('class', clean.join(' '));
    else code.removeAttribute('class');
  }
}

export function flattenPrism(doc) {
  for (const pre of doc.querySelectorAll('pre.prism-code')) {
    const lines = [...pre.querySelectorAll('.token-line')];
    const text = lines.length ? lines.map(l => l.textContent.replace(/\n$/, '')).join('\n') : pre.textContent;
    const lang = [...pre.classList].find(c => c.startsWith('language-')) || '';
    const cell = pre.closest('td, th');
    if (cell) {
      const code = doc.createElement('code');
      code.textContent = text.replace(/\s*\n\s*/g, ' ').trim();
      (pre.closest('.theme-code-block') || pre).replaceWith(code);
      continue;
    }
    const np = doc.createElement('pre'); np.className = `prism-code ${lang}`.trim();
    const code = doc.createElement('code'); if (lang) code.className = lang;
    code.textContent = text.replace(/\n+$/, '');
    np.appendChild(code);
    pre.replaceWith(np);
  }
}

// C8 — lazy-loaded images (vnexpress and many news/blog sites): `src` is a 1×1 data: placeholder and
// the real URL sits in data-src / data-original / data-srcset or a <picture><source data-srcset>.
// Defuddle keeps only `src`, so the photo was lost — put the real URL into `src` first.
const LAZY_ATTRS = ['data-src', 'data-original', 'data-lazy-src', 'data-actualsrc', 'data-url'];
const firstSrcset = s => (s || '').split(',')[0].trim().split(/\s+/)[0] || '';
export function lazySrc(img) {
  for (const a of LAZY_ATTRS) { const v = img.getAttribute(a); if (v && !v.startsWith('data:')) return v.trim(); }
  const ss = firstSrcset(img.getAttribute('data-srcset'));
  if (ss) return ss;
  const pic = img.closest('picture');
  const src = pic && [...pic.querySelectorAll('source')].map(s => firstSrcset(s.getAttribute('data-srcset') || s.getAttribute('srcset'))).find(Boolean);
  return src || '';
}
export function resolveLazyImages(doc) {
  for (const img of doc.querySelectorAll('img')) {
    const src = img.getAttribute('src') || '';
    if (src && !src.startsWith('data:')) continue;
    const real = lazySrc(img);
    if (!real) continue;
    try { img.setAttribute('src', new URL(real, doc.baseURI).href); } catch { img.setAttribute('src', real); }
    img.removeAttribute('srcset');
  }
}
// C9 — a real inline UI icon: data: image with alt text that is not a lazy-load placeholder
// (placeholders are 1×1 GIFs or carry a real URL in a data-* attribute / <picture><source>).
export function isInlineIcon(img) {
  const src = img.getAttribute('src') || '';
  if (!src.startsWith('data:') || !(img.getAttribute('alt') || '').trim()) return false;
  if (/^data:image\/gif/i.test(src) || /\blazy/i.test(img.getAttribute('class') || '')) return false;
  return !lazySrc(img);
}

// C9 — inline UI icons embedded as data: URIs ("click the <img alt='New Icon'> icon") are dropped by
// Defuddle, leaving a sentence with a hole -> keep their alt text in bold.
export function inlineIcons(doc) {
  for (const img of doc.querySelectorAll('img[src^="data:"][alt]')) {
    if (!isInlineIcon(img)) continue;
    const alt = img.getAttribute('alt').trim();
    if (!alt) continue;
    const b = doc.createElement('strong'); b.textContent = alt; img.replaceWith(b);
  }
}

// C5 — Docusaurus admonitions come out of Defuddle as
//   > [!-secondary] \-secondary\n> note\n> \n> text      ->   > [!note]\n> text
export function fixCallouts(md) {
  return md.replace(/^([ \t]*)> \[!-[\w-]+\][^\n]*\n\1> ([A-Za-z][A-Za-z ]*)\n(?:\1>[ \t]*\n)?/gm,
    (_, ind, type) => `${ind}> [!${type.trim().toLowerCase().replace(/\s+/g, '-')}]\n`);
}

// C4 — a tab label followed by a fence Defuddle could not type (```markdown / ```) -> label's language
const TAB_LANG = { r: 'r', scala: 'scala', python: 'python', sql: 'sql', java: 'java', bash: 'bash', shell: 'bash', yaml: 'yaml', json: 'json' };
export function labelTabFences(md) {
  return md.replace(/^\*\*([\w ]+)\*\*\n\n```(?:markdown)?\n/gm, (all, label) => {
    const l = TAB_LANG[label.trim().toLowerCase()];
    return l ? `**${label}**\n\n\`\`\`${l}\n` : all;
  });
}

// C4 — Prism code blocks carry their real language as `language-<x>`; Defuddle turns unknown ones
// (text, r...) into ```markdown. Record them in page order to relabel the fences.
export function codeLangs(doc) {
  const pres = [...doc.querySelectorAll('pre.prism-code')];
  if (!pres.length) return null;
  return pres.map(p => {
    const l = [...p.classList].find(c => c.startsWith('language-'))?.slice(9) || '';
    return /^(text|plain|plaintext|none|txt)$/i.test(l) ? '' : l.toLowerCase();
  });
}
const FENCE = /^([ \t>]*)```([\w+-]*)[ \t]*$/gm;
export function relabelFences(md, langs) {
  const opens = [...md.matchAll(FENCE)].filter((_, i) => i % 2 === 0);
  if (opens.length !== langs.length) {
    // counts differ (Defuddle dropped a block): don't guess per block, but a ```markdown fence on a
    // page with no real markdown block is Defuddle's fallback label -> leave it unlabelled
    return langs.includes('markdown') ? md : md.replace(/^([ \t>]*)```markdown[ \t]*$/gm, '$1```');
  }
  let i = 0, open = true;
  return md.replace(FENCE, (all, ind) => {
    const out = open ? `${ind}\`\`\`${langs[i++]}` : all;
    open = !open;
    return out;
  });
}

// C2 — <title> "join | Databricks on AWS": Defuddle may take the wrong half as the title (short page
// names look like a site name). If the page's <h1> is one half of <title>, the <h1> is the title;
// otherwise drop a trailing "| <site>" from Defuddle's title.
export function fixTitle(title, site, h1, docTitle) {
  const parts = String(docTitle || '').split(/\s+[|–—]\s+/).map(s => s.trim());
  if (h1 && parts.length > 1 && parts.includes(h1)) return h1;
  let t = String(title || '').trim();
  if (site) t = t.replace(new RegExp(`\\s*[|–—-]\\s*${site.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*$`), '').trim();
  return t || h1 || title;
}
