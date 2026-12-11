"""PostToolUse hook (constitution tầng 2, plan bước 7): sau Edit/Write một file .md trong silver/ hoặc gold/,
chạy kb_audit --changed <file> --baseline tools/kb_baseline.json. CHỈ BÁO: vi phạm mới được đưa vào ngữ cảnh
của agent (additionalContext), không chặn thao tác. Lỗi của chính hook thì im lặng (không làm hỏng phiên).
"""
import json
import os
import subprocess
import sys
from pathlib import Path


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    fp = (data.get("tool_input") or {}).get("file_path") or ""
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".").resolve()
    try:
        rel = Path(fp).resolve().relative_to(root)
    except Exception:
        return 0
    if rel.suffix != ".md" or rel.parts[0] not in ("silver", "gold"):
        return 0
    try:
        r = subprocess.run([sys.executable, "-I", str(root / "tools" / "kb_audit.py"), "--changed", str(root / rel),
                            "--baseline", str(root / "tools" / "kb_baseline.json")],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25, cwd=root)
    except Exception:
        return 0
    if r.returncode != 1:
        return 0
    lines = [l for l in r.stdout.splitlines() if l.startswith("- **C")]
    msg = (f"kb_audit (constitution tầng 2) báo {len(lines)} vi phạm mới trong {rel.as_posix()} — sửa trước khi "
           "tiếp tục:\n" + "\n".join(lines[:20]))
    # ensure_ascii=True: stdout Windows là cp1252, JSON \u-escape vẫn đúng tiếng Việt khi Claude Code đọc
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
