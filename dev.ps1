# Small, bounded developer queries. No UE process starts without an explicit build.
$ErrorActionPreference='Stop'
. (Join-Path $PSScriptRoot 'scripts\settings.ps1')
Push-Location -LiteralPath $PSScriptRoot
try {
    & $Py -B -X utf8 -u scripts\parts\lens.py @args
    if($LASTEXITCODE -ne 0){throw "Module command failed ($LASTEXITCODE)"}
}finally{Pop-Location}
