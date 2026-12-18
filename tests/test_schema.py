# tests/test_schema.py
import json, sys
from pathlib import Path
import jsonschema

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "core/problem.schema.json").read_text(encoding="utf-8"))

def example(with_expr=True):
    p = {"id": "math-g8-001", "subject": "math", "grade": 8,
         "source": {"type": "textbook", "ref": "人教版八上", "license": "自编"},
         "stem": "y=2x+1，x=1 求 y",
         "answer": {"type": "exact", "value": "3"},
         "steps": [{"why": "代入", "expr": "2*1+1 = 3"}],
         "check": {"engine": "sympy", "status": "auto", "verified": "2026-12-18"}}
    if with_expr:
        p["check"]["expr"] = "2*1+1"
    return p

def test_example_with_expr_valid():
    jsonschema.validate(example(), SCHEMA)

def test_schema_does_not_enforce_expr():
    bad = example(with_expr=False)
    bad["check"].pop("verified", None)
    # schema 层不强制 expr（语义由闸①查），但允许字段存在
    jsonschema.validate(bad, SCHEMA)
