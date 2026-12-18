# tests/test_answer_gate.py
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "core/gates/check_answer.py"

def run(pdir):
    return subprocess.run([sys.executable, str(GATE), str(pdir)], capture_output=True, text=True)

def write(pdir, check, value="3", steps=None):
    p = {"id": "math-g8-001", "subject": "math", "grade": 8,
         "source": {"type": "original", "ref": "x", "license": "自编"},
         "stem": "s", "answer": {"type": "exact", "value": value},
         "steps": steps or [{"why": "算", "expr": "2*1+1 = 3"}],
         "check": check}
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / "problem.json").write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")

def test_auto_correct_passes(tmp_path):
    write(tmp_path / "a", {"engine": "sympy", "status": "auto", "expr": "2*1+1"})
    assert run(tmp_path / "a").returncode == 0

def test_auto_wrong_expr_fails(tmp_path):
    write(tmp_path / "b", {"engine": "sympy", "status": "auto", "expr": "2*2+1"})
    r = run(tmp_path / "b")
    assert r.returncode == 1 and "!=" in r.stdout

def test_manual_without_verified_fails(tmp_path):
    write(tmp_path / "c", {"engine": "manual", "status": "manual"})
    r = run(tmp_path / "c")
    assert r.returncode == 1 and "verified" in r.stdout

def test_value_missing_from_last_step_fails(tmp_path):
    write(tmp_path / "d", {"engine": "sympy", "status": "auto", "expr": "2*1+1"},
          steps=[{"why": "算", "expr": "中间量 99"}])
    r = run(tmp_path / "d")
    assert r.returncode == 1 and "last step" in r.stdout

def test_null_value_fails_without_traceback(tmp_path):
    write(tmp_path / "e", {"engine": "sympy", "status": "auto", "expr": "2*1+1"}, value=None)
    r = run(tmp_path / "e")
    assert r.returncode == 1 and "[answer]" in r.stdout
    assert "Traceback" not in r.stderr

def write_raw(pdir, payload):
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / "problem.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

def base_payload(**over):
    p = {"id": "math-g8-001", "subject": "math", "grade": 8,
         "source": {"type": "original", "ref": "x", "license": "自编"},
         "stem": "s", "answer": {"type": "exact", "value": "3"},
         "steps": [{"why": "算", "expr": "2*1+1 = 3"}],
         "check": {"engine": "sympy", "status": "auto", "expr": "2*1+1"}}
    p.update(over)
    return p

def test_auto_requires_sympy_engine(tmp_path):
    # F1: status=auto 但 engine=manual 必须拒绝（Global Constraint）
    write(tmp_path / "f", {"engine": "manual", "status": "auto", "expr": "2*1+1"})
    r = run(tmp_path / "f")
    assert r.returncode == 1 and "[answer]" in r.stdout
    assert "engine" in r.stdout

def test_null_answer_fails_without_traceback(tmp_path):
    # F2: answer=null 时不得抛 AttributeError
    write_raw(tmp_path / "g", base_payload(answer=None))
    r = run(tmp_path / "g")
    assert r.returncode == 1 and "[answer]" in r.stdout
    assert "Traceback" not in r.stderr

def test_null_check_fails_without_traceback(tmp_path):
    # F2: check=null 时不得抛 AttributeError
    write_raw(tmp_path / "h", base_payload(check=None))
    r = run(tmp_path / "h")
    assert r.returncode == 1 and "[answer]" in r.stdout
    assert "Traceback" not in r.stderr

def test_non_dict_last_step_fails_without_traceback(tmp_path):
    # F2: steps[-1] 非 dict 时不得抛 TypeError
    write_raw(tmp_path / "i", base_payload(steps=[{"why": "算", "expr": "x"}, "junk"]))
    r = run(tmp_path / "i")
    assert r.returncode == 1 and "[answer]" in r.stdout
    assert "Traceback" not in r.stderr
