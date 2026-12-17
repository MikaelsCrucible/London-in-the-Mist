param([Parameter(Mandatory)][string]$Run,[string]$Profiling='',[string]$Range='')
. "$PSScriptRoot\settings.ps1"
if($Run -notmatch '^[A-Za-z0-9_-]+$'){throw 'Invalid run'}
$Folder=Join-Path $Root "captures\$Run"
$InputFile=Join-Path $Folder 'Thames.utrace'
if(!(Test-Path -LiteralPath $InputFile)){throw 'Missing trace'}
$Task=Join-Path $Folder 'export.timing'
$Log=Join-Path $Folder 'insights.log'
$Lines=@("TimingInsights.ExportThreads $Folder\threads.csv","TimingInsights.ExportTimers $Folder\timers.csv",
"TimingInsights.ExportTimerStatistics $Folder\statistics.csv $Range -sortBy=TotalInclusiveTime",
"TimingInsights.ExportTimerStatistics $Folder\graphics.csv $Range -threads=GPU* -sortBy=TotalInclusiveTime",
"TimingInsights.ExportTimingEvents $Folder\gpu.csv $Range -threads=GPU*",
"TimingInsights.ExportTimingEvents $Folder\thames.csv $Range -timers=Thames_*")
if($Profiling){$Lines+=$Profiling}
$Lines | Set-Content -LiteralPath $Task -Encoding utf8NoBOM
$Flags=@("-OpenTraceFile=$InputFile","-ABSLOG=$Log",'-AutoQuit','-NoUI','-unattended','-nosplash',('-ExecOnAnalysisCompleteCmd="@='+$Task+'"'))
$p=Start-Process -FilePath "$UE\Binaries\Win64\UnrealInsights.exe" -ArgumentList $Flags -WindowStyle Hidden -WorkingDirectory $Folder -PassThru -Wait
if($p.ExitCode -or !(Test-Path "$Folder\statistics.csv")){
    Get-Content -LiteralPath $Log -Tail 14
    throw "Unable to export timing for $Run"
}
Get-ChildItem -LiteralPath $Folder -File -Filter '*.csv' | Select-Object Name,Length
Get-Content "$Folder\threads.csv" -TotalCount 6
Get-Content "$Folder\graphics.csv" -TotalCount 6
