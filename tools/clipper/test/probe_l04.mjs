import { readFileSync } from 'node:fs';
import { extract } from '../lib/extract.mjs';
import { lintText } from '../lib/rules.mjs';
const html = readFileSync('test/fixtures/file-arrival-nested-list.html', 'utf8');
const url = 'https://docs.databricks.com/aws/en/jobs/jobs-file-arrival-trigger';
const { body } = await extract(html, url);
const errs = lintText(body).filter(v => v.level === 'error');
console.log(errs.map(v => `${v.rule} L${v.line}: ${v.msg}`).join('\n'));
const lines = body.split('\n');
for (const e of errs.slice(0, 2)) {
  console.log('--- quanh dòng', e.line, '---');
  console.log(lines.slice(Math.max(0, e.line - 4), e.line + 3).map((l, i) => (e.line - 3 + i) + ': ' + l.slice(0, 100)).join('\n'));
}
