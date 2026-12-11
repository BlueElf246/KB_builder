import { readFileSync } from 'node:fs';
import { JSDOM, VirtualConsole } from 'jsdom';
import { Defuddle } from 'defuddle/node';

const liBody = (variant) => `<!doctype html><html><head><title>t</title></head><body>
<ul>
<li><p><strong>Code Search</strong>: High lexical overlap between queries and code (function names)</p>${variant}</li>
<li><p>Bullet two</p></li>
</ul>
</body></html>`;

const V = {
  'ol + pre>code': '<ol><li><p><strong>Code Search</strong>: High lexical overlap between queries and code (function names)</p><pre class="x"><code class="y">Query: "parse JSON config"\nCode: def parse_json_config(...) → Direct keyword match\n</code></pre></li><li><p>Bullet two</p></li></ol>',
  'ul + pre>code': '<ul><li><p><strong>Code Search</strong>: High lexical overlap between queries and code (function names)</p><pre class="x"><code class="y">Query: "parse JSON config"\nCode: def parse_json_config(...) → Direct keyword match\n</code></pre></li><li><p>Bullet two</p></li></ul>',
};

for (const [name, v] of Object.entries(V)) {
  const dom = new JSDOM(liBody(v), { url: 'https://x', virtualConsole: new VirtualConsole() });
  const r = await Defuddle(dom, 'https://x', { markdown: true });
  const body = (r.contentMarkdown ?? r.content ?? '');
  console.log(`${name}: giữ được = ${body.includes('parse_json_config')}`);
}
