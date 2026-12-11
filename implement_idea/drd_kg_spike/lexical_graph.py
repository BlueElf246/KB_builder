"""Lexical graph for a DRD, following the Neo4j "Practical GraphRAG" pattern:
document structure first (Document -> Section -> Block), entity/domain graph later.

What is new compared with prj10 (v10/new_project/app/services/ingestion/lexical_graph.py):
  * sections come from doctree (every heading level, with a parent chain), not only h2;
  * each section gets typed content nodes (block typing by doctree, the chunker's parser):
        (:Block:Prose)  -- paragraphs / list lines / quotes
        (:Block:Code)   -- fenced code, with subkind (sql, ddl, mermaid, text ...)
        (:Block:Table)  -- tables; rows parsed by markdown-table-extractor -> (:TableRow)
  * sections are linked to each other by an LLM (e.g. "3. Data Transforming" TRANSFORMS the tables
    declared in "2.1 Overview"), each link carrying an evidence quote checked against the source text.

Graph schema
  (:Document)-[:HAS_SECTION]->(:Section)            top-level sections
  (:Section)-[:CHILD_OF]->(:Section)                 heading hierarchy
  (:Section)-[:NEXT_SECTION]->(:Section)             document order
  (:Block)-[:IN_SECTION]->(:Section)                 typed content
  (:Section)-[:FIRST_BLOCK]->(:Block), (:Block)-[:NEXT_BLOCK]->(:Block)
  (:TableRow)-[:ROW_OF]->(:Block:Table)
  (:Section)-[:<RELATION> {llm:true, description, evidence, block_id, confidence}]->(:Section)
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

import doctree as dt

LINK_RELATIONS = {
    "TRANSFORMS": "source describes the transformation / ETL steps that build a table declared or modelled in target",
    "DEFINES_SCHEMA_OF": "source gives the column schema / grain / PK of a table that target lists or introduces",
    "APPLIES_RULE": "source uses a business rule (formula, filter, calendar, percentile ...) that target defines",
    "DETAILS": "source is a detailed explanation / special case of a step or rule only mentioned briefly in target",
    "VERIFIES": "source reports checks or results that validate the logic of target",
    "CONSUMES": "source reads data produced by the step / table described in target (target's output is source's input)",
    "SCHEDULES": "source sets the run order / schedule / dependency of jobs or tables described in target",
    "RECORDS_CHANGE_OF": "source (changelog / history) records a change made to the content of target",
}


# ---------------------------------------------------------------- build in memory
@dataclass
class LexBlock:
    bid: str
    kind: str                 # prose | quote | code | table
    section: dt.Section
    line: int
    end_line: int
    text: str                 # raw markdown of the block
    subkind: str = ""
    header: list = field(default_factory=list)
    rows: list = field(default_factory=list)          # list[dict column -> value]
    caption: str = ""


@dataclass
class Lexical:
    doc: dt.Doc
    doc_id: str
    blocks: list
    lines: list


def _clean(s: str) -> str:
    return dt.clean_cell(str(s)) if s is not None else ""


def _extract_tables(md_text: str) -> dict[int, object]:
    """markdown-table-extractor over the whole file; keyed by 1-based start line."""
    from markdown_table_extractor import TableMergeStrategy, extract_markdown_tables

    res = extract_markdown_tables(md_text, merge_strategy=TableMergeStrategy.NONE)
    return {t.start_line + 1: t for t in res.tables}


def build(path: str, doc_id: str | None = None) -> Lexical:
    with open(path, encoding="utf-8") as fh:
        md = fh.read()
    lines = md.splitlines()
    doc = dt.parse(md, path)
    doc_id = doc_id or doc.meta.get("cr_key") or doc.meta.get("page_id") or "doc"
    tables = _extract_tables(md)

    # end line of each block = line before the next block / heading
    heading_lines = [i + 1 for i, l in enumerate(lines) if dt.HEADING_RE.match(l)]
    starts = sorted({b.line for b in doc.blocks} | set(heading_lines) | {len(lines) + 1})

    blocks: list[LexBlock] = []
    doc.blocks = [b for b in doc.blocks if b.kind not in ("prose", "quote") or b.text.strip() not in ("---", "***")]
    for i, b in enumerate(doc.blocks):
        nxt = next(s for s in starts if s > b.line)
        end = nxt - 1
        while end > b.line and not lines[end - 1].strip():
            end -= 1
        raw = "\n".join(lines[b.line - 1:end])
        lb = LexBlock(f"{doc_id}::b{i}", b.kind, b.section, b.line, end, raw, b.subkind)
        if b.kind == "table":
            t = tables.get(b.line)
            if t is not None:
                df = t.dataframe
                lb.header = [_clean(c) for c in df.columns]
                lb.rows = [{_clean(k): _clean(v) for k, v in r.items()} for r in df.to_dict("records")]
                lb.caption = t.caption or ""
            else:   # library missed it -> fall back to doctree's own parse
                lb.header = b.header
                lb.rows = [dict(zip(b.header, r)) for r in b.rows]
        blocks.append(lb)

    return Lexical(doc, doc_id, blocks, lines)


# ---------------------------------------------------------------- LLM section links
def _in_subtree(b: LexBlock, s: dt.Section) -> bool:
    return b.section.path[:len(s.path)] == s.path


def _section_text(lex: Lexical, s: dt.Section) -> str:
    """Own blocks + descendants' blocks (a parent like '3. Data Transforming' has no block of its own)."""
    return "\n\n".join(b.text for b in lex.blocks if _in_subtree(b, s))


