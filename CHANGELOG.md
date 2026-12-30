# CHANGELOG

## v1.6.0
- 补遗漏：新增 pro/驳论与攻防精修版.md（本会话精修成果：5 合并驳论模块、20 攻/20 防分支卡、医疗"拆前提"分支），此前仅存于本地已删稿。
- 刷新 COMMIT_LOG.md 至当前全部 commit。
- VERSION 与 SKILL metadata.version 同步至 1.6.0。
- README 增加精修版入口；回顾确认其余交付无遗漏。


## v1.5.0
- Actions pin SHA＋dependabot；CI 加 windows-latest 矩阵；secret 扫描＋SECURITY.md。
- release notes 分类（.github/release.yml）；release 附 checksums.txt；tag 须等于 VERSION。
- docx2md 往返测试进 CI；VERSION 与 SKILL metadata.version 同步校验。
- CODEOWNERS＋branch protection；mkdocs Pages 站点。
- 英文通用模板＋陪练四维评分表。


## v1.4.0
- tag 里程碑修正：v1.1.0 重指向编码防复发完成点；v1.0.0–v1.3.0 改 annotated tag 带里程碑说明。
- 隐私：AUTHORS/CITATION 改 GitHub noreply 邮箱，移除真实个人邮箱。
- zip 布局：CI release zip 无根前缀；PUBLISH 说明手动 zip 含根前缀。
- 临场检索：模板加触发条件索引＋赛制变体换算；配时 docs 加自由辩卡实测字数表。
- 治理：CONTRIBUTING、issue/PR 模板、英文 README.en.md。


## v1.3.0
- CI（.github/workflows/ci.yml）：mojibake 扫描、Windows 保留名扫描、skill 引用单一源漂移检查、md 相对链接检查；tag 推送自动打包 zip 并创建 release。
- 单一源：tools/sync_skill_refs.py 从 templates/docs 同步 skill references；CI drift 检查防漂移。
- docx2md 修正：首个 H1 之前的封面小字保持普通段落（不再误判标题）；重生成五稿全案/上场速记卡 md。

## 通用化（repo）
- 新增 `templates/通用辩论废话模板.md`（辩题无关脚手架）。
- 新增 `skill/`：DSH skill-only bundle `@local/dsh-debate-prep`（debate-prep skill，已安装进 profile）。
- 配套 Agency 专家"辩论备赛教练"草稿（待用户确认保存）。

## 预知未来（正方）v8
- 医疗"不该告知"分支改为先拆对方前提"知道→痛苦"：归因＋后果比较＋自主，不再用空反问。

## v7
- 攻4 及攻1/2/3/5/7/8 等是非陷阱卡补"若答A／若答B／回避"显式分支。

## v6
- 二辩配时校准：2.5 组合示例重写为 514 字≈2 分钟；模块1/2 压缩；"选2–3个"改"选2个"；附各模块字数与推荐组合。

## v5
- 自由辩论攻击卡／防御卡各 10→20，覆盖更多可能（存在主义/希望/试错/过程/当下/知识诅咒/知识≠能力/公共/保险/成就感 等）。

## v4
- 二辩固定开头改"接对方原例"式（三版本）；模块写明针对对方哪类具体例子；大白话、去术语（删"二难反杀/假二难"等）。

## v3
- 2.3 精简为 5 个合并同类模块（按可能性排序）；删除 2.6"20条全谱"、2.7"红队补强"等冗赘段。

## v2
- 新增 2.6 反驳因素 20 条概率排序、2.7 二难反杀＋三处硬伤；一辩定义补"按当前轨迹…趋利避害"句。

## v1
- 初版五稿（一辩/二辩/三辩/自由辩/四辩）＋赛前速览。

## 知难而退（反方）
- 赛制适配完整版取代早期六文档版；浓缩交接版／作战手册同步；卡片化弹药库＋四辩填槽。

## 仓库
- 初始化：整合两辩题包（含五稿全案/上场速记卡/两场模拟实录+裁判报告）＋方法论＋配时校准＋md↔docx 工具；git init + 首次提交。
