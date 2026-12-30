# Contributing

1. Branch from `main`; keep team 口径 unified (see docs/方法论).
2. Edit canonical sources only: `templates/通用辩论废话模板.md`, `docs/*.md`. Then run `python tools/sync_skill_refs.py` to refresh skill references.
3. Run `python tools/ci_checks.py mojibake|reserved|drift|links` locally; all must pass.
4. Never overwrite a delivered draft; bump version (vN+1) and update CHANGELOG.
5. Open a PR using the template; CI must be green. Releases are created by CI on tag push only.
