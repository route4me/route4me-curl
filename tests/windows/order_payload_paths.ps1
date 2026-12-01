$ErrorActionPreference = 'Stop'
$root = Join-Path $PSScriptRoot '..\..'
$examples = @(
    'UseCase\AutomatedPickupItemsFromLocations\add_order.bat'
    'UseCase\AutomatedPickupItemsFromLocations\add_order_to_route.bat'
    'UseCase\ConsolidateOrders\multiple_depot_with_time_window.bat'
)

foreach ($example in $examples) {
    $script = Get-Item -LiteralPath (Join-Path $root $example)
    $command = Get-Content -LiteralPath $script.FullName -Raw
    if ($command -notmatch '(?im)^\s*curl\s+[^\r\n]*?\s-d\s+"@%~dp0([^"]+)"') {
        throw "$example lacks a script-relative JSON payload argument"
    }
    $payload = Join-Path $script.DirectoryName $Matches[1]
    Get-Content -LiteralPath $payload -Raw | ConvertFrom-Json | Out-Null
}
