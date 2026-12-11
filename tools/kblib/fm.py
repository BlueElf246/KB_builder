"""Front matter phẳng `key: value` (không cần yaml)."""
from __future__ import annotations

import re


def split(text: str) -> tuple[list[str], int]:
    """Trả (các dòng front matter, số dòng front matter kể cả hai dòng ---). Không có thì ([], 0)."""
    lines = text.replace("\r", "").split("\n")
    if not lines or lines[0].strip() != "---":
        return [], 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], i + 1
    return [], 0


def parse(text: str) -> dict[str, str]:
    """Cặp key -> value thô (giá trị nhiều dòng nối bằng \\n)."""
    body, _ = split(text)
    out: dict[str, str] = {}
    key = None
    for line in body:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            out[key] = m.group(2).strip()
        elif key and line.startswith((" ", "\t", "-")):
            out[key] = (out[key] + "\n" + line).strip()
    return out


def unquote(v: str) -> str:
    v = (v or "").strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v