def render_for_llm(lex: Lexical) -> str:
    out = []
    for s in lex.doc.sections:
        if not s.title:
            continue
        out.append(f"<section id=\"{s.sid}\" level=\"{s.level}\" path=\"{s.label()}\">")
        for b in lex.blocks:
            if b.section.sid == s.sid:
                tag = b.kind + (f":{b.subkind}" if b.subkind else "")
                out.append(f"<block id=\"{b.bid.split('::')[-1]}\" kind=\"{tag}\">\n{b.text}\n</block>")
        out.append("</section>")
    return "\n".join(out)


LINK_PROMPT = """You are building the lexical graph of a Data Requirement Document (DRD).
The document is given below as <section> elements with ids. You have two tasks.

TASK 1 — describe every section.
For EVERY section id write "description": 1-2 sentences in Vietnamese saying what the section contains and what
it is for, based ONLY on the data inside that section (its blocks, plus its sub-sections when it has no block of
its own). Name the concrete things it holds: table names, CTE names, rules, numbers, decisions. Do not repeat the
heading; do not invent facts that are not in the section.

TASK 2 — link sections.
Find links BETWEEN sections where one section's
content depends on, builds on, or refers to the content of another section — the kind of link a data engineer
needs to follow when implementing the pipeline. Example: "3. Data Transforming" TRANSFORMS the tables declared
in "2.1 Overview"; "3.1.1 Rule PO mở lại" DETAILS a CTE step of "3.1".

Allowed relations (source -> target):
{relations}

Rules:
- Do NOT output parent/child heading links (the hierarchy is already in the graph) unless the child
  genuinely references content of a different branch.
- Link the most specific section that holds the content (e.g. 2.2, not 2 when the schema is in 2.2).
- "evidence" MUST be a short verbatim quote (5-25 words) copied from the SOURCE section (or one of its
  sub-sections) that shows the link.
- "block" is the id of the source block that contains the evidence (e.g. "b12").
- confidence: high | medium | low. Prefer fewer, correct links over many weak ones.

Return ONLY one JSON object, no prose:
{{"sections": [{{"id": "s1", "description": "..."}}],
  "links": [{{"source": "s7", "target": "s3", "relation": "TRANSFORMS", "description": "one sentence in Vietnamese",
             "evidence": "...", "block": "b12", "confidence": "high"}}]}}

<document title="{title}">
{doc}
</document>"""


def _norm(s: str) -> str:
    s = dt.unescape_md(s).replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def link_prompt(lex: Lexical) -> str:
    return LINK_PROMPT.format(
        relations="\n".join(f"- {k}: {v}" for k, v in LINK_RELATIONS.items()),
        title=lex.doc.title, doc=render_for_llm(lex))


def ask_llm(lex: Lexical, model: str, api_key: str) -> tuple[str, str]:
    import anthropic

    client = anthropic.Anthropic(api_key=api_key)
    prompt = link_prompt(lex)
    models = [model] + [m for m in ("claude-sonnet-4-5", "claude-haiku-4-5-20251001") if m != model]
    last = None
    for m in models:
        try:
            msg = client.messages.create(model=m, max_tokens=8000, temperature=0,
                                         messages=[{"role": "user", "content": prompt}])
            return m, "".join(p.text for p in msg.content if p.type == "text")
        except anthropic.NotFoundError as e:       # model not available on this key -> next
            last = e
    raise last


