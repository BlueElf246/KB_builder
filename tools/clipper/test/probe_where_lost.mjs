import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';
import { unfoldTabs, inlineIcons, resolveLazyImages, flattenPrism, inlineCode } from '../lib/extract.mjs';
import { extractDiagrams } from '../lib/svg-diagrams.mjs';

const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
const dom = new JSDOM(html, { url: 'https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings',
  virtualConsole: new VirtualConsole(), contentType: 'application/xhtml+xml' });
const doc = dom.window.document;
const has = () => doc.body.textContent.includes('parse_json_config');
console.log('sau parse:', has());
unfoldTabs(doc); console.log('sau unfoldTabs:', has());
inlineIcons(doc); console.log('sau inlineIcons:', has());
resolveLazyImages(doc); console.log('sau resolveLazyImages:', has());
flattenPrism(doc); console.log('sau flattenPrism:', has());
inlineCode(doc); console.log('sau inlineCode:', has());
const { files } = extractDiagrams(doc); console.log('sau extractDiagrams:', has());
const r = await Defuddle(dom, 'https://deepwiki.com/x', { markdown: true });
const body = (r.contentMarkdown ?? r.content ?? '');
console.log('sau Defuddle (body):', body.includes('parse_json_config'));
