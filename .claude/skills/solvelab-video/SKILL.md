---
name: solvelab-video
description: "solvelab 初中教辅：把 problems/ 里的 problem.json 投影成竖屏 1080×1920 的中文配音讲解视频（先浏览器预览，导出 MP4 可选）。触发词：讲解视频、题解视频、出视频版讲解、solvelab video。状态：骨架待实施，护栏三段式与读音工程见 core/gates/README.md。"
---

# solvelab-video（骨架）

状态：**骨架，未实施**（2026-12-18 建）。设计定稿在维护者私有笔记，本仓只承载实现。

## 职责

只读 `problems/**/problem.json` 做投影，**禁止自己算答案**。产出 `video/`：预览页（竖屏 1080×1920）+ 可选 MP4。

## 待实施

- [ ] 护栏三段式：③读音闸 `--check`=0 才调付费 TTS → 免费预览 + 截图拼图人审 → 导出 MP4 前问一次
- [ ] 读音工程：`core/pron.json` 多音字词表 + 行内标注 + 逐字时间戳对齐（GLM/豆包/MiniMax，edge 兜底）
- [ ] 画幅固定竖屏 1080×1920，对齐生产线 SOP

## 关联

- `core/problem.schema.json` — 数据契约
- `core/pron.json` — 读音词表
