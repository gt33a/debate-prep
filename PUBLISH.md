# 发布到 GitHub（三种方式）

本目录 `debate-prep/` 是一个自包含、Markdown 优先的项目源，可直接发布。`.gitignore` 已排除 `*.docx / *.pdf / *.zip / __pycache__`（Word/PDF 为生成产物，用 `tools/` 再生）。

## 方式一：git CLI（推荐）

1. 安装 git：https://git-scm.com/download/win （或 winget install --id Git.Git）。
2. 在本目录打开终端：
   ```bash
   git init -b main
   git add -A
   git commit -m "init: 辩论备赛武器库（预知未来正方包 + 知难而退反方包 + 方法论/配时/工具）"
   ```
3. 在 GitHub 新建空仓库（不要勾选 README/license，避免冲突），建议名 `debate-prep`，描述"辩论备赛武器库：预知未来/知难而退 两辩题正反备赛包+方法论+配时+md↔docx 工具"，topics: `debate` `debate-prep` `chinese` `markdown`。
4. 推送：
   ```bash
   git remote add origin https://github.com/<你的用户名>/debate-prep.git
   git push -u origin main
   ```
   或直接运行本目录 `publish.ps1 -Remote <仓库URL>`（自动 init/add/commit/remote/push）。

## 方式二：GitHub Desktop

1. 安装 GitHub Desktop 并登录。
2. File → Add Local Repository → 选择本目录 → 提示"not a git repo"时点 create a repository。
3. 填 summary → Commit to main。
4. Publish repository → 选 public/private → Publish。

## 方式三：网页直接上传（无需装 git）

1. GitHub 新建仓库（勾选 Add README 亦可，之后覆盖）。
2. Add file → Upload files → 把本目录内文件/文件夹拖入（保留目录结构）→ Commit。
   适合一次性发布；后续更新仍建议方式一/二。

## 发布后检查

- README 首页表格/目录树渲染正常；中文文件名正常显示。
- `tools/md2docx.py` 与 `tools/docx2md.py` 可运行（需 python + python-docx）。
- LICENSE(MIT) 与 .gitignore 生效（docx/pdf/zip 不入库）。

## 可选：用 gh CLI 一步建库+推送

```bash
gh repo create debate-prep --public --source . --remote origin --push
```

## zip 布局说明

- CI 打的 release zip **不带根前缀**（解压即项目文件）。
- 手动 `Compress-Archive` 的本地 zip 含 `debate-prep/` 根前缀（解压多一层），二者内容一致。
