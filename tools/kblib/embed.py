"""Embedding cục bộ qua fastembed (ONNX, không PyTorch), vector float32 và cosine.

`fastembed` chỉ được import lười bên trong hàm; import module này không kéo nó vào (FR-020, plan).
Mạng chỉ được dùng ở `download_model` (FR-007). Mọi chỗ khác nạp model với `local_files_only=True`.
Contract: specs/002-kb-graph-retrieval/contracts/kblib-api.md (kblib.embed)
"""
from __future__ import annotations

import math
import os
from array import array
from pathlib import Path
from typing import Protocol

DEFAULT_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
UV_RUN = "uv run --no-project --with-requirements tools/requirements-kbgraph.txt"
INSTALL_CMD = f"{UV_RUN} python3 -I tools/kb_graph.py … (fastembed ghim trong tools/requirements-kbgraph.txt)"
DOWNLOAD_CMD = f"{UV_RUN} python3 -I tools/kb_graph.py model --download"


class EmbedderUnavailable(RuntimeError):
    """Thiếu fastembed hoặc chưa tải model; thông báo nêu lệnh cần chạy."""


class Embedder(Protocol):
    name: str
    dim: int

    def embed(self, texts: list[str], kind: str = "passage") -> list[list[float]]: ...


def pack(vec: list[float]) -> bytes:
    return array("f", vec).tobytes()


def unpack(blob: bytes) -> list[float]:
    a = array("f")
    a.frombytes(blob)
    return a.tolist()


def cosine(a: list[float], b: list[float]) -> float:
    dot = na = nb = 0.0
    for x, y in zip(a, b):
        dot += x * y
        na += x * x
        nb += y * y
    return dot / math.sqrt(na * nb) if na > 0 and nb > 0 else 0.0


def cache_dir() -> str:
    """Thư mục lưu model: biến FASTEMBED_CACHE_PATH nếu có, không thì ~/.cache/kbgraph/models.

    Không dùng mặc định của fastembed vì nó nằm trong thư mục tạm của hệ điều hành và có thể bị xoá.
    """
    return os.environ.get("FASTEMBED_CACHE_PATH") or str(Path.home() / ".cache" / "kbgraph" / "models")


def _import_fastembed():
    import fastembed  # noqa: PLC0415 — nạp lười có chủ đích
    return fastembed


def _is_e5(model: str) -> bool:
    return "e5" in model.lower().split("/")[-1]


class FastEmbedEmbedder:
    def __init__(self, model: str, text_embedding, dim: int) -> None:
        self.name = model
        self.dim = dim
        self._te = text_embedding
        self._e5 = _is_e5(model)

    def embed(self, texts: list[str], kind: str = "passage") -> list[list[float]]:
        if kind not in ("passage", "query"):
            raise ValueError(f"kind phải là passage hoặc query: {kind}")
        prefix = f"{kind}: " if self._e5 else ""
        return [list(map(float, v.tolist())) for v in self._te.embed([prefix + t for t in texts])]


def get_embedder(model: str = DEFAULT_MODEL) -> FastEmbedEmbedder:
    """Nạp model đã tải (không bao giờ tải ngầm). Ném EmbedderUnavailable kèm lệnh sửa khi không được."""
    try:
        fe = _import_fastembed()
    except ImportError as ex:
        raise EmbedderUnavailable(f"thiếu thư viện fastembed. Chạy: {INSTALL_CMD}") from ex
    supported = {m["model"].lower(): m for m in fe.TextEmbedding.list_supported_models()}
    if model.lower() not in supported:
        raise EmbedderUnavailable(f"fastembed không hỗ trợ model {model}")
    try:
        te = fe.TextEmbedding(model_name=model, cache_dir=cache_dir(), local_files_only=True)
    except Exception as ex:  # noqa: BLE001 — model hỗ trợ nhưng nạp từ cache lỗi: quy về "chưa tải"
        # fastembed 0.9.1 ném ValueError("Could not load model ... from any source") khi chưa tải (2026-12-08)
        raise EmbedderUnavailable(
            f"model {model} chưa được tải về {cache_dir()} ({type(ex).__name__}). Chạy: {DOWNLOAD_CMD}") from ex
    return FastEmbedEmbedder(model, te, int(supported[model.lower()]["dim"]))


def download_model(model: str = DEFAULT_MODEL) -> int:
    """NGUỒN MẠNG DUY NHẤT của công cụ. Tải model vào cache_dir() và trả số chiều."""
    try:
        fe = _import_fastembed()
    except ImportError as ex:
        raise EmbedderUnavailable(f"thiếu thư viện fastembed. Chạy: {INSTALL_CMD}") from ex
    te = fe.TextEmbedding(model_name=model, cache_dir=cache_dir())
    return len(next(iter(te.embed(["kiểm tra tải model"]))))
