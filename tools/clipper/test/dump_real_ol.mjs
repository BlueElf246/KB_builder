import { readFileSync } from 'node:fs';
import { JSDOM } from 'jsdom';
const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const doc = new JSDOM(html, { contentType: 'application/xhtml+xml' }).window.document;
const li = [...doc.querySelectorAll('li')].find(e => e.textContent.includes('parse JSON config'));
const ol = li.closest('ol') || li.closest('ul');
// rút gọn: mỗi li in 160 ký tự đầu
for (const l of ol.children) {
  console.log('LI:', l.outerHTML.replace(/\s+/g, ' ').slice(0, 260));
}
