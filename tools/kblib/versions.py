"""Phiên bản bronze (C1, C3). move_superseded là hàm DUY NHẤT được ghi vào bronze/."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from . import fm as _fm
from .ids import doc_id as _doc_id, sha12, source_key


@dataclass
class BronzeFile:
    path: Path              # tuyệt đối
    rel: str                # tương đối root, dạng posix
    meta: dict
    sha1: str
    empty: bool

    @property
    def created(self) -> str:
        return self.meta.get("created", "")

    @property
    def source(self) -> str:
        return self.meta.get("source", "")


@dataclass
class VersionGroup:
    key: str                         # doc_id (đã biết hoặc mới)
    known: bool                      # đã có silver
    members: list[BronzeFile] = field(default_factory=list)
    latest: BronzeFile | None = None
    older: list[BronzeFile] = field(default_factory=list)


@dataclass
class Move:
    src: Path
    dst: Path
    applied: bool


def live_bronze(root: Path, bronze_dir: Path | None = None) -> list[BronzeFile]:
    """Mọi .md trong bronze/ trừ attachments/ và _superseded/."""
    bdir = bronze_dir or (root / "bronze")
    out = []
    for p in sorted(bdir.rglob("*.md")):
        parts = p.relative_to(bdir).parts
        if parts[0] in ("attachments", "_superseded"):
            continue
        raw = p.read_bytes()
        text = raw.decode("utf-8", errors="replace").replace("\r", "")
        meta = {k: _fm.unquote(v) for k, v in _fm.parse(text).items()}
        _, fm_len = _fm.split(text)
        body = "\n".join(text.split("\n")[fm_len:])
        try:
            rel = p.relative_to(root).as_posix()
        except ValueError:
            rel = p.as_posix()
        out.append(BronzeFile(p, rel, meta, sha12(raw), not body.strip()))
    return out


def pick_latest(files: list[BronzeFile]) -> BronzeFile:
    """`created` mới nhất; hoà thì mtime mới nhất (C3)."""
    return max(files, key=lambda f: (f.created, f.path.stat().st_mtime))


def group_versions(files: list[BronzeFile], silver_index: dict[str, dict]) -> list[VersionGroup]:
    """silver_index: doc_id -> {"bronze": rel, "source_url": url, "shas": set(...)}.

    Gán doc_id cho từng file: (1) đường dẫn trùng `bronze:` của silver; (2) sha1 đã biết;
    (3) source_key khớp ĐÚNG MỘT silver; (4) mã ticket khớp doc_id silver; nếu không thì doc_id mới
    (file mới cùng source_key gộp với nhau). Hai doc_id silver khác nhau không bao giờ gộp.
    """
    by_bronze = {v.get("bronze"): k for k, v in silver_index.items()}
    by_src: dict[str, list[str]] = {}
    for k, v in silver_index.items():
        sk = source_key(v.get("source_url", ""))
        if sk:
            by_src.setdefault(sk, []).append(k)
    groups: dict[str, VersionGroup] = {}
    for f in files:
        key, known = None, False
        if f.rel in by_bronze:
            key = by_bronze[f.rel]
        if key is None:
            key = next((k for k, v in silver_index.items() if f.sha1 in v.get("shas", ())), None)
        if key is None:
            hits = by_src.get(source_key(f.source), []) if f.source else []
            if len(hits) == 1:
                key = hits[0]
        if key is None:
            did = _doc_id(f.path, f.meta)
            if did in silver_index:
                key = did
        if key is not None:
            known = True
        else:
            sk = source_key(f.source)
            key = next((g.key for g in groups.values() if not g.known and sk and
                        any(source_key(m.source) == sk for m in g.members)), None) or _doc_id(f.path, f.meta)
        g = groups.setdefault(key, VersionGroup(key, known))
        g.members.append(f)
    for g in groups.values():
        g.latest = pick_latest(g.members)
        g.older = [m for m in g.members if m is not g.latest]
    return list(groups.values())


def superseded_target(root: Path, doc_id: str, path: Path) -> Path:
    d = Path(root) / "bronze" / "_superseded" / doc_id
    dst = d / path.name
    n = 2
    while dst.exists():
        dst = d / f"{path.stem} ({n}){path.suffix}"
        n += 1
    return dst


def move_superseded(root: Path, path: Path, doc_id: str, *, apply: bool = False) -> Move:
    """Chuyển một bản bronze cũ vào bronze/_superseded/<doc_id>/ — chỉ di chuyển, không đọc-ghi nội dung."""
    root, path = Path(root).resolve(), Path(path).resolve()
    bronze = root / "bronze"
    try:
        parts = path.relative_to(bronze).parts
    except ValueError:
        raise ValueError(f"C1: {path} không nằm trong {bronze}")
    if parts[0] in ("attachments", "_superseded"):
        raise ValueError(f"C1: không chuyển file trong bronze/{parts[0]}/")
    if not path.is_file():
        raise FileNotFoundError(path)
    dst = superseded_target(root, doc_id, path)
    if apply:
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.replace(path, dst)
    return Move(path, dst, apply)
