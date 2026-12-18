#!/usr/bin/env python3
"""把 problem.json 投影成 page/index.html（数据岛，零外链），并回填 media.page。"""
import json, sys
from pathlib import Path

def main(problem_dir: str) -> int:
    pdir = Path(problem_dir)
    try:
        problem = json.loads((pdir / "problem.json").read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[page] cannot read problem.json: {e}")
        return 1
    tpl_path = Path(__file__).resolve().parents[1] / "template" / "page.html"
    tpl = tpl_path.read_text(encoding="utf-8")
    if "__PROBLEM_DATA__" not in tpl:
        print("[page] template missing __PROBLEM_DATA__")
        return 1
    # `<` 转成 JSON 合法转义，防止题面字段里的 </script> 或 <!-- 提前闭合数据岛标签
    data = json.dumps(problem, ensure_ascii=False).replace("<", "\\u003c")
    out = pdir / "page" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(tpl.replace("__PROBLEM_DATA__", data), encoding="utf-8")
    media = problem.setdefault("media", {})
    if media.get("page") != "page/index.html":
        media["page"] = "page/index.html"
        (pdir / "problem.json").write_text(
            json.dumps(problem, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("[page] media.page backfilled")
    print(f"[page] wrote {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
