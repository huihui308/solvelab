# solvelab · 解题实验室

初中教辅生产线：结构化题目 schema（`problem.json`）驱动，三形态产出——交互网页 / 讲解视频 / 图文帖子——配四道验收闸。Claude Code skill 起步，终态是学生直接用的刷题判分讲解系统。

**状态：计划 A 已交付**（2026-12-18），三闸 + page 最小可用；读音闸与 video/post 见计划 B。设计文档与项目笔记在维护者的私有笔记库，本仓只承载实现。

## 布局

```text
solvelab/
├── core/
│   ├── problem.schema.json   # 题目数据契约（单一源）
│   ├── gates/                # 四道验收闸（已实现 ①②④ + 执行器，③ 计划 B）
│   └── pron.json             # 初中多音字词表（全形态共用）
├── .claude/skills/
│   ├── solvelab-page/        # 交互网页：problem.json → 单文件零外链 HTML
│   ├── solvelab-video/       # 讲解视频：problem.json → 竖屏 1080×1920 预览页（可选 MP4）
│   └── solvelab-post/        # 图文帖子：problem.json → post.md + 图
├── problems/                 # 唯一内容库：一题一目录
└── examples/                 # 打样题
```

## 两条铁律

1. **`answer` + `steps` 是唯一真相源**：三个 skill 只做投影，禁止自己算答案；建题（写 `problem.json` + 过闸）与出内容（渲染）分离。
2. **先过闸再产出**：① 答案闸（sympy 断言 / 答案∈末步骤）→ ② schema 闸 → ③ 读音闸（0 错才准调付费 TTS）→ ④ 版面闸（零外链 + preview 截图人审）。

## 阶段一成功标准

1. 10 道初中数学题入库，全过①②闸
2. 每题 ≥2 形态（page 必出），全过③④闸
3. ≥1 条视频走完整链到可播放交付
4. ≥1 条内容真实发布，拿第一手反馈
5. 时间盒 4 周（2026-12-18 → 2027-01 中旬）

## 进度

- [x] 建仓与设计定稿（2026-12-18）
- [x] core 三闸（答案/schema/版面）+ 测试（2026-12-18，读音闸随计划 B）
- [x] solvelab-page 最小可用 + 首批 3 题全链过闸（计划 A）
- [ ] 其余 7 题、solvelab-video、solvelab-post、③读音闸、真实发布（计划 B）

License 待定。
