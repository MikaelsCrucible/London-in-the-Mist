param([string]$Log='Forge',[Parameter(ValueFromRemainingArguments=$true)] [string[]]$UEArgs)
. "$PSScriptRoot\settings.ps1"
Confirm-ThamesGraphicsSlot
$file="$Root\logs\$Log.log"
& $Editor $Proj @Common "-abslog=$file" '-stdout' '-FullStdOutLogOutput' @UEArgs *> "$Root\logs\stdout_$Log.log"
$code=$LASTEXITCODE
if(Test-Path -LiteralPath $file) {Get-Content -LiteralPath $file -Tail 16 | Select-Object -Last 16}
else {Get-Content -LiteralPath "$Root\logs\stdout_$Log.log" -Tail 8}
exit $code
