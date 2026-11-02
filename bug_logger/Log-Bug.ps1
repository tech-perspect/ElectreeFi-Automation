<#
.SYNOPSIS
    Logs one locally drafted bug (D:\ElectreeFi\Bugs\BUG-XXX_*) to the SharePoint list Portal-Issues-V2.

.EXAMPLE
    pwsh -File Log-Bug.ps1 -BugId 3 -DryRun                          # preview only, nothing sent
    pwsh -File Log-Bug.ps1 -BugId 3                                   # create item + upload attachments
    pwsh -File Log-Bug.ps1 -BugId BUG-003 -AssignedTo dev@techperspect.com

.NOTES
    Requires PowerShell 7 + PnP.PowerShell. Uses the cached sign-in from Get-ListSchema.ps1 (-PersistLogin).
    A bug that is already logged is refused unless -Force is given (that creates a second SharePoint item).
#>
param(
    [Parameter(Mandatory)] [string] $BugId,
    [string] $AssignedTo,
    [switch] $DryRun,
    [switch] $Force,
    [string] $ResultFile   # optional: write a JSON result here (used by the web runner)
)
$ErrorActionPreference = "Stop"

function Write-Result([hashtable] $data) {
    if ($ResultFile) { $data | ConvertTo-Json -Depth 6 | Set-Content -Path $ResultFile -Encoding utf8 }
}
trap {
    Write-Result @{ ok = $false; error = $_.Exception.Message }
    break
}

$config = Get-Content (Join-Path $PSScriptRoot "config.json") -Raw | ConvertFrom-Json
$schema = Get-Content (Join-Path $PSScriptRoot "sharepoint_fields.json") -Raw | ConvertFrom-Json
$sp = $config.sharepoint
$bugsDir = if ($env:ELECTREEFI_BUGS_DIR) { $env:ELECTREEFI_BUGS_DIR } else { $config.bugs_dir }
$python = Join-Path (Split-Path $PSScriptRoot -Parent) "venv\Scripts\python.exe"
$bugtool = Join-Path $PSScriptRoot "bugtool.py"

# ---------------------------------------------------------------- locate bug
$number = [int]($BugId.ToUpper() -replace "[^0-9]", "")
$bugId = "BUG-{0:D3}" -f $number
$indexPath = Join-Path $bugsDir "bugs_index.json"
$entry = (Get-Content $indexPath -Raw | ConvertFrom-Json) | Where-Object bug_id -eq $bugId
if (-not $entry) { throw "$bugId not found in $indexPath" }
$folder = $entry.folder
$bugJsonPath = Join-Path $folder "bug.json"

if ($entry.status -eq "raw" -or -not (Test-Path $bugJsonPath)) {
    throw "$bugId has not been drafted yet (no bug.json). Ask Claude to 'draft bug $number' first."
}
if ($entry.status -eq "discarded") { throw "$bugId is marked discarded." }
if ($entry.status -eq "logged" -and -not $Force) {
    throw "$bugId is already logged as SharePoint item $($entry.sharepoint_item_id). Use -Force to create another item."
}
$bug = Get-Content $bugJsonPath -Raw | ConvertFrom-Json

# ---------------------------------------------------------------- map values
function Get-Choice([string] $key, [string] $value) {
    $internal = $sp.fields.$key
    $field = $schema.fields | Where-Object internal_name -eq $internal
    if ($field.choices -and $value -notin $field.choices) {
        throw "'$value' is not a valid choice for '$($field.title)'. Valid: $($field.choices -join ' | ')"
    }
    return $value
}

$priorityKey = if ($bug.priority) { $bug.priority } else { $config.default_priority }
$priority = $config.priority_choices.$priorityKey
if (-not $priority) { throw "Unknown priority '$priorityKey'. Use one of: $($config.priority_choices.PSObject.Properties.Name -join ', ')" }

$areaAssignee = if ($bug.issue_area) { $config.assignee_by_area.($bug.issue_area) } else { $null }
$assignee = if ($AssignedTo) { $AssignedTo }
    elseif ($bug.assigned_to -and $bug.assigned_to -ne "CONFIRM") { $bug.assigned_to }
    elseif ($areaAssignee) { $areaAssignee }
    else { $config.defaults.assigned_to }
if (-not $assignee -or $assignee -eq "CONFIRM") {
    throw "No 'Assigned To'. Pass -AssignedTo <email> or set defaults.assigned_to in config.json."
}

function Enc([string] $s) { [System.Net.WebUtility]::HtmlEncode($s) }
function List-Html([object[]] $items, [string] $tag) {
    $li = ($items | Where-Object { $_ } | ForEach-Object { "<li>$(Enc $_)</li>" }) -join ""
    return "<$tag>$li</$tag>"
}

$testData = ""
if ($bug.test_data) {
    $testData = ($bug.test_data.PSObject.Properties | ForEach-Object { "<li><b>$(Enc $_.Name):</b> $(Enc ([string]$_.Value))</li>" }) -join ""
}
$attachments = @($bug.attachments | Where-Object { $_ -and (Test-Path (Join-Path $folder $_)) })

$descriptionHtml = @"
<div>
<p>$(Enc $bug.summary)</p>
<p><b>Precondition</b></p>$(List-Html $bug.precondition 'ul')
<p><b>Steps to Reproduce</b></p>$(List-Html $bug.steps 'ol')
$(if ($testData) { "<p><b>Test Data</b></p><ul>$testData</ul>" })
<p><b>Actual Result</b></p><p>$(Enc $bug.actual_result)</p>
<p><b>Expected Result</b></p><p>$(Enc $bug.expected_result)</p>
<p><b>Environment:</b> $(Enc $bug.environment.url) | $(Enc $bug.environment.browser) | Detected $(Enc $bug.environment.detected_at)</p>
<p><b>Attachments:</b> $(Enc ($attachments -join ', '))</p>
</div>
"@

