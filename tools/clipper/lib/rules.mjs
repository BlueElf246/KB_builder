// Tầng 2 — lint tất định cho file bronze (markdown). Không cần mạng.
// lintText(text, ctx) -> [{ rule, level, line, text, msg }]
//   ctx.vault: gốc vault (để kiểm ảnh tồn tại, L08)
// Mỗi rule ứng với một luật trong ../CONSTITUTION.md; msg nói nguyên nhân gốc và chỗ sửa.
import { existsSync } from 'node:fs';
import { join } from 'node:path';

const FENCE_LINE = /^([ \t>]*)```(\S*)\s*$/;
const LANG_NAMES = new Set(['sql', 'python', 'r', 'scala', 'java', 'bash', 'shell', 'yaml', 'json', 'javascript', 'typescript', 'go', 'c#', 'powershell', 'terraform', 'hcl']);

// Split into front matter + body lines, marking which body lines are inside a code block.
export function parse(text) {
  const t = text.replace(/\r/g, '');
  const m = t.match(/^---\n([\s\S]*?)\n---\n?/);
  const fm = m ? m[1] : null;
  const offset = m ? m[0].split('\n').length - 1 : 0; // body line i is file line offset + i + 1
  const lines = (m ? t.slice(m[0].length) : t).split('\n');
  const inCode = []; let open = false; let fences = 0;
  for (const l of lines) {
    const f = FENCE_LINE.test(l);
    if (f) { fences++; inCode.push(true); open = !open; continue; }
    inCode.push(open);
  }
  return { fm, lines, inCode, offset, fences };
}
const fmField = (fm, k) => fm?.match(new RegExp(`^${k}:[ \\t]*(.*)$`, 'm'))?.[1]?.trim().replace(/^"(.*)"$/, '$1');
const stripInlineCode = l => l.replace(/`+[^`]*`+/g, '');