def parse_output(lex: Lexical, raw: str) -> tuple[dict, list, list]:
    """LLM answer -> (section descriptions {sid: text}, kept links, rejected links).
    Accepts the {"sections", "links"} object, or a bare link array (older answers)."""
    m = re.search(r"[\[{].*[\]}]", raw, re.S)
    data = json.loads(m.group(0)) if m else []
    if isinstance(data, list):
        data = {"links": data}
    secs = {s.sid for s in lex.doc.sections if s.title}
    desc = {d["id"]: d["description"].strip() for d in data.get("sections", [])
            if d.get("id") in secs and (d.get("description") or "").strip()}
    links, rejected = parse_links(lex, data.get("links", []))
    return desc, links, rejected


def parse_links(lex: Lexical, items: list) -> tuple[list, list]:
    secs = {s.sid: s for s in lex.doc.sections if s.title}
    kept, rejected = [], []
    seen = set()
    for it in items:
        src, tgt, rel = it.get("source"), it.get("target"), (it.get("relation") or "").upper()
        why = None
        if src not in secs or tgt not in secs:
            why = "unknown section id"
        elif src == tgt:
            why = "self link"
        elif rel not in LINK_RELATIONS:
            why = f"relation {rel} not allowed"
        elif (src, tgt, rel) in seen:
            why = "duplicate"
        else:
            ev = _norm(it.get("evidence", ""))
            if not ev or ev not in _norm(_section_text(lex, secs[src])):
                why = "evidence not found in source section"
        if why:
            rejected.append({**it, "reason": why})
            continue
        seen.add((src, tgt, rel))
        bid = it.get("block") or ""
        full = f"{lex.doc_id}::{bid}"
        ev = _norm(it["evidence"])
        blk = next((b for b in lex.blocks if b.bid == full and ev in _norm(b.text)), None) or \
            next((b for b in lex.blocks if _in_subtree(b, secs[src]) and ev in _norm(b.text)), None)
        kept.append({**it, "relation": rel, "block_id": blk.bid if blk else ""})
    return kept, rejected


