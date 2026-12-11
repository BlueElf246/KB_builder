import { readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { JSDOM } from 'jsdom';

const dir = 'C:/Users/DatLM11/Documents/research_space/bronze/attachments';
const files = readdirSync(dir).filter(f => f.startsWith('FTS5') && f.endsWith('.svg'));
for (const f of files) {
  const text = readFileSync(join(dir, f), 'utf8');
  const win = new JSDOM('').window;
  const doc = new win.DOMParser().parseFromString(text, 'image/svg+xml');
  const err = doc.querySelector('parsererror');
  // các cờ nguy hiểm khác
  const nbsp = text.includes('&nbsp;');
  const br = /<br(?![a-z])/.test(text);
  console.log(`${f}: ${err ? 'XML LỖI — ' + err.textContent.slice(0, 140).replace(/\s+/g, ' ') : 'XML ok'}${nbsp ? ' | có &nbsp;' : ''}${br ? ' | có <br> hở' : ''}`);
}
