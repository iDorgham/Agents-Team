#Requires -Version 7.2

<#
.SYNOPSIS
    Initializes MediaBubble department configuration packages into a live Paperclip instance.

.DESCRIPTION
    Reads departments\INDEX.json and each department.json, creates or imports
    company-managed Paperclip skills, and creates agents in topological reporting order (managers
    before specialists) using Paperclip's built-in `hermes_local` adapter with pilot-safe defaults
    (heartbeats disabled, least-privilege toolsets, isolated client projects).

.EXAMPLE
    # Dry-run Foundation + Search pilot (recommended first check)
    .\scripts\deploy-paperclip-departments.ps1 -Provider <provider> -Model <model-id> -ApiUrl "http://127.0.0.1:3100" -Phase "foundation,search-pilot" -DryRun

.EXAMPLE
    # Live deploy specific departments
    .\scripts\deploy-paperclip-departments.ps1 -Provider <provider> -Model <model-id> -ApiUrl "http://127.0.0.1:3100" -ApiKey $env:PAPERCLIP_API_KEY -CompanyId "<uuid>" -Departments "01-agency-governance,02-client-delivery" -Apply
#>

[CmdletBinding()]
param(
    [string]$ConfigRoot = "departments",
    [string]$ApiUrl = $(if ($env:PAPERCLIP_API_URL) { $env:PAPERCLIP_API_URL } else { "http://127.0.0.1:3100" }),
    [string]$ApiKey = $env:PAPERCLIP_API_KEY,
    [string]$CompanyId = $env:PAPERCLIP_COMPANY_ID,
    [string]$Phase = "foundation,search-pilot",
    [string]$Departments = "",
    [ValidateSet("managed-api", "import-local")]
    [string]$SkillMode = "managed-api",
    [ValidateSet("agent-hires", "agents")]
    [string]$AgentEndpoint = "agent-hires",
    [string]$Model = "",
    [string]$Provider = "",
    [int]$TimeoutSec = 1800,
    [switch]$UpdateExistingSkills,
    [switch]$DryRun,
    [switch]$LiveDryRun,
    [switch]$Apply,
    [string]$StateFile = ""
)

$ErrorActionPreference = "Stop"
$ApiUrl = $ApiUrl.TrimEnd("/")
if ($LiveDryRun) { $DryRun = $true }

# Provider and model must be pinned explicitly. 'auto' is refused on purpose.
$Provider = $Provider.Trim()
$Model = $Model.Trim()
if ([string]::IsNullOrWhiteSpace($Provider) -or $Provider.ToLowerInvariant() -eq "auto") {
    throw "-Provider is required and must name a provider. 'auto' is not accepted."
}
if ([string]::IsNullOrWhiteSpace($Model) -or $Model.ToLowerInvariant() -eq "auto") {
    throw "-Model is required and must name a model ID. 'auto' is not accepted."
}

# A live deployment must be requested explicitly. Dry runs never need -Apply.
if (-not $DryRun -and -not $Apply) {
    throw "Refusing a live deployment without -Apply. Run -DryRun or -LiveDryRun first, then repeat with -Apply."
}

# Dated receipt by default, so a dry run never overwrites a live receipt.
if ([string]::IsNullOrWhiteSpace($StateFile)) {
    $mode = if ($LiveDryRun) { "live-dry-run" } elseif ($DryRun) { "dry-run" } else { "live" }
    $StateFile = Join-Path "scripts" (Join-Path "receipts" ("{0}-{1}.json" -f $mode, (Get-Date -Format "yyyyMMdd-HHmmss")))
}