export const RULES = [
  { id: 'L01', level: 'error', law: 'C1', check({ fm }) {
    if (fm == null) return [{ abs: true, line: 1, msg: 'thiếu front matter — file phải do clip.mjs sinh ra (frontMatter())' }];
    const out = [];
    for (const k of ['title', 'source', 'created']) if (!fmField(fm, k)) out.push({ abs: true, line: 1, msg: `front matter thiếu \`${k}\`` });
    if (!/^tags:\s*\n(\s+- .*\n?)*/m.test(fm + '\n') || !/^\s+- "?clippings"?\s*$/m.test(fm)) out.push({ abs: true, line: 1, msg: '`tags` phải có `clippings`' });
    return out;
  } },
  { id: 'L02', level: 'error', law: 'C2', check({ fm }) {
    const t = fmField(fm, 'title') || '';
    // only ' | ' — an em dash is a normal separator in real titles ("DRD — Audit trail…")
    return /\s\|\s\S/.test(t) ? [{ abs: true, line: 2, text: t, msg: `title còn đuôi tên site ("${t}") — sửa fixTitle() trong lib/extract.mjs (dùng <h1>)` }] : [];
  } },
  { id: 'L03', level: 'error', law: 'C3', check({ fences, lines }) {
    return fences % 2 ? [{ line: lines.length, msg: `số dòng \`\`\` lẻ (${fences}) — một khối code không đóng; xem relabelFences()/Defuddle` }] : [];
  } },
  { id: 'L04', level: 'error', law: 'C4', check({ lines }) {
    const out = []; let open = false;
    lines.forEach((l, i) => {
      const m = l.match(FENCE_LINE); if (!m) return;
      if (!open && m[2] === 'markdown') out.push({ line: i, text: l, msg: 'khối code gắn `markdown` — thường là nhãn dự phòng của Defuddle cho text/R; sửa codeLangs()/relabelFences(). Nếu đúng là markdown: thêm vào baseline' });
      open = !open;
    });
    return out;
  } },
  { id: 'L05', level: 'error', law: 'C5', check({ lines, inCode }) {
    return lines.flatMap((l, i) => !inCode[i] && /\[!-[\w-]+\]/.test(l) ? [{ line: i, text: l, msg: 'callout dạng `[!-secondary]` — hộp ghi chú Docusaurus chưa qua fixCallouts()' }] : []);
  } },
  { id: 'L06', level: 'error', law: 'C6', check({ lines, inCode }) {
    // a run of >= 2 list items that are only language names = leftover tab strip
    const out = [];
    for (let i = 0; i < lines.length - 1; i++) {
      const a = lines[i].match(/^\s*- (\S[\w# ]*)$/), b = lines[i + 1].match(/^\s*- (\S[\w# ]*)$/);
      if (!inCode[i] && a && b && LANG_NAMES.has(a[1].toLowerCase()) && LANG_NAMES.has(b[1].toLowerCase())) {
        out.push({ line: i, text: `${lines[i]} / ${lines[i + 1]}`, msg: 'còn dải nhãn tab (danh sách tên ngôn ngữ) — tab chưa được unfoldTabs() gỡ, các tab khác có thể đã mất' });
        while (i < lines.length - 1 && /^\s*- \S[\w# ]*$/.test(lines[i + 1])) i++;
      }
    }
    return out;
  } },
  { id: 'L07', level: 'error', law: 'C7', check({ lines, inCode }) {
    const out = []; let prev = null;
    lines.forEach((l, i) => {
      if (inCode[i]) return;
      const m = l.match(/^(\t*)(?:[-*+] |\d+\. )/);
      if (m) {
        const d = m[1].length;
        if (prev !== null && d > prev + 1) out.push({ line: i, text: l.trim().slice(0, 80), msg: `ý danh sách thụt ${d} bậc ngay sau ý ${prev} bậc — lỗi thụt kép của Defuddle; chạy \`node patch-defuddle.mjs\`` });
        prev = d;
      } else if (/^\S/.test(l)) prev = null; // a top-level paragraph ends the list
    });
    return out;
  } },
  { id: 'L08', level: 'error', law: 'C8', check({ lines, inCode }, ctx) {
    const out = [];
    lines.forEach((l, i) => {
      if (inCode[i]) return;
      for (const [, p] of l.matchAll(/!\[\[([^\]|]+\.(?:png|jpe?g|gif|webp|svg|avif))(?:\|[^\]]*)?\]\]/gi)) {
        if (!p.startsWith('bronze/attachments/')) out.push({ line: i, text: p, msg: 'ảnh không nằm trong bronze/attachments/ — xem attachmentsDir() trong clip.mjs' });
        else if (ctx.vault && !existsSync(join(ctx.vault, p))) out.push({ line: i, text: p, msg: 'file ảnh không tồn tại' });
      }
    });
    return out;
  } },
  { id: 'L09', level: 'error', law: 'C10', check({ lines, inCode }) {
    return lines.flatMap((l, i) => {
      if (inCode[i]) return [];
      const s = stripInlineCode(l);
      const m = s.match(/<\/?(div|span|svg|path|button|details|summary|section|figure|iframe)\b[^>]*>|&(amp|lt|gt|nbsp|quot|#\d+);/i);
      return m ? [{ line: i, text: m[0], msg: 'còn thẻ HTML / entity ngoài khối code — Defuddle chưa chuyển hết; cân nhắc sửa DOM trong lib/extract.mjs' }] : [];
    });
  } },
  { id: 'L10', level: 'warn', law: 'C11', check({ lines, inCode }) {
    const words = lines.filter((_, i) => !inCode[i]).join(' ').split(/\s+/).filter(w => /\w/.test(w)).length;
    return words < 150 ? [{ abs: true, line: 1, msg: `chỉ ${words} từ — trang có thể cần đăng nhập, paywall hoặc dựng bằng JavaScript` }] : [];
  } },
  { id: 'L11', level: 'error', law: 'C3', check({ lines, inCode }) {
    return lines.flatMap((l, i) => !inCode[i] && /^\s*\|.*```/.test(l) ? [{ line: i, text: l.slice(0, 100), msg: 'dấu ``` nằm trong dòng bảng — khối code trong ô bảng bị ép một dòng; flattenPrism() phải đổi nó thành code inline' }] : []);
  } },
];

export function lintText(text, ctx = {}) {
  const p = parse(text);
  const out = [];
  for (const r of RULES) {
    for (const v of r.check(p, ctx)) {
      out.push({ rule: r.id, level: r.level, law: r.law, line: v.abs ? v.line : v.line + p.offset + 1, text: v.text ?? (p.lines[v.line] ?? '').trim().slice(0, 120), msg: v.msg });
    }
  }
  return out;
}
