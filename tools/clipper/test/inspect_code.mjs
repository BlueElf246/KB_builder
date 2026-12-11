import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';
const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-overview.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
const txt = [...doc.querySelectorAll('li,p,td')].find(e => e.textContent.includes('Default 5'));
console.log('li html:', txt ? txt.outerHTML.slice(0, 300) : 'không thấy');
console.log('số <code>:', doc.querySelectorAll('code').length);
const sample = doc.querySelector('article code, main code, [class*=prose] code');
console.log('code mẫu:', sample ? sample.outerHTML.slice(0, 200) : 'none');
