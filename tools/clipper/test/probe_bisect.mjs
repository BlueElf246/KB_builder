import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';

const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
const li = [...doc.querySelectorAll('li')].find(e => e.textContent.includes('parse JSON config'));
const ol = li.closest('ol');
const lis = [...ol.children];

async function test(label, olHtml) {
  const page = `<!doctype html><html><head><title>t</title></head><body><article><h1>T</h1>${olHtml}</article></body></html>`;
  const dom = new JSDOM(page, { url: 'https://x', virtualConsole: new VirtualConsole() });
  const r = await Defuddle(dom, 'https://x', { markdown: true });
  const body = (r.contentMarkdown ?? r.content ?? '');
  console.log(`${label}: giữ = ${body.includes('parse_json_config')}`);
}

// li 1 một mình (cấu trúc thật)
await test('chỉ li1 (thật)', `<ol>${lis[0].outerHTML}</ol>`);
// li1 dựng lại tối thiểu (như probe cũ nhưng bên trong ol)
const mini = `<li xmlns="http://www.w3.org/1999/xhtml"><p><strong>Code Search</strong>: High lexical overlap</p><pre class="x"><code class="y">Query: "parse JSON config"\nCode: def parse_json_config(...) → match\n</code></pre></li>`;
await test('li1 tối thiểu trong ol', `<ol>${mini}</ol>`);
// li1 thật + 4 li đơn giản
await test('li1 thật + 4 li giả', `<ol>${lis[0].outerHTML}<li><p>b2</p></li><li><p>b3</p></li><li><p>b4</p></li><li><p>b5</p></li></ol>`);