# ---------------------------------------------------------------- write to FalkorDB
def write_graph(lex: Lexical, links: list, graph_name: str, host="localhost", port=6379,
                descriptions: dict | None = None) -> dict:
    from falkordb import FalkorDB

    g = FalkorDB(host=host, port=port).select_graph(graph_name)
    try:
        g.delete()
    except Exception:
        pass
    g = FalkorDB(host=host, port=port).select_graph(graph_name)
    d, meta = lex.doc, lex.doc.meta
    g.query("CREATE (:Document {id:$id, title:$t, page_id:$p, url:$u, version:$v, path:$path})",
            {"id": lex.doc_id, "t": d.title, "p": meta.get("page_id", ""), "u": meta.get("confluence_url", ""),
             "v": meta.get("version", ""), "path": d.path})

    secs = [s for s in d.sections if s.title]
    parent_of = {}
    stack = []
    for s in secs:
        while stack and stack[-1].level >= s.level:
            stack.pop()
        parent_of[s.sid] = stack[-1].sid if stack else None
        stack.append(s)
    num = lambda t: (re.match(r"^(\d+(?:\.\d+)*)\.?\s", t) or [None, ""])[1]
    g.query("""UNWIND $rows AS r CREATE (:Section {id:r.id, sid:r.sid, title:r.title, number:r.num,
               level:r.level, path:r.path, ord:r.ord, doc_id:$doc, description:r.desc})""",
            {"doc": lex.doc_id, "rows": [{"id": f"{lex.doc_id}::{s.sid}", "sid": s.sid, "title": s.title,
                                          "num": num(s.title), "level": s.level, "path": s.label(), "ord": i,
                                          "desc": (descriptions or {}).get(s.sid, "")}
                                         for i, s in enumerate(secs)]})
    g.query("CREATE INDEX FOR (s:Section) ON (s.id)")
    g.query("CREATE INDEX FOR (b:Block) ON (b.id)")
    pid = lambda sid: f"{lex.doc_id}::{sid}"
    g.query("""UNWIND $rows AS r MATCH (d:Document {id:$doc}), (s:Section {id:r}) CREATE (d)-[:HAS_SECTION]->(s)""",
            {"doc": lex.doc_id, "rows": [pid(s.sid) for s in secs if parent_of[s.sid] is None]})
    g.query("""UNWIND $rows AS r MATCH (c:Section {id:r.c}), (p:Section {id:r.p}) CREATE (c)-[:CHILD_OF]->(p)""",
            {"rows": [{"c": pid(s.sid), "p": pid(parent_of[s.sid])} for s in secs if parent_of[s.sid]]})
    g.query("""UNWIND $rows AS r MATCH (a:Section {id:r.a}), (b:Section {id:r.b}) CREATE (a)-[:NEXT_SECTION]->(b)""",
            {"rows": [{"a": pid(a.sid), "b": pid(b.sid)} for a, b in zip(secs, secs[1:])]})

    # blocks -- one label per kind
    label = {"prose": "Prose", "quote": "Prose", "code": "Code", "table": "Table"}
    for kind, lab in (("prose", "Prose"), ("code", "Code"), ("table", "Table")):
        rows = [{"id": b.bid, "sec": pid(b.section.sid), "line": b.line, "end": b.end_line, "text": b.text,
                 "sub": b.subkind or ("quote" if b.kind == "quote" else ""), "header": b.header,
                 "n": len(b.rows), "cap": b.caption}
                for b in lex.blocks if label[b.kind] == lab]
        if rows:
            g.query(f"""UNWIND $rows AS r MATCH (s:Section {{id:r.sec}})
                        CREATE (b:Block:{lab} {{id:r.id, kind:'{kind}', subkind:r.sub, line_from:r.line,
                                line_to:r.end, text:r.text, header:r.header, n_rows:r.n, caption:r.cap}})
                        CREATE (b)-[:IN_SECTION]->(s)""", {"rows": rows})
    by_sec: dict = {}
    for b in lex.blocks:
        by_sec.setdefault(b.section.sid, []).append(b)
    g.query("""UNWIND $rows AS r MATCH (s:Section {id:r.s}), (b:Block {id:r.b}) CREATE (s)-[:FIRST_BLOCK]->(b)""",
            {"rows": [{"s": pid(sid), "b": bs[0].bid} for sid, bs in by_sec.items() if sid != "s0"]})
    g.query("""UNWIND $rows AS r MATCH (a:Block {id:r.a}), (b:Block {id:r.b}) CREATE (a)-[:NEXT_BLOCK]->(b)""",
            {"rows": [{"a": a.bid, "b": b.bid} for a, b in zip(lex.blocks, lex.blocks[1:])]})

    # table rows (markdown-table-extractor)
    trows = []
    for b in lex.blocks:
        if b.kind == "table":
            for i, r in enumerate(b.rows):
                trows.append({"id": f"{b.bid}::r{i}", "t": b.bid, "i": i, "cells": json.dumps(r, ensure_ascii=False),
                              "text": " | ".join(f"{k}: {v}" for k, v in r.items() if v and k != "#")})
    if trows:
        g.query("""UNWIND $rows AS r MATCH (t:Table {id:r.t})
                   CREATE (:TableRow {id:r.id, idx:r.i, cells:r.cells, text:r.text})-[:ROW_OF]->(t)""",
                {"rows": trows})

    # LLM section links
    for rel in LINK_RELATIONS:
        rows = [{"a": pid(l["source"]), "b": pid(l["target"]), "desc": l.get("description", ""),
                 "ev": l.get("evidence", ""), "blk": l.get("block_id", ""), "conf": l.get("confidence", "")}
                for l in links if l["relation"] == rel]
        if rows:
            g.query(f"""UNWIND $rows AS r MATCH (a:Section {{id:r.a}}), (b:Section {{id:r.b}})
                        CREATE (a)-[:{rel} {{llm:true, description:r.desc, evidence:r.ev, block_id:r.blk,
                                             confidence:r.conf}}]->(b)""", {"rows": rows})

    counts = g.query("MATCH (n) UNWIND labels(n) AS l RETURN l, count(*) ORDER BY l").result_set
    rels = g.query("MATCH ()-[r]->() RETURN type(r), count(*) ORDER BY type(r)").result_set
    return {"nodes": dict(counts), "relationships": dict(rels)}
