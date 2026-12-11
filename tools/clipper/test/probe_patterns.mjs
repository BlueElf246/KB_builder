import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';

const html = readFileSync('C:/Users/DatLM11/AppData/Local/Temp/opencode/deepwiki-rendered.xml.html', 'utf8');
for (const opts of [{ markdown: true }, { markdown: true, removeContentPatterns: false }]) {
  const dom = new JSDOM(html, { url: 'https://deepwiki.com/shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings',
    virtualConsole: new VirtualConsole(), contentType: 'application/xhtml+xml' });
  const r = await Defuddle(dom, 'https://deepwiki.com/x', opts);
  const body = (r.contentMarkdown ?? r.content ?? '');
  console.log(JSON.stringify(opts), '→ parse_json_config:', body.includes('parse_json_config'),
    '| Redis:', body.includes('Redis connection pooling'), '| speed up training:', body.includes('How to speed up training'));
}
