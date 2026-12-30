# Publish debate-prep to GitHub. Requires git installed and on PATH.
# Usage:  pwsh -File publish.ps1 [-Remote https://github.com/<user>/debate-prep.git]
param(
    [string]$Remote = ""
)
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "git not found. Install git (winget install --id Git.Git) or see PUBLISH.md for Desktop/web upload."
}
if (-not (Test-Path ".git")) { git init -b main }
git add -A
git commit -m "init: 辩论备赛武器库（预知未来正方包 + 知难而退反方包 + 方法论/配时/工具）"
if ($Remote -ne "") {
    git remote remove origin 2>$null
    git remote add origin $Remote
    git push -u origin main
    Write-Output "Pushed to $Remote"
} else {
    Write-Output "Committed locally. Add remote and push:"
    Write-Output "  git remote add origin <repo-url>; git push -u origin main"
}
