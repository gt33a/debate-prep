---
name: debate-prep
description: "Universal debate-prep coach for ANY motion (Chinese or English). Use when the user asks to 写辩稿/立论/驳论/质询/对辩/自由辩论攻防/四辩总结/配时校字/陪练/模拟辩论/备赛包, or to turn a motion into pro/con scripts, attack/defense cards, or a handoff pack. Provides a motion-agnostic boilerplate template (通用废话模板), rebuttal & cross-exam design rules (branch handling, premise-attack, attribution), timing/word-count calibration, and version discipline. Not for non-debate writing."
license: MIT
metadata:
  version: "1.6.0"
  author: debate-prep
---

# Debate Prep（通用辩论备赛教练）

Distilled from two full motion packs (预知未来是幸福 / 知难而退是懦弱). Motion-agnostic: fill the slots, keep the scaffolding.

## Load order

1. Read [universal template](references/universal-template.md) — the motion-agnostic boilerplate (问候/定义/判准/三论点/驳论模块骨架/质询分支骨架/攻防卡骨架/四辩填槽/金句收口救场/红线配时). Fill 【】 slots with the user's motion.
2. Read [methodology](references/methodology.md) before writing rebuttals or cross-exam: 接住再回击; 是非陷阱必带分支(该/不该/看情况); 拆前提而非空反问(归因+后果比较+自主); 合并同类写足; 模块按可能性排序只选2; 四辩填槽不照念; 队内传接.
3. Read [timing](references/timing.md) before finalizing: word budgets per slot at 220–250 字/分; measure spoken chars (exclude labels) and trim to target.

## Workflow

- Confirm motion + side + 赛制 (per-slot minutes) + 语速. If unknown, ask once or assume the common 3/2/3/4/4 format and state the assumption.
- Produce: 一辩立论(full), 二辩驳论(开头接原例+2模块+收尾), 三辩质询链(分支), 自由辩攻/防卡(弹药库), 四辩(固定框架+槽). Use the template scaffolding verbatim where motion-agnostic.
- Every yes/no trap question MUST carry explicit branches for each plausible answer plus a dodge branch; never a single预设"追".
- Rebuttals attack the opponent's premise (attribution / consequence-comparison / autonomy), not empty rhetorical questions.
- Merge overlapping angles into one fuller module; rank modules by likelihood; select only 2 for a 2-min rebuttal.
- Version discipline: never overwrite a delivered draft; save new versions as vN+1; keep a CHANGELOG. Old versions are the user's to delete.
- Deliver as markdown by default; offer Word via a md→docx converter if the user wants printable cards.
- 陪练 mode: play the opposing side, attack with the ranked angles, then score against the methodology (接题率/分支/拆前提/配时).

## Constraints

- 一辩 may read a prepared script; 二/三/四辩 must hook the opponent's live words; 四辩 never reads a fixed summary.
- Team口径 unified; no over-claiming (e.g. never "预知了就一定能改").
- No personal attacks; only critique arguments. Stop at time.
