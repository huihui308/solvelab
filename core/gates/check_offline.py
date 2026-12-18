#!/usr/bin/env python3
"""闸④a：产物零外链。用法: check_offline.py <file...>（http://www.w3.org/ 命名空间豁免）"""
import re, sys
from pathlib import Path

ALLOW = ("http://www.w3.org/",)

def main(paths) -> int:
    errors = []
    for raw in paths:
        text = Path(raw).read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"https?://[^\s\"'<>)]+", text, re.I):
            url = m.group(0)
            if not any(url.lower().startswith(a) for a in ALLOW):
                errors.append(f"{raw}: external URL {url}")
    for e in errors:
        print(f"[offline] {e}")
    print("[offline] OK" if not errors else f"[offline] FAIL ({len(errors)})")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
