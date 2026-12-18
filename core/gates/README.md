# 四道验收闸

统一由 `core/gates/` 提供，三个 skill 只调用不复制。已实现 ①②④（`check_answer.py` / `check_schema.py` / `check_offline.py`，统一入口 `check.sh`）；③ 读音闸 `lint_pron.py` 随计划 B 实现。

| 闸 | 脚本 | 查什么 | 不过后果 |
|---|---|---|---|
| ① 答案闸 | `check_answer.py` | `problem.json` 的 `check` 复跑：`auto` 类 sympy 断言、答案∈末步骤 | 拒绝生成任何形态 |
| ② schema 闸 | `check_schema.py` | 过 `../problem.schema.json`；`media` 引用路径存在 | 拒绝 |
| ③ 读音闸 | `lint_pron.py` | video/post 的 tts 字段对照 `../pron.json`；0 错才放行 | 拒绝调用付费 TTS |
| ④ 版面闸 | `check_offline.py` + preview | 产物 grep 零外链（http/https）；preview 截图拼图人审 | 拒绝交付 |

执行顺序固定 ① → ② → ③ → ④。设计依据与反面教材（edulab 的对应缺口）见维护者私有笔记的 solvelab 设计文档。
