---
name: solvelab-page
description: "solvelab 初中教辅：把 problems/ 里的 problem.json 投影成单文件、零外链的交互题解网页（题面 + 分步解析 + 可交互图形）。触发词：题解网页、交互网页、出网页版讲解、solvelab page。状态：骨架待实施，建题与四闸流程见 core/gates/README.md。"
---

# solvelab-page（骨架）

状态：**骨架，未实施**（2026-12-18 建）。设计定稿在维护者私有笔记，本仓只承载实现。

## 职责

只读 `problems/**/problem.json` 做投影，**禁止自己算答案**。产出 `page/index.html`：单文件、零外链（四闸之④）。

## 待实施

- [ ] 三入口（文字 / 图片 / 随机）归一为 `problem.json`——建题属 authoring，过①②闸后入库，不在本 skill 内
- [ ] 调 `core/gates/` 依次过①②④闸
- [ ] 模板：零 CDN 架构（参照 edulab 仓库 PR #7）+ 数据岛注入

## 关联

- `core/problem.schema.json` — 数据契约
- `core/gates/README.md` — 四闸定义
