import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';

const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
// tìm ul chứa li có "parse JSON config"
const li = [...doc.querySelectorAll('li')].find(e => e.textContent.includes('parse JSON config'));
const ul = li.closest('ol') || li.closest('ul');
const h = (ul.previousElementSibling && /H[23]/.test(ul.previousElementSibling.tagName))
  ? ul.previousElementSibling.outerHTML : '';
const page = `<!doctype html><html><head><title>t</title></head><body><article>
<h1>Trade-offs</h1>
${h}
${ul.outerHTML}
</article></body></html>`;
const dom = new JSDOM(page, { url: 'https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings', virtualConsole: new VirtualConsole() });
const r = await Defuddle(dom, 'https://deepwiki.com/x', { markdown: true });
const body = (r.contentMarkdown ?? r.content ?? '');
console.log('trang tối thiểu — giữ parse_json_config:', body.includes('parse_json_config'));
console.log('Redis connection pooling:', body.includes('Redis connection pooling'));
console.log('--- body ---');
console.log(body.slice(0, 900));
