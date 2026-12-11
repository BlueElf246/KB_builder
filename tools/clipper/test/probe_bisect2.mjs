import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';

const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
const li = [...doc.querySelectorAll('li')].find(e => e.textContent.includes('parse JSON config'));
let real = li.outerHTML;

async function test(label, olHtml) {
  const page = `<!doctype html><html><head><title>t</title></head><body><article><h1>T</h1>${olHtml}</article></body></html>`;
  const dom = new JSDOM(page, { url: 'https://x', virtualConsole: new VirtualConsole() });
  const r = await Defuddle(dom, 'https://x', { markdown: true });
  const body = (r.contentMarkdown ?? r.content ?? '');
  console.log(`${label}: giữ = ${body.includes('parse_json_config')}`);
}

// 1. bỏ xmlns
await test('bỏ xmlns', `<ol>${real.replace(/ xmlns="http:\/\/www\.w3\.org\/1999\/xhtml"/g, '')}</ol>`);
// 2. bỏ class của pre/code
await test('bỏ class pre/code', `<ol>${real.replace(/ class="[^"]*"/g, '')}</ol>`);
// 3. chỉ giữ content, dựng lại như probe cũ
const codeText = li.querySelector('code')?.textContent;
const pText = li.querySelector('p')?.outerHTML;
await test('dựng lại: p giữ nguyên + pre class="x" > code class="y"', `<ol><li>${pText}<pre class="x"><code class="y">${codeText}</code></pre></li></ol>`);
// 4. real nhưng bỏ style…? pre chỉ có class — thử bỏ target/rel của link? li1 không có link.
// 5. giữ real, đổi pre thành div
await test('real nhưng pre → div', `<ol>${real.replace(/<pre[^>]*>/, '<div>').replace(/<\/pre>/, '</div>')}</ol>`);
