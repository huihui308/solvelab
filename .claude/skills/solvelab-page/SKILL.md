---
name: solvelab-page
description: "solvelab 初中教辅：把 problems/ 里的 problem.json 投影成单文件、零外链的交互题解网页（题面 + 分步解析 + 可交互图形）。触发词：题解网页、交互网页、出网页版讲解、solvelab page。状态：最小可用，建题与四闸流程见 core/gates/README.md。"
---

# solvelab-page（最小可用）

状态：**最小可用（2026-12-18）**。设计定稿在维护者私有笔记，本仓只承载实现。

## 职责

只读 `problems/**/problem.json` 做投影，**禁止自己算答案**。产出 `page/index.html`：单文件、零外链（四闸之④）。

## 用法

```bash
python3 .claude/skills/solvelab-page/scripts/generate.py <problem_dir>
```

读 `<problem_dir>/problem.json`，用 `template/page.html` 的 `__PROBLEM_DATA__` 数据岛注入，写 `<problem_dir>/page/index.html`，并回填 `media.page="page/index.html"`。产物过 `core/gates/check_offline.py`（闸④）。

## 待实施

- [x] 调 `core/gates/` 依次过①②④闸——序执行器 `core/gates/check.sh` 已就位
- [x] 模板：零 CDN 架构 + 数据岛注入（`template/page.html`，2026-12-18）
- [ ] 三入口（文字 / 图片 / 随机）归一为 `problem.json`——建题属 authoring，过①②闸后入库，不在本 skill 内
- [ ] KaTeX 升级：v1 纯文本渲染步骤与答案，后续引入本地 KaTeX（零 CDN，文件自包含）

## 关联

- `core/problem.schema.json` — 数据契约
- `core/gates/README.md` — 四闸定义
