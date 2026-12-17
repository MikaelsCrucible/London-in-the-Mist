param([Parameter(Mandatory)][string]$Base,[switch]$RefreshOnly)
. "$PSScriptRoot\settings.ps1"
if($Base -notmatch '^[A-Za-z0-9_-]+$'){throw 'Invalid base'}
$Src=Join-Path $Root "packages\$Base\Windows"
$Dest=Join-Path $Root "packages\Lab_$Base"
if(!(Test-Path -LiteralPath "$Src\Thames.exe")){throw 'Specify a development package'}
if(!(Test-Path -LiteralPath $Dest)){
    if($RefreshOnly){throw 'Make the laboratory once before refreshing.'}
    New-Item -ItemType Directory -Path $Dest|Out-Null
    Copy-Item -LiteralPath $Src -Destination $Dest -Recurse
}
$App=Join-Path $Dest 'Windows\Thames\Binaries\Win64\Thames.exe'
if(!(Test-Path -LiteralPath $App)){throw "Missing $App"}
if(Get-Process -Name Thames -ErrorAction SilentlyContinue|Where-Object {$_.Path -eq $App}){throw 'Lab in use'}
Copy-Item -LiteralPath "$Root\Thames\Binaries\Win64\Thames.exe" -Destination $App -Force
Get-Item -LiteralPath $App|Select-Object Name,Length,LastWriteTime
