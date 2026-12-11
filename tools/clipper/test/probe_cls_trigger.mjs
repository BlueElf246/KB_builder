import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';

const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
const li = [...doc.querySelectorAll('li')].find(e => e.textContent.includes('parse JSON config'));
let real = li.outerHTML;

async function test(label, liHtml) {
  const page = `<!doctype html><html><head><title>t</title></head><body><article><h1>T</h1><ol>${liHtml}<li><p>b2</p></li></ol></article></body></html>`;
  const dom = new JSDOM(page, { url: 'https://x', virtualConsole: new VirtualConsole() });
  const r = await Defuddle(dom, 'https://x', { markdown: true });
  const body = (r.contentMarkdown ?? r.content ?? '');
  console.log(`${label}: giữ = ${body.includes('parse_json_config')}`);
}

const preCls = 'px-2 py-1.5 has-[code]:rounded-md has-[code]:text-stone-900 [&_code]:block [&_code]:border-none';
const codeCls = 'rounded-sm bg-[#e5e5e5] px-[0.25rem] dark:bg-[#484848]/30';
await test('pre có class Tailwind, code không class', real.replace(/<code class="[^"]*"/, '<code'));
await test('code có class Tailwind, pre không class', real.replace(/<pre class="[^"]*"/, '<pre'));
await test('pre chỉ has-[code]:… (không [&_code])', real.replace(/\[&amp;_code\]:[^\s"]+/g, '').replace(/&amp;_code\]:[^\s"]+/g, ''));
await test('pre chỉ [&_code]:… (không has-[code])', real.replace(/has-\[code\]:[^\s"]+/g, ''));
