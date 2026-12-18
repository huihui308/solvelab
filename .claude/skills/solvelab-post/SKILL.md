---
name: solvelab-post
description: "solvelab 初中教辅：把 problems/ 里的 problem.json 投影成图文帖子（post.md + 配图，接本库 DSH 图文成片链）。触发词：图文帖子、出图文版讲解、小红书题解、solvelab post。状态：骨架待实施，建题与四闸流程见 core/gates/README.md。"
---

# solvelab-post（骨架）

状态：**骨架，未实施**（2026-12-18 建）。设计定稿在维护者私有笔记，本仓只承载实现。

## 职责

只读 `problems/**/problem.json` 做投影，**禁止自己算答案**。产出 `post/`：`post.md` + `img/`。

## 待实施

- [ ] 图文结构：题面图 → 分步图 → 答案卡，全部从 `answer`/`steps` 投影
- [ ] 调 `core/gates/` 过①②④闸（图文无配音，跳过③）
- [ ] 出图走本库 DSH 图文成片链的既有经验；配色与另外两形态同源

## 关联

- `core/problem.schema.json` — 数据契约
- `core/gates/README.md` — 四闸定义
