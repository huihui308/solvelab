#!/usr/bin/env python3
"""闸①：auto 用 sympy 复跑 expr==value 且 value 出现在末步骤；manual 要求 verified 日期。"""
import json, sys
from pathlib import Path

def main(problem_dir: str) -> int:
    pdir = Path(problem_dir)
    try:
        p = json.loads((pdir / "problem.json").read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[answer] cannot read problem.json: {e}")
        return 1
    check, answer, steps = p.get("check", {}), p.get("answer", {}), p.get("steps") or []
    errors = []
    if not isinstance(check, dict):
        errors.append("check must be an object")
        check = {}
    if not isinstance(answer, dict):
        errors.append("answer must be an object")
        answer = {}
    if not isinstance(steps, list):
        errors.append("steps must be a list")
        steps = []
    if check.get("status") == "manual":
        if not check.get("verified"):
            errors.append("manual check requires verified date")
    else:
        if check.get("engine") != "sympy":
            errors.append("auto check requires engine=sympy")
        expr, value = check.get("expr"), answer.get("value")
        if not expr:
            errors.append("auto check requires check.expr")
        else:
            try:
                from sympy import sympify
                if sympify(expr) != sympify(value):
                    errors.append(f"expr {expr!r} != value {value!r}")
            except Exception as e:
                errors.append(f"expr not parseable: {e}")
        if not isinstance(value, str):
            errors.append("answer.value must be a string")
        elif not steps:
            errors.append("answer value not found in last step expr")
        elif not isinstance(steps[-1], dict):
            errors.append("last step must be an object")
        elif value not in steps[-1].get("expr", ""):
            errors.append("answer value not found in last step expr")
    for e in errors:
        print(f"[answer] {e}")
    print("[answer] OK" if not errors else f"[answer] FAIL ({len(errors)})")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
