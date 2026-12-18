#!/usr/bin/env bash
# 闸序 ①答案 → ②schema → ④版面（page 已生成才跑④；③读音闸计划 B 接入）
set -u
DIR="${1:?usage: check.sh <problem_dir>}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
PY="${PYTHON:-python3}"
rc=0
"$PY" "$ROOT/core/gates/check_answer.py"  "$DIR" || rc=1
"$PY" "$ROOT/core/gates/check_schema.py" "$DIR" || rc=1
if [ -f "$DIR/page/index.html" ]; then
  "$PY" "$ROOT/core/gates/check_offline.py" "$DIR/page/index.html" || rc=1
fi
if [ "$rc" -eq 0 ]; then echo "gates OK: $DIR"; else echo "gates FAIL: $DIR"; fi
exit "$rc"
