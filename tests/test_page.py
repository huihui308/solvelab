import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / ".claude/skills/solvelab-page/scripts/generate.py"
OFFLINE = ROOT / "core/gates/check_offline.py"

def make_problem(pdir):
    p = {"id": "math-g8-001", "subject": "math", "grade": 8, "chapter": "一次函数",
         "source": {"type": "original", "ref": "x", "license": "自编"},
         "stem": "y=2x+1，x=1 求 y", "answer": {"type": "exact", "value": "3", "latex": "3"},
         "steps": [{"why": "代入 x=1", "expr": "y = 2*1+1 = 3"}],
         "check": {"engine": "sympy", "status": "auto", "expr": "2*1+1", "verified": "2026-12-18"},
         "media": {"page": None, "video": None, "post": None}}
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / "problem.json").write_text(json.dumps(p, ensure_ascii=False, indent=2), encoding="utf-8")

def test_generate_writes_page_and_backfills(tmp_path):
    d = tmp_path / "p"; make_problem(d)
    r = subprocess.run([sys.executable, str(GEN), str(d)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    html = (d / "page/index.html").read_text(encoding="utf-8")
    assert "__PROBLEM_DATA__" not in html
    assert "y=2x+1" in html          # 题面在数据岛里
    media = json.loads((d / "problem.json").read_text(encoding="utf-8"))["media"]
    assert media["page"] == "page/index.html"

def test_script_close_in_stem_does_not_break_island(tmp_path):
    d = tmp_path / "p"; make_problem(d)
    p = json.loads((d / "problem.json").read_text(encoding="utf-8"))
    p["stem"] = "</script><b>x</b>"
    (d / "problem.json").write_text(json.dumps(p, ensure_ascii=False, indent=2), encoding="utf-8")
    r = subprocess.run([sys.executable, str(GEN), str(d)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    html = (d / "page/index.html").read_text(encoding="utf-8")
    island = html.split('id="problem-data" type="application/json">', 1)[1].split("</script>", 1)[0]
    assert json.loads(island)["stem"] == "</script><b>x</b>"
    assert "</script" not in island  # 数据岛内无裸闭合标签，应为 < 转义

def test_page_is_offline(tmp_path):
    d = tmp_path / "p"; make_problem(d)
    subprocess.run([sys.executable, str(GEN), str(d)], check=True, capture_output=True)
    r = subprocess.run([sys.executable, str(OFFLINE), str(d / "page/index.html")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
