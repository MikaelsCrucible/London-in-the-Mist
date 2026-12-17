# Accelerated traversals for floor and shoulder contacts. Not a performance benchmark.
param([string]$Stage='City_01',[string]$Tag='Routes',[int[]]$Paths=@(15,16,13,12,5,1,2,3,4,6,7,8,9,10,11,14),[int]$Speed=1700,[int]$Width=1280,[int]$Height=800)
. "$PSScriptRoot\settings.ps1"
$Length=@((Get-Content "$Root\build\city\Survey\Survey.json" -Raw|ConvertFrom-Json).routes|ForEach-Object {[double]$_.waypoints[-1][0]*.01})
$Length+=@(2001.96,1554.67)
$Pass=$true
$Rows=foreach($i in $Paths){
    $Run='{0}_{1:00}' -f $Tag,$i
    $End=[Math]::Round($Length[$i-1]+.3,2)
    $Timeout=[Math]::Ceiling($End*100/$Speed*1.18)+6
    $Folder="$Root\captures\$Run"
    if(!(Test-Path -LiteralPath "$Folder\finish.json")){
        $ArgsUE=@("-THRoute=$i","-THVelocity=$Speed","-THSeconds=$Timeout","-THMetres=$End",'-THWarm=1.3','-THAudit','-THFirst','-THNoYield')
        & "$Root\scripts\trial.ps1" -Stage $Stage -Run $Run -Width $Width -Height $Height @ArgsUE *>&1 | Out-File "$Root\logs\$Run.txt"
    }
    $d=Get-Content -LiteralPath "$Folder\finish.json" -Raw|ConvertFrom-Json
    $launch=Get-Content -LiteralPath "$Folder\launch.json" -Raw|ConvertFrom-Json
    if($launch.stage -ne $Stage){throw 'Conflicting package stages in results'}
    $C=(Select-String -LiteralPath "$Folder\engine.log" -Pattern 'THAMES_ROUTE_END ').Count
    $ok=$d.ok -and $C -ge 1 -and $d.missing_floor -eq 0 -and $d.blocked -eq 0 -and $launch.exitCode -eq 0
    if(!$ok){$Pass=$false}
    $row=[ordered]@{Run=$Run;Stage=$Stage;Route=$i;Checks=$d.ground_checks;Missing=$d.missing_floor;Blocked=$d.blocked;Metres=$d.walk_m;Ends=$C;Pass=$ok}
    Write-Host ($row|ConvertTo-Json -Compress)
    [pscustomobject]$row
}
$Rows|Export-Csv "$Root\analysis\$Tag.csv" -NoTypeInformation -Encoding utf8
if(!$Pass){exit 2}
