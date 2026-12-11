// Patch defuddle's markdown list rule (runs on `npm install` via postinstall; safe to re-run).
//
// Bug (defuddle 0.19.6, dist/markdown.js): a nested <li> is indented twice — once with an absolute
// '\t'.repeat(level - 1) prefix, and again by every ancestor <li>, which prefixes all its continued
// lines with '\t'. The <ul>/<ol> rule trims the first item's absolute indent, so the 1st nested item
// looks right and the 2nd, 3rd... are one level too deep:
//     - parent              - parent
//     	- a          →       	- a
//     		- b   (wrong)    	- b   (right)
// The ancestor indentation alone is correct at every depth, so drop the absolute prefix.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const file = join(dirname(fileURLToPath(import.meta.url)), 'node_modules', 'defuddle', 'dist', 'markdown.js');
if (!existsSync(file)) { console.log('patch-defuddle: defuddle not installed, skipped'); process.exit(0); }

const FIXES = [
  ["prefix = '\\t'.repeat(indentLevel) + prefix;", 'prefix = prefix; // patched: no absolute indent'],
  ["prefix = '\\t'.repeat(level - 1) + (start ?", 'prefix = /* patched */ (start ?'],
];
let src = readFileSync(file, 'utf8');
let applied = 0, already = 0;
for (const [from, to] of FIXES) {
  if (src.includes(to)) already++;
  else if (src.includes(from)) { src = src.replace(from, to); applied++; }
  else { console.error(`patch-defuddle: pattern not found (defuddle changed?): ${from}`); process.exit(1); }
}
if (applied) writeFileSync(file, src);
console.log(`patch-defuddle: ${applied} applied, ${already} already patched`);
