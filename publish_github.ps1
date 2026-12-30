# Publish debate-prep to GitHub via REST API (no git required).
# Usage:  pwsh -File publish_github.ps1 -Token <PAT> [-Repo debate-prep] [-Private]
# Token: fine-grained PAT with Contents:read/write + Administration:read/write (or classic repo scope).
# The token is used only in-memory for this run; it is not written to disk.
param(
    [Parameter(Mandatory = $true)][string]$Token,
    [string]$Repo = "debate-prep",
    [switch]$Private,
    [string]$Description = "辩论备赛武器库：预知未来/知难而退 两辩题正反备赛包 + 通用废话模板 + 方法论/配时 + DSH skill"
)
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$H = @{ Authorization = "token $Token"; Accept = "application/vnd.github+json"; "User-Agent" = "debate-prep-publish" }

$user = Invoke-RestMethod -Uri "https://api.github.com/user" -Headers $H
$owner = $user.login
Write-Output "auth ok: $owner"

try {
    $body = @{ name = $Repo; description = $Description; private = [bool]$Private; auto_init = $false } | ConvertTo-Json
    $r = Invoke-RestMethod -Method Post -Uri "https://api.github.com/user/repos" -Headers $H -Body $body -ContentType "application/json; charset=utf-8"
    Write-Output "created: $($r.html_url)"
} catch {
    Write-Output "repo may already exist; continuing to upload."
}

$files = Get-ChildItem -LiteralPath $root -Recurse -File | Where-Object { $_.FullName -notmatch "\\\.git\\" }
$n = 0
foreach ($f in $files) {
    $rel = $f.FullName.Substring($root.Length + 1).Replace("\", "/")
    $esc = ($rel.Split("/") | ForEach-Object { [Uri]::EscapeDataString($_) }) -join "/"
    $uri = "https://api.github.com/repos/$owner/$Repo/contents/$esc"
    $b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes($f.FullName))
    $payload = @{ message = "add $rel"; content = $b64 }
    try {
        $existing = Invoke-RestMethod -Uri $uri -Headers $H
        if ($existing.sha) { $payload.sha = $existing.sha }
    } catch { }
    Invoke-RestMethod -Method Put -Uri $uri -Headers $H -Body ($payload | ConvertTo-Json -Depth 5) -ContentType "application/json; charset=utf-8" | Out-Null
    $n++
    Write-Output "[$n/$($files.Count)] $rel"
}
Write-Output "DONE https://github.com/$owner/$Repo  ($n files)"
