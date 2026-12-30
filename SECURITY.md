# Security

- 报告漏洞：开 private security advisory 或联系 maintainers（见 AUTHORS）。
- 严禁提交 token/密钥；CI `ci_checks.py secrets` 会扫描 ghp_/github_pat_/AKIA/私钥块。
- 发布用最小权限短有效期 PAT；用完撤销。
