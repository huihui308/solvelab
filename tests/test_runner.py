# tests/test_runner.py
import json, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "core/gates/check.sh"

def make_problem(pdir, value="3"):
    p = {"id": "math-g8-001", "subject": "math", "grade": 8,
         "source": {"type": "original", "ref": "x", "license": "自编"},
         "stem": "s", "answer": {"type": "exact", "value": value},
         "steps": [{"why": "算", "expr": "2*1+1 = 3"}],
         "check": {"engine": "sympy", "status": "auto", "expr": "2*1+1"}}
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / "problem.json").write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8")

def test_runner_passes_without_page(tmp_path):
    d = tmp_path / "p"; make_problem(d)
    r = subprocess.run(["bash", str(RUNNER), str(d)], capture_output=True, text=True,
                       env={**os.environ, "PYTHON": sys.executable})
    assert r.returncode == 0, r.stdout + r.stderr
    assert "gates OK" in r.stdout

def test_runner_fails_on_bad_answer(tmp_path):
    d = tmp_path / "p"; make_problem(d, value="99")
    r = subprocess.run(["bash", str(RUNNER), str(d)], capture_output=True, text=True,
                       env={**os.environ, "PYTHON": sys.executable})
    assert r.returncode == 1
    assert "gates FAIL" in r.stdout

def run_runner(d):
    return subprocess.run(["bash", str(RUNNER), str(d)], capture_output=True, text=True,
                          env={**os.environ, "PYTHON": sys.executable})

def test_runner_fails_on_external_url_in_page(tmp_path):
    # F5: page 存在时 ④ 闸必须接入 —— 外链要 FAIL，否则零外链保证静默消失
    d = tmp_path / "p"; make_problem(d)
    page = d / "page"; page.mkdir()
    (page / "index.html").write_text(
        '<script src="https://cdn.example.com/x.js"></script>', encoding="utf-8")
    r = run_runner(d)
    assert r.returncode == 1
    assert "gates FAIL" in r.stdout
    assert "[offline]" in r.stdout

def test_runner_passes_with_clean_page(tmp_path):
    d = tmp_path / "p"; make_problem(d)
    page = d / "page"; page.mkdir()
    (page / "index.html").write_text("<html><body>本地内容</body></html>", encoding="utf-8")
    r = run_runner(d)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "gates OK" in r.stdout
