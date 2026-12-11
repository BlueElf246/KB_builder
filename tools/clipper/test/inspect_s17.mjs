import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';
const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
const li = [...doc.querySelectorAll('li')].find(e => e.textContent.includes('parse JSON config'));
console.log('li.outerHTML:');
console.log(li ? li.outerHTML.slice(0, 1200) : 'KHÔNG THẤY trong artifact!');
