"""Tiện ích dùng chung cho test (stdlib unittest)."""
from __future__ import annotations

import hashlib
import shutil
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
VAULT = TOOLS.parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))


def fixture(*parts: str) -> Path:
    return FIXTURES.joinpath(*parts)


class TempVault:
    """Vault tạm có bronze/ silver/ gold/; copy fixture vào bằng .copy(src, dest_rel)."""

    def __enter__(self) -> "TempVault":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        for d in ("bronze", "silver", "gold"):
            (self.root / d).mkdir()
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def copy(self, src: Path, dest_rel: str) -> Path:
        dest = self.root / dest_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dest, dirs_exist_ok=True)
        else:
            shutil.copy2(src, dest)
        return dest

    def write(self, rel: str, text: str) -> Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
        return p


class FakeEmbedder:
    """Embedder giả cho test: vector túi-từ băm theo token đã chuẩn hoá, độ dài 1, tất định, không cần model.

    Hai văn bản chung token có cosine cao hơn hai văn bản không chung (dim đủ lớn để ít va chạm).
    Đếm `calls` (số lần gọi embed) và `texts` (số văn bản đã nhúng) để kiểm FR-021.
    """

    name = "fake"
    dim = 64

    def __init__(self) -> None:
        self.calls = 0
        self.texts = 0

    def embed(self, texts, kind: str = "passage"):
        self.calls += 1
        self.texts += len(texts)
        return [self._vec(t) for t in texts]

    def _vec(self, text: str):
        from kblib import textindex
        v = [0.0] * self.dim
        for tok in textindex.tokens(text):
            v[int(hashlib.sha1(tok.encode("utf-8")).hexdigest(), 16) % self.dim] += 1.0
        n = sum(x * x for x in v) ** 0.5 or 1.0
        return [x / n for x in v]


def tree_sha(root: Path) -> dict[str, str]:
    """sha1 mọi file dưới root (đường dẫn tương đối -> sha1) — kiểm C1 / FR-014."""
    out = {}
    for p in sorted(Path(root).rglob("*")):
        if p.is_file():
            out[p.relative_to(root).as_posix()] = hashlib.sha1(p.read_bytes()).hexdigest()
    return out
