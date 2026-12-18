import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "core/gates/check_offline.py"

def run(*files):
    return subprocess.run([sys.executable, str(GATE), *map(str, files)], capture_output=True, text=True)

def test_clean_file_passes(tmp_path):
    f = tmp_path / "a.html"; f.write_text("<html><body>纯本地</body></html>", encoding="utf-8")
    assert run(f).returncode == 0

def test_cdn_url_fails(tmp_path):
    f = tmp_path / "b.html"; f.write_text('<script src="https://cdn.example.com/x.js"></script>', encoding="utf-8")
    r = run(f)
    assert r.returncode == 1 and "external URL" in r.stdout

def test_xml_namespace_allowed(tmp_path):
    f = tmp_path / "c.svg"; f.write_text('<svg xmlns="http://www.w3.org/2000/svg"></svg>', encoding="utf-8")
    assert run(f).returncode == 0