$ref = $bug.automation_ref
$commentsHtml = "<div>Logged from automation: $(Enc $ref.suite_file) :: $(Enc $ref.test_name)<br>" +
    "Local ID: $bugId | Failing step: $(Enc $ref.failing_keyword)<br>" +
    "Technical failure: $(Enc $ref.failure_message)</div>"

$f = $sp.fields
$values = [ordered]@{
    $f.title           = $bug.title
    $f.client_platform = Get-Choice "client_platform" $(if ($bug.client_platform) { $bug.client_platform } else { $config.defaults.client_platform })
    $f.assigned_to     = $assignee
    $f.priority        = Get-Choice "priority" $priority
    $f.instance        = Get-Choice "instance" $bug.instance
    $f.tested_on       = Get-Choice "tested_on" $bug.tested_on
    $f.category        = Get-Choice "category" $(if ($bug.category) { $bug.category } else { $config.defaults.category })
    $f.issue_status    = Get-Choice "issue_status" $(if ($bug.issue_status) { $bug.issue_status } else { $config.defaults.issue_status })
    $f.issue_with      = Get-Choice "issue_with" $(if ($bug.issue_with) { [string]$bug.issue_with } else { $config.defaults.issue_with })
    $f.description     = $descriptionHtml
    $f.comments        = $commentsHtml
}
$versionToFix = if ($bug.version_to_fix) { $bug.version_to_fix } else { $config.defaults.version_to_fix }
if ($versionToFix) { $values[$f.version_to_fix] = Get-Choice "version_to_fix" $versionToFix }
if (-not $bug.title -or $bug.title.Length -gt 255) { throw "Title is empty or longer than 255 characters." }

# ---------------------------------------------------------------- preview
Write-Host "`n$bugId  ->  $($sp.list_title)" -ForegroundColor Cyan
$values.GetEnumerator() | Where-Object { $_.Key -notin @($f.description, $f.comments) } | ForEach-Object {
    $title = ($schema.fields | Where-Object internal_name -eq $_.Key).title
    Write-Host ("  {0,-38} {1}" -f $title, $_.Value)
}
if (-not $versionToFix) { Write-Host ("  {0,-38} {1}" -f "Version on which this has to be done", "(SharePoint default)") }
if ($bug.issue_area) { Write-Host ("  {0,-38} {1}  ({2})" -f "Issue area", $bug.issue_area, $bug.issue_area_reason) }
Write-Host "  Attachments:" ($attachments -join ", ")
if ($entry.duplicate_of) { Write-Host "  NOTE: same failure as $($entry.duplicate_of)" -ForegroundColor Yellow }

if ($DryRun) {
    $previewPath = Join-Path $folder "sharepoint_preview.html"
    "<h2>$(Enc $bug.title)</h2>$descriptionHtml<hr>$commentsHtml" | Set-Content $previewPath -Encoding utf8
    $fieldList = @($values.GetEnumerator() | Where-Object { $_.Key -notin @($f.description, $f.comments) } | ForEach-Object {
        [ordered]@{ field = ($schema.fields | Where-Object internal_name -eq $_.Key).title; value = [string]$_.Value }
    })
    if (-not $versionToFix) { $fieldList += [ordered]@{ field = "Version on which this has to be done"; value = "(SharePoint default)" } }
    Write-Result @{
        ok = $true; dry_run = $true; bug_id = $bugId; fields = $fieldList
        issue_area = $bug.issue_area; issue_area_reason = $bug.issue_area_reason
        classification = $bug.classification; classification_reason = $bug.classification_reason
        duplicate_of = $entry.duplicate_of; attachments = $attachments
        description_html = $descriptionHtml; comments_html = $commentsHtml
    }
    Write-Host "`nDRY RUN - nothing sent. Description preview: $previewPath" -ForegroundColor Yellow
    exit 0
}

# ---------------------------------------------------------------- send
Connect-PnPOnline -Url $sp.site_url -ClientId $sp.client_id -Interactive -PersistLogin
$item = Add-PnPListItem -List $sp.list_title -Values $values
$itemId = $item.Id
$itemUrl = $sp.item_url -replace "\{id\}", $itemId
Write-Host "`nCreated SharePoint item $itemId" -ForegroundColor Green

$failed = @()
foreach ($name in $attachments) {
    try {
        Add-PnPListItemAttachment -List $sp.list_title -Identity $itemId -Path (Join-Path $folder $name) | Out-Null
        Write-Host "  attached $name"
    } catch {
        $failed += $name
        Write-Host "  FAILED to attach ${name}: $($_.Exception.Message)" -ForegroundColor Red
    }
}

# ---------------------------------------------------------------- record locally
$record = [ordered]@{
    bug_id = $bugId; item_id = $itemId; url = $itemUrl; logged_at = (Get-Date).ToString("s")
    assigned_to = $assignee; priority = $priority; attachments = $attachments; failed_attachments = $failed
}
$record | ConvertTo-Json | Set-Content (Join-Path $folder "sharepoint.json") -Encoding utf8
& $python $bugtool set $bugId status=logged "sharepoint_item_id=$itemId" "sharepoint_url=$itemUrl" | Out-Null
Write-Result @{ ok = $true; dry_run = $false; bug_id = $bugId; item_id = $itemId; url = $itemUrl; failed_attachments = $failed }

Write-Host "`n$bugId logged as Issue ID $itemId" -ForegroundColor Green
Write-Host $itemUrl
if ($failed) { Write-Host "Some attachments failed; add them manually: $($failed -join ', ')" -ForegroundColor Yellow; exit 2 }
