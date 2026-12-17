param([ValidateSet('Thames','ThamesEditor')][string]$Target='ThamesEditor',[string]$Config='Development',[int]$Jobs=5)
. "$PSScriptRoot\settings.ps1"
$log=Join-Path $Root "logs\compile_$Target.log"
& "$UE\Build\BatchFiles\Build.bat" $Target Win64 $Config "-Project=$Proj" '-WaitMutex' '-NoHotReloadFromIDE' "-MaxParallelActions=$Jobs" '-NoUBA' '-NoUBALocal' *> $log
$code=$LASTEXITCODE
Get-Content -LiteralPath $log -Tail 24
exit $code
