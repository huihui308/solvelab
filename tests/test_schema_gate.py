# tests/test_schema_gate.py
import json, subprocess, sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "core/gates/check_schema.py"

def run(pdir):
    return subprocess.run([sys.executable, str(GATE), str(pdir)], capture_output=True, text=True)

def write_problem(pdir, media=None, **over):
    p = {"id": "math-g8-001", "subject": "math", "grade": 8,
         "source": {"type": "textbook", "ref": "x", "license": "自编"},
         "stem": "s", "answer": {"type": "exact", "value": "3"},
         "check": {"engine": "sympy", "status": "auto", "verified": "2026-12-18"}}
    p.update(over)
    if media is not None:
        p["media"] = media
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / "problem.json").write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")

def test_valid_problem_passes(tmp_path):
    write_problem(tmp_path / "ok")
    r = run(tmp_path / "ok")
    assert r.returncode == 0, r.stdout

def test_missing_media_file_fails(tmp_path):
    write_problem(tmp_path / "bad", media={"page": "page/index.html"})
    r = run(tmp_path / "bad")
    assert r.returncode == 1
    assert "missing file" in r.stdout

def test_broken_json_fails(tmp_path):
    d = tmp_path / "broken"; d.mkdir()
    (d / "problem.json").write_text("{nope", encoding="utf-8")
    r = run(d)
    assert r.returncode == 1

def test_missing_required_field_fails(tmp_path):
    write_problem(tmp_path / "nosrc")
    p = json.loads((tmp_path / "nosrc" / "problem.json").read_text(encoding="utf-8"))
    p.pop("source")
    (tmp_path / "nosrc" / "problem.json").write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")
    r = run(tmp_path / "nosrc")
    assert r.returncode == 1
    assert "[schema]" in r.stdout
