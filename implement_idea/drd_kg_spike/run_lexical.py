"""Build the lexical graph of one DRD into FalkorDB (prj10's iqp_falkordb) and report it.

Run in WSL with the prj10 venv (has falkordb, anthropic, markdown-table-extractor):
  cd /mnt/c/Users/DatLM11/Documents/research_space/implement_idea/drd_kg_spike
  ~/knowledge_graph/v10/new_project/.venv/bin/python run_lexical.py data/GORIC-2641_DRD_341382952.md \
      --doc-id GORIC-3378 --graph lexical_GORIC-3378
Options: --no-llm reuses runs/lexical/<doc-id>/llm_raw.txt; --model picks the Claude model.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

import lexical_graph as lg

ENV = Path.home() / "knowledge_graph/v10/new_project/.env"


def api_key() -> str:
    if os.environ.get("ANTHROPIC_API_KEY"):
        return os.environ["ANTHROPIC_API_KEY"]
    for line in ENV.read_text().splitlines():
        if line.startswith("ANTHROPIC_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"')
    sys.exit("ANTHROPIC_API_KEY not found")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--doc-id")
    ap.add_argument("--graph")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--no-llm", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="only write the link prompt")
    ap.add_argument("--port", type=int, default=6379)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    lex = lg.build(a.path, a.doc_id)
    out = Path("runs/lexical") / lex.doc_id
    out.mkdir(parents=True, exist_ok=True)

    raw_path = out / "llm_raw.txt"
    if a.dry_run:   # no API key: answer prompt.txt in the Claude app, save as llm_raw.txt, rerun with --no-llm
        (out / "prompt.txt").write_text(lg.link_prompt(lex), encoding="utf-8")
        print(f"prompt written to {out / 'prompt.txt'}; save the JSON answer to {raw_path}")
        return
    if a.no_llm and raw_path.exists():
        model, raw = "(cached)", raw_path.read_text(encoding="utf-8")
    else:
        model, raw = lg.ask_llm(lex, a.model, api_key())
        raw_path.write_text(raw, encoding="utf-8")
    desc, links, rejected = lg.parse_output(lex, raw)
    (out / "section_descriptions.json").write_text(json.dumps(desc, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "links.json").write_text(json.dumps(links, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "links_rejected.json").write_text(json.dumps(rejected, ensure_ascii=False, indent=2), encoding="utf-8")

    stats = lg.write_graph(lex, links, a.graph or f"lexical_{lex.doc_id}", port=a.port, descriptions=desc)

    # ---- report
    secs = {s.sid: s for s in lex.doc.sections}
    rep = [f"# Lexical graph — {lex.doc.title}", "",
           f"- graph: `{a.graph or 'lexical_' + lex.doc_id}` (FalkorDB localhost:{a.port}), link model: {model}",
           f"- blocks: {dict(Counter(b.kind for b in lex.blocks))}, "
           f"table rows: {sum(len(b.rows) for b in lex.blocks if b.kind == 'table')}",
           f"- nodes: {stats['nodes']}", f"- relationships: {stats['relationships']}", "",
           "## Sections and their blocks", ""]
    for s in lex.doc.sections:
        if not s.title:
            continue
        rep.append(f"{'  ' * (s.level - 1)}- **[{s.sid}] {s.title}**")
        rep.append(f"{'  ' * s.level}- _{desc.get(s.sid, '(no description)')}_")
        for b in lex.blocks:
            if b.section.sid == s.sid:
                if b.kind == "table":
                    d = f"Table {len(b.rows)} rows × {b.header}"
                elif b.kind == "code":
                    d = f"Code ({b.subkind}) {b.end_line - b.line + 1} lines"
                else:
                    d = f"Prose: {b.text.splitlines()[0][:70]}"
                rep.append(f"{'  ' * s.level}- `{b.bid.split('::')[-1]}` L{b.line}-{b.end_line} {d}")
    missing = [s.sid for s in lex.doc.sections if s.title and s.sid not in desc]
    if missing:
        rep += ["", f"Sections without description: {missing}"]
    rep += ["", f"## LLM section links ({len(links)} kept, {len(rejected)} rejected)", "",
            "| source | relation | target | conf | evidence |", "| --- | --- | --- | --- | --- |"]
    for l in links:
        rep.append(f"| {secs[l['source']].title} | {l['relation']} | {secs[l['target']].title} | "
                   f"{l.get('confidence', '')} | {l.get('evidence', '').replace('|', '/')} |")
    if rejected:
        rep += ["", "### Rejected", ""] + [f"- {r.get('source')}→{r.get('target')} {r.get('relation')}: "
                                          f"{r['reason']}" for r in rejected]
    (out / "summary.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
