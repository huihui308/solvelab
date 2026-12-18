#!/usr/bin/env python3
"""闸②：problem.json 过 JSON Schema，且 media 引用路径真实存在。"""
import json, sys
from pathlib import Path

def main(problem_dir: str) -> int:
    pdir = Path(problem_dir)
    try:
        problem = json.loads((pdir / "problem.json").read_text(encoding="utf-8"))
    except Exception as e:
        print(f"[schema] cannot read problem.json: {e}")
        return 1
    errors = []
    try:
        import jsonschema
        schema = json.loads((Path(__file__).resolve().parents[1] / "problem.schema.json").read_text(encoding="utf-8"))
        jsonschema.validate(problem, schema)
    except ImportError:
        errors.append("jsonschema missing: pip install -r requirements-dev.txt")
    except Exception as e:
        errors.append(str(e))
    media = problem.get("media")
    if isinstance(media, dict):
        for key, rel in media.items():
            if isinstance(rel, str) and rel and not (pdir / rel).exists():
                errors.append(f"media.{key} missing file: {rel}")
    for e in errors:
        print(f"[schema] {e}")
    print("[schema] OK" if not errors else f"[schema] FAIL ({len(errors)})")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