$RoleToolsets = @{
    "studio-orchestrator"                   = "file"
    "brand-compliance-guardrail"            = "file"
    "independent-qa-reviewer"               = "file"
    "client-delivery-manager"               = "file"
    "research-intelligence-manager"         = "file,web"
    "market-competitor-research"            = "file,web"
    "social-listening-trend"                = "file,web"
    "search-growth-manager"                 = "file,web"
    "organic-search-analyst"                = "file,web"
    "technical-search-specialist"           = "file,web"
    "ai-visibility-analyst"                 = "file,web"
    "search-content-strategist"             = "file,web"
    "client-reporting-delivery-coordinator" = "file"
    "creative-brand-director"               = "file"
    "brand-manager"                         = "file"
    "brand-systems"                         = "file"
    "design-lead"                           = "file"
    "visual-art-direction"                  = "file"
    "product-ux-ui-design"                  = "file"
    "motion-video-design"                   = "file"
    "content-social-manager"                = "file,web"
    "content-script-studio"                 = "file"
    "social-publishing-calendar"            = "file"
    "community-care"                        = "file"
    "advertising-growth-manager"            = "file,web"
    "paid-media-ad-ops"                     = "file"
    "creator-partnerships"                  = "file,web"
    "product-engineering-lead"              = "file,terminal"
    "product-business-analyst"              = "file"
    "application-developer"                 = "file,terminal"
    "application-qa-test"                   = "file,terminal"
    "devops-ai-integration"                 = "file,terminal"
    "ai-analytics-manager"                  = "file"
    "ai-workflows-prompt-ops"               = "file"
    "attribution-bi-analyst"                = "file"
    "cro-web-ops"                           = "file,web"
    "lifecycle-crm"                         = "file"
    "localization"                          = "file"
}

# Paperclip accepts only its own role values. Anything not listed is "general".
# Executive roles (ceo, cto, cmo, cfo) are left unused: they carry extra permissions.
$PaperclipRoles = @{
    "product-engineering-lead" = "engineer"
    "application-developer" = "engineer"
    "independent-qa-reviewer" = "qa"
    "application-qa-test" = "qa"
    "devops-ai-integration" = "devops"
    "client-delivery-manager" = "pm"
    "product-business-analyst" = "pm"
    "creative-brand-director" = "designer"
    "brand-manager" = "designer"
    "brand-systems" = "designer"
    "design-lead" = "designer"
    "visual-art-direction" = "designer"
    "product-ux-ui-design" = "designer"
    "motion-video-design" = "designer"
    "research-intelligence-manager" = "researcher"
    "market-competitor-research" = "researcher"
    "social-listening-trend" = "researcher"
}

# Icon names from Paperclip's own list.
$RoleIcons = @{
    "manager" = "target"
    "cross-team control" = "shield"
    "independent reviewer" = "eye"
    "specialist" = "bot"
}

function Invoke-PaperclipApi {
    param(
        [string]$Method,
        [string]$Path,
        [object]$Body = $null
    )
    if ($DryRun -and $Method -ne "GET") {
        Write-Host "  [DRY-RUN] $Method $Path" -ForegroundColor DarkYellow
        return [PSCustomObject]@{ dryRun = $true; id = "dryrun-$([Guid]::NewGuid().ToString('N').Substring(0,8))" }
    }
    $headers = @{ Accept = "application/json" }
    if ($ApiKey) { $headers["Authorization"] = "Bearer $ApiKey" }
    $params = @{
        Method  = $Method
        Uri     = "$ApiUrl$Path"
        Headers = $headers
        TimeoutSec = 30
    }
    if ($null -ne $Body) {
        $params["ContentType"] = "application/json; charset=utf-8"
        $params["Body"] = ($Body | ConvertTo-Json -Depth 10 -Compress)
    }
    return Invoke-RestMethod @params
}

function Get-PhaseTag([string]$Activation) {
    $low = $Activation.ToLowerInvariant()
    if ($low -like "*foundation*")     { return "foundation" }
    if ($low -like "*search-pilot*")   { return "search-pilot" }
    if ($low -like "*phase-2*")        { return "phase-2" }
    if ($low -like "*scoped*")         { return "scoped" }
    if ($low -like "*gated-future*")   { return "gated-future" }
    if ($low -like "*shared support*") { return "shared-support" }
    if ($low -like "*on-demand*")      { return "on-demand" }
    return "other"
}

function Resolve-ManagerSlug([string]$ReportsTo, [hashtable]$NameToSlug) {
    if ([string]::IsNullOrWhiteSpace($ReportsTo) -or $ReportsTo -match "Dorgham|human owner") {
        return $null
    }
    if ($NameToSlug.ContainsKey($ReportsTo)) { return $NameToSlug[$ReportsTo] }
    $firstClause = ($ReportsTo -split ";")[0] -split "\(" | Select-Object -First 1
    $firstClause = $firstClause.Trim()
    if ($NameToSlug.ContainsKey($firstClause)) { return $NameToSlug[$firstClause] }
    foreach ($k in ($NameToSlug.Keys | Sort-Object Length -Descending)) {
        if ($firstClause -like "*$k*") { return $NameToSlug[$k] }
    }
    return $null
}

