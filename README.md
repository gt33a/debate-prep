# debate-prep · 辩论备赛武器库

> 两套完整辩题备赛包（含正方 / 反方）＋ 备赛方法论 ＋ 配时校准 ＋ md↔docx 工具。
> Markdown 优先、自包含，可直接发布到 GitHub；把任一"浓缩包"整份贴给 AI 会话即可接续备赛。

## 收录辩题

| 辩题 | 本库持方包 | 目录 |
|---|---|---|
| 预知未来是幸福 ／ 是痛苦 | 正方（幸福） | `motions/knowing-the-future/` |
| 知难而退是智慧 ／ 是懦弱 | 反方（懦弱） | `motions/retreat-is-cowardice/` |

## 目录结构

```
debate-prep/
├── README.md / LICENSE / .gitignore / CHANGELOG.md / PUBLISH.md / publish.ps1
├── docs/
│   ├── 赛制与通用纪律.md
│   ├── 方法论-驳论与质询设计.md
│   └── 配时与字数校准.md
├── templates/
│   └── 通用辩论废话模板.md       # 辩题无关脚手架，填空即成稿
├── skill/                        # DSH skill bundle 源（@local/dsh-debate-prep）
│   ├── package.json / cordis.patch.yml / README.md
│   └── skills/debate-prep/（SKILL.md + references/）
├── motions/
│   ├── knowing-the-future/          # 预知未来是幸福 vs 痛苦
│   │   ├── README.md
│   │   ├── 辩题速览包-双向.md        # 正反双向破题/交锋/15视角/金句
│   │   ├── 转移包说明.md
│   │   ├── pro/
│   │   │   ├── 正方浓缩包.md         # 中等浓缩：地基/三刀/二难反杀/话术
│   │   │   ├── 超浓缩上下文.md       # 最小上下文，粘贴即用
│   │   │   ├── 交接包-立论缺陷诊断与修补.md
│   │   │   ├── 交接包-精简版.md
│   │   │   ├── 正方五稿全案.md       # 五稿全文（权威完整版）
│   │   │   └── 上场速记卡.md         # A4 单页上场速记
│   │   └── 模拟辩论与裁判/           # 两场九子智能体模拟实录+裁判报告
│   └── retreat-is-cowardice/        # 知难而退是智慧 vs 懦弱
│       ├── README.md / 包说明.md
│       └── con-side/
│           ├── 反方作战手册-浓缩.md
│           ├── 反方备赛包-浓缩交接.md
│           └── 反方备赛包-完整.md    # 赛制适配权威完整版
└── tools/
    ├── md2docx.py                   # md → 排版 Word
    └── docx2md.py                   # Word → md
```

## 快速开始

1. 进对应辩题目录，先读该目录 `README.md` 与"浓缩包"。
2. 把浓缩包整份粘贴给另一个 AI 会话即可接续备赛（自包含、无需额外上下文）。
3. 要逐字稿：读 `pro/正方五稿全案.md`（或 A4 `pro/上场速记卡.md`）或 `con-side/反方备赛包-完整.md`。
4. 要 Word：`python tools/md2docx.py <含md的目录>`；要由 Word 回 md：`python tools/docx2md.py in.docx out.md`。

## 方法论速览（详见 docs/）

- 对方提问**先接住再回击**，零避题；连续回避即扣攻防分。
- **是非陷阱必带分支**（该／不该／看情况），不靠单一预设。
- **拆前提而非空反问**：归因（苦来自坏事不来自知道）＋后果比较＋自主。
- **归因句**每场重复；**合并同类**可能性并写足；模块**按可能性排序、只选 2**。
- **四辩填槽不照念**；队内一辩→二辩→三辩→四辩传接。
- **配时校准**：按语速核字数，2 分钟驳论≈500–520 字。

## 通用模板与 skill / 智能体

- **通用废话模板** `templates/通用辩论废话模板.md`：辩题无关的脚手架（问候/定义/判准/三论点/驳论模块骨架/质询分支骨架/攻防卡骨架/四辩填槽/金句收口救场/红线配时），把【】槽换成任意辩题即成稿。
- **DSH skill** `skill/`：skill-only bundle `@local/dsh-debate-prep`，暴露 `debate-prep` skill（通用备赛教练）。安装：`plugin_manager install_bundle` 指向 `skill/` 目录；装好后任何会话可加载 `debate-prep`。
- **教练智能体**：配套 Agency 自定义专家"辩论备赛教练"（草稿见会话预览），封装同一方法论＋陪练打分模式。

## 版本纪律

不覆盖旧稿；每次新增/修改递增版本号（v1→v8…），旧版由使用者自行清理。演进见 `CHANGELOG.md`。

## 发布到 GitHub

本目录即项目源（md 为权威）。详见 `PUBLISH.md`（git CLI / GitHub Desktop / 网页上传 三种方式），或装好 git 后运行 `publish.ps1`。已装 git 时：

```bash
git init -b main
git add -A
git commit -m "init: 辩论备赛武器库"
git remote add origin <你的仓库URL>
git push -u origin main
```

## 许可与说明

- 许可：MIT（见 `LICENSE`）。转载/引用请注明来源。
- `.docx / .pdf / .zip` 为生成产物，不入库（见 `.gitignore`）；**md 为权威源**，用 `tools/` 再生 Word。

## Language / 语言

- English overview: [README.en.md](README.en.md)

## 隐私

- 公开文档（AUTHORS/CITATION）使用 GitHub noreply 邮箱；真实个人邮箱已移除。

## 站点 / 评分 / 英文模板

- 浏览站点：https://gt33a.github.io/debate-prep/
- 陪练评分：[docs/陪练评分表.md](docs/陪练评分表.md)
- 英文模板：[templates/universal-template.en.md](templates/universal-template.en.md)
- 驳论/攻防精修版（5 模块＋20 攻 20 防分支卡）：[motions/knowing-the-future/pro/驳论与攻防精修版.md](motions/knowing-the-future/pro/驳论与攻防精修版.md)

## 项目落地（真实赛事经验）

- **有项目落地经验**：本备赛体系已用于 **2026 年 12 月校辩论赛（四场）** 的实际备赛与上场，形成可复用流程：辩题拆解 → 五稿/卡片化弹药库 → 配时校准 → 模拟辩论＋裁判复盘 → 开源发布（CI/自动 release/双语站点）。
- 赛事报道（公众号，含比赛现场截图）：https://mp.weixin.qq.com/s/m8OIoPGulTVmmpnXILYhIw
- 落地证据链：repo 内两场模拟实录＋裁判评审报告＋上场速记卡＋CI/发布流水线。
