# Reads the Portal-Issues-V2 list schema (internal names, types, choices, defaults)
# into sharepoint_fields.json. Requires PowerShell 7 + PnP.PowerShell.
#   pwsh -File Get-ListSchema.ps1
$ErrorActionPreference = "Stop"
$config = Get-Content (Join-Path $PSScriptRoot "config.json") -Raw | ConvertFrom-Json
$sp = $config.sharepoint

# -PersistLogin caches the sign-in so later scripts don't prompt again
Connect-PnPOnline -Url $sp.site_url -ClientId $sp.client_id -Interactive -PersistLogin

$list = Get-PnPList -Identity $sp.list_title
$fields = Get-PnPField -List $list | Where-Object { -not $_.Hidden -and (-not $_.ReadOnlyField -or $_.InternalName -eq "ID") } |
    ForEach-Object {
        [ordered]@{
            title         = $_.Title
            internal_name = $_.InternalName
            type          = $_.TypeAsString
            required      = $_.Required
            default       = $_.DefaultValue
            choices       = if ($_.PSObject.Properties.Name -contains "Choices") { @($_.Choices) } else { $null }
            lookup_list   = if ($_.PSObject.Properties.Name -contains "LookupList") { $_.LookupList } else { $null }
            rich_text     = if ($_.PSObject.Properties.Name -contains "RichText") { $_.RichText } else { $null }
        }
    }

$out = [ordered]@{
    list_title     = $list.Title
    list_id        = $list.Id
    item_count     = $list.ItemCount
    attachments_on = $list.EnableAttachments
    read_at        = (Get-Date).ToString("s")
    fields         = @($fields)
}
$path = Join-Path $PSScriptRoot "sharepoint_fields.json"
$out | ConvertTo-Json -Depth 6 | Set-Content -Path $path -Encoding utf8
Write-Host "Saved $($fields.Count) fields to $path" -ForegroundColor Green