function Get-SkillFileIdempotencyKey([string]$Slug, [string]$RelativePath, [string]$Content) {
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($RelativePath + [char]0 + $Content)
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
        $digest = [BitConverter]::ToString($sha.ComputeHash($bytes)).Replace("-", "").ToLowerInvariant().Substring(0, 20)
    } finally {
        $sha.Dispose()
    }
    return "mediabubble-skill-$Slug-$digest"
}

function Get-SkillPackageFiles([string]$SkillFile) {
    $packageRoot = Split-Path $SkillFile -Parent
    $rootItem = Get-Item -LiteralPath $packageRoot -Force
    if ($rootItem.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "Skill package root must not be a symlink: $packageRoot"
    }
    $items = @(Get-ChildItem -LiteralPath $packageRoot -Recurse -Force)
    $reparsePoint = $items | Where-Object { $_.Attributes -band [IO.FileAttributes]::ReparsePoint } | Select-Object -First 1
    if ($reparsePoint) { throw "Skill packages cannot contain symlinks: $($reparsePoint.FullName)" }

    $files = @()
    foreach ($file in ($items | Where-Object { -not $_.PSIsContainer } | Sort-Object FullName)) {
        if ($file.Extension -ine ".md") { throw "Only Markdown package files are supported: $($file.FullName)" }
        $relativePath = $file.FullName.Substring($packageRoot.Length).TrimStart([char[]]@("\", "/")) -replace "\\", "/"
        $files += [PSCustomObject]@{
            path    = $relativePath
            content = [IO.File]::ReadAllText($file.FullName, [Text.Encoding]::UTF8)
        }
    }
    if (-not ($files | Where-Object { $_.path -eq "SKILL.md" })) {
        throw "SKILL.md not found in role package: $packageRoot"
    }
    # Return the items unwrapped. Callers wrap the result in @(), so one file or many both
    # yield a flat list. A leading comma here nested the list and sent one malformed upload.
    return $files
}

# 1. Load INDEX.json and all 10 department manifests
$resolvedRoot = (Resolve-Path $ConfigRoot).Path
$indexPath = Join-Path $resolvedRoot "INDEX.json"
$indexData = Get-Content $indexPath -Raw | ConvertFrom-Json

$allAgents = @()
foreach ($dept in $indexData.departments) {
    $deptJsonPath = Join-Path $resolvedRoot $dept.manifestFile
    $deptDir = Split-Path $deptJsonPath -Parent
    $deptData = Get-Content $deptJsonPath -Raw | ConvertFrom-Json
    foreach ($ag in $deptData.agents) {
        $allAgents += [PSCustomObject]@{
            slug              = $ag.slug
            name              = $ag.name
            department        = $ag.department
            departmentId      = $deptData.departmentId
            departmentName    = $deptData.departmentName
            departmentMission = $deptData.mission
            agentType         = $ag.agentType
            reportsTo         = $ag.reportsTo
            activation        = $ag.activation
            phaseTag          = (Get-PhaseTag $ag.activation)
            skillSlug         = $ag.skillSlug
            entryAbsPath      = (Join-Path $deptDir $ag.entryFile)
            supportingAbsPath = (Join-Path $deptDir $ag.supportingFile)
            skillAbsPath      = (Join-Path $deptDir $ag.skillFile)
        }
    }
}

$nameToSlug = @{}
foreach ($a in $allAgents) { $nameToSlug[$a.name] = $a.slug }

# 2. Filter by -Departments or -Phase
if (-not [string]::IsNullOrWhiteSpace($Departments)) {
    $wantedDepts = $Departments.Split(",") | ForEach-Object { $_.Trim() } | Where-Object { $_ }
    $selected = $allAgents | Where-Object { $wantedDepts -contains $_.departmentId }
} else {
    $wantedPhases = $Phase.Split(",") | ForEach-Object { $_.Trim().ToLowerInvariant() } | Where-Object { $_ }
    if ($wantedPhases -contains "all") {
        $selected = $allAgents
    } else {
        $selected = $allAgents | Where-Object { $wantedPhases -contains $_.phaseTag }
    }
}

if (-not $selected -or $selected.Count -eq 0) {
    throw "No agents matched the selected -Phase / -Departments filter."
}

# 3. Topological sort (managers before specialists)
$bySlug = @{}
foreach ($a in $selected) { $bySlug[$a.slug] = $a }
$visited = New-Object System.Collections.Generic.HashSet[string]
$ordered = New-Object System.Collections.Generic.List[object]

function Visit-Agent([string]$Slug) {
    if ($visited.Contains($Slug)) { return }
    $ag = $bySlug[$Slug]
    $parentSlug = Resolve-ManagerSlug $ag.reportsTo $nameToSlug
    if ($parentSlug -and $bySlug.ContainsKey($parentSlug)) {
        Visit-Agent $parentSlug
    }
    [void]$visited.Add($Slug)
    $ordered.Add($ag)
}
foreach ($a in $selected) { Visit-Agent $a.slug }

# 4. Validate all files exist
foreach ($a in $ordered) {
    foreach ($p in @($a.entryAbsPath, $a.supportingAbsPath, $a.skillAbsPath)) {
        if (-not (Test-Path $p)) { throw "Missing required file: $p" }
    }
}

Write-Host "=== MediaBubble Paperclip Deployment (PowerShell) ===" -ForegroundColor Cyan
Write-Host "Config Root : $resolvedRoot"
Write-Host "API URL     : $ApiUrl"
Write-Host "Mode        : $(if ($LiveDryRun) { 'LIVE DRY-RUN' } elseif ($DryRun) { 'DRY-RUN' } else { 'LIVE' }) | Skills: $SkillMode | Endpoint: $AgentEndpoint"
Write-Host "Agents      : $($ordered.Count) selected`n"

# 5. Resolve and verify the target company. Live dry-run performs GET-only preflight reads.
if ($LiveDryRun -or (-not $DryRun -and [string]::IsNullOrWhiteSpace($CompanyId))) {
    $resp = Invoke-PaperclipApi -Method "GET" -Path "/api/companies"
    $list = if ($resp -is [System.Array]) { $resp } elseif ($resp.companies) { $resp.companies } elseif ($resp.items) { $resp.items } else { @() }
    if (-not [string]::IsNullOrWhiteSpace($CompanyId)) {
        $match = $list | Where-Object { $_.id -eq $CompanyId } | Select-Object -First 1
        if (-not $match) { throw "Company '$CompanyId' was not returned by Paperclip." }
    } elseif ($list.Count -eq 1) {
        $CompanyId = $list[0].id
        Write-Host "Auto-detected company: $($list[0].name) ($CompanyId)" -ForegroundColor Green
    } else {
        throw "Found $($list.Count) companies. Pass -CompanyId explicitly."
    }
} elseif ([string]::IsNullOrWhiteSpace($CompanyId)) {
    $CompanyId = "<company-id-placeholder>"
}

# 6. Fetch existing skills & agents for idempotency
$existingSkills = @{}
$existingAgents = @{}
$createdIds = @{}
if (-not $DryRun -or $LiveDryRun) {
    $sResp = Invoke-PaperclipApi -Method "GET" -Path "/api/companies/$CompanyId/skills"
    $sList = if ($sResp -is [System.Array]) { $sResp } elseif ($sResp.skills) { $sResp.skills } else { @() }
    foreach ($s in $sList) { if ($s.slug) { $existingSkills[$s.slug] = $s } }

    $aResp = Invoke-PaperclipApi -Method "GET" -Path "/api/companies/$CompanyId/agents"
    $aList = if ($aResp -is [System.Array]) { $aResp } elseif ($aResp.agents) { $aResp.agents } else { @() }
    foreach ($a in $aList) {
        # The slug is stored in metadata on create. `role` is shared by many agents.
        $keys = @($a.metadata.mediabubbleSlug, $a.urlKey, $a.slug, ($a.name -replace "\s+", "-").ToLowerInvariant()) | Where-Object { $_ } | Select-Object -Unique
        foreach ($k in $keys) {
            if (-not $existingAgents.ContainsKey($k)) { $existingAgents[$k] = $a }
            if ($a.id -and -not $createdIds.ContainsKey($k)) { $createdIds[$k] = $a.id }
        }
    }
}

$receiptAgents = @()
$idx = 0

# Written after every step so an interrupted run leaves an accurate receipt.
function Save-Receipt([bool]$Complete, [bool]$Failed) {
    $stateDir = Split-Path $StateFile -Parent
    if ($stateDir -and -not (Test-Path $stateDir)) { New-Item -ItemType Directory -Path $stateDir -Force | Out-Null }
    [PSCustomObject]@{
        companyId     = $CompanyId
        apiUrl        = $ApiUrl
        dryRun        = [bool]$DryRun
        livePreflight = [bool]$LiveDryRun
        skillMode     = $SkillMode
        complete      = $Complete
        failed        = $Failed
        agents        = $receiptAgents
    } | ConvertTo-Json -Depth 6 | Set-Content -Path $StateFile -Encoding utf8
}
foreach ($ag in $ordered) {
    $idx++
    Write-Host "[$idx/$($ordered.Count)] $($ag.name) ($($ag.slug)) - $($ag.departmentId) [$($ag.phaseTag)]" -ForegroundColor White

    # Ensure skill
    $skillSlug = $ag.skillSlug
    $packageFiles = @(Get-SkillPackageFiles $ag.skillAbsPath)
    $skillRef = $skillSlug

    if ($existingSkills.ContainsKey($skillSlug)) {
        $ex = $existingSkills[$skillSlug]
        $skillRef = if ($ex.key) { $ex.key } else { $skillSlug }
        if ($UpdateExistingSkills -and $SkillMode -eq "managed-api") {
            Write-Host "  [SKILL UPDATE] $skillSlug ($skillRef) - $($packageFiles.Count) Markdown files" -ForegroundColor Yellow
            $sid = if ($ex.id) { $ex.id } else { $skillSlug }
            foreach ($packageFile in $packageFiles) {
                Invoke-PaperclipApi -Method "PATCH" -Path "/api/companies/$CompanyId/skills/$sid/files" -Body @{
                    path           = $packageFile.path
                    content        = $packageFile.content
                    encoding       = "utf8"
                    idempotencyKey = (Get-SkillFileIdempotencyKey $skillSlug $packageFile.path $packageFile.content)
                } | Out-Null
            }
        } else {
            Write-Host "  [SKILL EXISTS] $skillSlug -> $skillRef" -ForegroundColor DarkGray
        }
    } elseif ($SkillMode -eq "import-local") {
        Write-Host "  [SKILL IMPORT] $skillSlug" -ForegroundColor Green
        $imp = Invoke-PaperclipApi -Method "POST" -Path "/api/companies/$CompanyId/skills/import" -Body @{
            source = (Split-Path $ag.skillAbsPath -Parent)
        }
        if ($imp.imported -and $imp.imported.Count -gt 0 -and $imp.imported[0].key) {
            $skillRef = $imp.imported[0].key
        }
    } else {
        Write-Host "  [SKILL CREATE] $skillSlug (Paperclip-managed)" -ForegroundColor Green
        $created = Invoke-PaperclipApi -Method "POST" -Path "/api/companies/$CompanyId/skills" -Body @{
            name        = $ag.name
            slug        = $skillSlug
            description = "MediaBubble role skill for $($ag.name) ($($ag.departmentName))"
        }
        $sid = if ($created.id) { $created.id } else { $skillSlug }
        foreach ($packageFile in $packageFiles) {
            Invoke-PaperclipApi -Method "PATCH" -Path "/api/companies/$CompanyId/skills/$sid/files" -Body @{
                path           = $packageFile.path
                content        = $packageFile.content
                encoding       = "utf8"
                idempotencyKey = (Get-SkillFileIdempotencyKey $skillSlug $packageFile.path $packageFile.content)
            } | Out-Null
        }
        $skillRef = if ($created.key) { $created.key } else { "company/$CompanyId/$skillSlug" }
    }

    # Ensure agent (match by stored slug, else by name)
    $byName = ($ag.name -replace "\s+", "-").ToLowerInvariant()
    if (-not $existingAgents.ContainsKey($ag.slug) -and $existingAgents.ContainsKey($byName)) {
        $existingAgents[$ag.slug] = $existingAgents[$byName]
        if ($existingAgents[$byName].id) { $createdIds[$ag.slug] = $existingAgents[$byName].id }
    }
    if ($existingAgents.ContainsKey($ag.slug)) {
        $exId = $existingAgents[$ag.slug].id
        Write-Host "  [AGENT EXISTS] $($ag.slug) -> $exId" -ForegroundColor DarkGray
        $receiptAgents += [PSCustomObject]@{ slug = $ag.slug; id = $exId; status = "existing"; skillRef = $skillRef }
        Save-Receipt $false $false
        continue
    }

    $parentSlug = Resolve-ManagerSlug $ag.reportsTo $nameToSlug
    $reportsToId = if ($parentSlug -and $createdIds.ContainsKey($parentSlug)) { $createdIds[$parentSlug] } else { $null }
    if ($parentSlug -and -not $reportsToId) {
        throw "Manager '$parentSlug' for '$($ag.slug)' has no Paperclip ID yet. Deploy the manager first."
    }

    $adapterConfig = @{
        provider       = $Provider
        toolsets       = $(if ($RoleToolsets.ContainsKey($ag.slug)) { $RoleToolsets[$ag.slug] } else { "file" })
        # Shared sessions can carry one client's context into another's run. Off by default.
        persistSession = $false
        checkpoints    = $true
        worktreeMode   = ($ag.slug -in @("application-developer", "devops-ai-integration"))
        timeoutSec     = $TimeoutSec
        graceSec       = 10
        quiet          = $true
    }
    if (-not [string]::IsNullOrWhiteSpace($Model)) { $adapterConfig["model"] = $Model }

    $desiredSkills = @($skillRef)
    if ($ag.desiredSkills) {
        foreach ($extraSkill in $ag.desiredSkills) {
            if ($extraSkill -and $extraSkill -ne $ag.skillSlug -and ($desiredSkills -notcontains $extraSkill)) {
                $desiredSkills += $extraSkill
            }
        }
    }

    $payload = @{
        name               = $ag.name
        role               = $(if ($PaperclipRoles.ContainsKey($ag.slug)) { $PaperclipRoles[$ag.slug] } else { "general" })
        metadata           = @{ mediabubbleSlug = $ag.slug }
        title              = $ag.name
        icon               = $(if ($RoleIcons.ContainsKey($ag.agentType)) { $RoleIcons[$ag.agentType] } else { "bot" })
        capabilities       = "$($ag.departmentName): $($ag.departmentMission)"
        desiredSkills      = $desiredSkills
        adapterType        = "hermes_local"
        adapterConfig      = $adapterConfig
        instructionsBundle = @{
            entryFile = "AGENTS.md"
            files     = @{
                # Read as UTF-8 explicitly; Windows PowerShell 5.1 would otherwise misread it.
                "AGENTS.md" = [IO.File]::ReadAllText($ag.entryAbsPath, [Text.Encoding]::UTF8)
                "SOUL.md"   = [IO.File]::ReadAllText($ag.supportingAbsPath, [Text.Encoding]::UTF8)
            }
        }
        runtimeConfig      = @{
            heartbeat = @{
                enabled      = $false
                wakeOnDemand = $true
            }
        }
    }
    if ($reportsToId) { $payload["reportsTo"] = $reportsToId }

    $res = Invoke-PaperclipApi -Method "POST" -Path "/api/companies/$CompanyId/$AgentEndpoint" -Body $payload
    $newId = if ($res.id) { $res.id } elseif ($res.agent -and $res.agent.id) { $res.agent.id } else { "pending-$($ag.slug)" }
    $createdIds[$ag.slug] = $newId
    $status = if ($res.approval) { "pending_approval" } elseif ($DryRun) { "dry_run" } else { "created" }
    Write-Host "  [AGENT $($status.ToUpper())] $($ag.slug) -> $newId (reportsTo: $(if ($parentSlug) { $parentSlug } else { 'Dorgham (owner)' }))" -ForegroundColor Green

    $receiptAgents += [PSCustomObject]@{
        slug          = $ag.slug
        name          = $ag.name
        departmentId  = $ag.departmentId
        id            = $newId
        reportsToSlug = $parentSlug
        reportsToId   = $reportsToId
        skillRef      = $skillRef
        toolsets      = $adapterConfig.toolsets
        status        = $status
    }
    Save-Receipt $false $false
}

Save-Receipt $true $false
Write-Host "`nDeployment complete. State written to: $StateFile" -ForegroundColor Cyan
