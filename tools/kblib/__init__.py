"""kblib — tầng 1 của lệnh compile (constitution .specify/memory/constitution.md).

Nguồn duy nhất cho hash, doc_id, tách section, phiên bản bronze và đọc/ghi silver.
Chỉ dùng stdlib, không gọi mạng. Hàm ghi file nhận `apply` và mặc định không ghi.
Contract: specs/001-kb-compile/contracts/kblib-api.md
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

__all__ = ["ROOT", "ids", "parse", "gold", "versions", "silver", "state", "fm"]
