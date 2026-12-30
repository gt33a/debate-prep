# One-command JOINT publish to GitHub with TWO tokens (no git required).
# Usage:
#   pwsh -File publish_joint.ps1 -TokenA <PAT_A> -TokenB <PAT_B> -NameA "甲" -EmailA a@x -NameB "乙" -EmailB b@x [-Mode org|collab] [-Repo debate-prep] [-OrgName xxx] [-Private]
# Scopes: Mode=org  -> BOTH tokens need repo + admin:org (create org, invite, accept, org repo).
#         Mode=collab-> BOTH tokens need repo (personal repo + collaborator invite + accept).
# Tokens are used in-memory only; never written to disk/repo/logs.
param(
    [Parameter(Mandatory)][string]$TokenA,
    [Parameter(Mandatory)][string]$TokenB,
    [Parameter(Mandatory)][string]$NameA,
    [Parameter(Mandatory)][string]$EmailA,
    [Parameter(Mandatory)][string]$NameB,
    [Parameter(Mandatory)][string]$EmailB,
    [ValidateSet("org", "collab")][string]$Mode = "org",
    [string]$Repo = "debate-prep",
    [string]$OrgName = "",
    [switch]$Private,
    [string]$Description = "辩论备赛武器库（联名）：预知未来/知难而退 两辩题备赛包 + 通用模板 + 方法论/配时 + DSH skill"
)
$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
function Hdr($t) { @{ Authorization = "token $t"; Accept = "application/vnd.github+json"; "User-Agent" = "debate-prep-joint" } }
$HA = Hdr $TokenA; $HB = Hdr $TokenB
$ua = Invoke-RestMethod -Uri "https://api.github.com/user" -Headers $HA
$ub = Invoke-RestMethod -Uri "https://api.github.com/user" -Headers $HB
$ownerA = $ua.login; $ownerB = $ub.login
Write-Output "A=$ownerA B=$ownerB mode=$Mode"

if ($Mode -eq "org") {
    if ($OrgName -eq "") { $OrgName = "$Repo-joint" }
    try {
        Invoke-RestMethod -Method Post -Uri "https://api.github.com/orgs" -Headers $HA -Body (@{ login = $OrgName; profile_name = $OrgName } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
        Write-Output "org created: $OrgName"
    } catch { Write-Output "org may exist; continuing." }
    Invoke-RestMethod -Method Put -Uri "https://api.github.com/orgs/$OrgName/memberships/$ownerB" -Headers $HA -Body (@{ role = "admin" } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
    Invoke-RestMethod -Method Patch -Uri "https://api.github.com/user/memberships/orgs/$OrgName" -Headers $HB -Body (@{ state = "active" } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
    Write-Output "B joined org as owner."
    try {
        Invoke-RestMethod -Method Post -Uri "https://api.github.com/orgs/$OrgName/repos" -Headers $HA -Body (@{ name = $Repo; description = $Description; private = [bool]$Private; auto_init = $false } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
    } catch { Write-Output "repo may exist; continuing." }
    $full = "$OrgName/$Repo"
} else {
    try {
        Invoke-RestMethod -Method Post -Uri "https://api.github.com/user/repos" -Headers $HA -Body (@{ name = $Repo; description = $Description; private = [bool]$Private; auto_init = $false } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
    } catch { Write-Output "repo may exist; continuing." }
    Invoke-RestMethod -Method Put -Uri "https://api.github.com/repos/$ownerA/$Repo/collaborators/$ownerB" -Headers $HA -Body (@{ permission = "push" } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
    $inv = Invoke-RestMethod -Uri "https://api.github.com/user/repository_invitations" -Headers $HB
    $mine = $inv | Where-Object { $_.repository.full_name -eq "$ownerA/$Repo" } | Select-Object -First 1
    if ($mine) { Invoke-RestMethod -Method Patch -Uri "https://api.github.com/user/repository_invitations/$($mine.id)" -Headers $HB | Out-Null; Write-Output "B accepted collaborator." }
    $full = "$ownerA/$Repo"
}
Write-Output "repo: $full"

# joint attribution in docs
$lic = Join-Path $root "LICENSE"
(Get-Content $lic -Raw) -replace "Copyright \(c\) 2026 debate-prep contributors", "Copyright (c) 2026 $NameA & $NameB" | Set-Content $lic -Encoding UTF8
$authors = "# Authors`n`n- $NameA <$EmailA> (GitHub: $ownerA)`n- $NameB <$EmailB> (GitHub: $ownerB)`n`nJoint work; both hold copyright. Licensed MIT.`n"
Set-Content -Path (Join-Path $root "AUTHORS.md") -Value $authors -Encoding UTF8
$cff = "cff-version: 1.2.0`ntitle: $Repo`nmessage: If you use this prep pack, please cite both authors.`nauthors:`n  - name: $NameA`n    email: $EmailA`n  - name: $NameB`n    email: $EmailB`nlicense: MIT`n"
Set-Content -Path (Join-Path $root "CITATION.cff") -Value $cff -Encoding UTF8

$coauthor = "`n`nCo-authored-by: $NameA <$EmailA>`nCo-authored-by: $NameB <$EmailB>"
$files = Get-ChildItem -LiteralPath $root -Recurse -File | Where-Object { $_.FullName -notmatch "\\\.git\\" }
$n = 0
foreach ($f in $files) {
    $rel = $f.FullName.Substring($root.Length + 1).Replace("\", "/")
    $esc = ($rel.Split("/") | ForEach-Object { [Uri]::EscapeDataString($_) }) -join "/"
    $uri = "https://api.github.com/repos/$full/contents/$esc"
    # alternate committing identity so BOTH appear as commit authors
    if ($n % 2 -eq 0) { $H = $HA } else { $H = $HB }
    $b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes($f.FullName))
    $payload = @{ message = "add $rel$coauthor"; content = $b64 }
    try { $ex = Invoke-RestMethod -Uri $uri -Headers $H; if ($ex.sha) { $payload.sha = $ex.sha } } catch { }
    Invoke-RestMethod -Method Put -Uri $uri -Headers $H -Body ($payload | ConvertTo-Json -Depth 5) -ContentType "application/json; charset=utf-8" | Out-Null
    $n++
    Write-Output "[$n/$($files.Count)] $rel"
}
Invoke-RestMethod -Method Put -Uri "https://api.github.com/repos/$full/topics" -Headers $HA -Body (@{ names = @("debate", "debate-prep", "chinese", "markdown", "joint-work") } | ConvertTo-Json) -ContentType "application/json; charset=utf-8" | Out-Null
$contrib = Invoke-RestMethod -Uri "https://api.github.com/repos/$full/contributors" -Headers $HA
Write-Output ("contributors: " + (($contrib | ForEach-Object { $_.login }) -join ", "))
Write-Output "DONE https://github.com/$full  ($n files, joint)"
