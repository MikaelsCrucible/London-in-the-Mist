# Every segment uses the user-controlled walking code path; these values never
# influence normal play. A wall test is expected to stop outside the structure.
param(
    [Parameter(Mandatory)][string]$Stage,[Parameter(Mandatory)][string]$Tag,
    [string]$Labels='',[int]$Width=1440,[int]$Height=900,[int]$Sky=1,
    [switch]$Third,[switch]$Isolate,[int]$Velocity=0,[ValidatePattern('^[a-zA-Z0-9_-]+$')][string]$PlanName='pedestrian')
. "$PSScriptRoot\settings.ps1"
if($Tag -notmatch '^[a-zA-Z0-9_-]+$'){throw 'Provide a short tag.'}
$Plan=(Get-Content "$Root\analysis\$PlanName.json" -Raw|ConvertFrom-Json).tests
$Items=if($Labels){$Labels.Split(',')}else{$Plan.PSObject.Properties.Name}
$OK=$true
$Rows=foreach($Case in $Items){
    $Test=$Plan.$Case
    if(!$Test){throw "Unknown trial $Case"}
    $Run=$Tag+'_'+$Case
    $Folder="$Root\captures\$Run"
    $V=[int]$Test.velocity
    if($Velocity -gt 0 -and !$Test.barrier){$V=$Velocity}
    $Duration=[Math]::Ceiling($Test.metres*100/$V*1.4)+13+[double]$Test.wait
    $Places=foreach($p in $Test.points){
        [string]::Join(':',[string[]]($p|ForEach-Object {$_.ToString('F4',[Globalization.CultureInfo]::InvariantCulture)}))
    }
    $ArgsUE=@("-THFoot=$($Places -join '+')","-THSeconds=$Duration","-THVelocity=$V",'-THWarm=1.8',"-THSky=$Sky",'-THTrafficQA','-THMotionQA')
    if($Third){$ArgsUE+='-THThird'}else{$ArgsUE+='-THFirst'}
    if($Test.barrier){$ArgsUE+='-THBarrier'}
    if($Test.wait){$ArgsUE+="-THWait=$($Test.wait)"}
    if($Isolate){$ArgsUE+='-THNoYield'}
    if(!(Test-Path "$Folder\finish.json")){
        & "$Root\scripts\trial.ps1" -Stage $Stage -Run $Run -Width $Width -Height $Height @ArgsUE *>&1|Out-File "$Root\logs\$Run.txt"
    }
    $Launch=Get-Content "$Folder\launch.json" -Raw | ConvertFrom-Json
    if($Launch.stage -ne $Stage){throw 'This result belongs to a different package'}
    if(!(Test-Path "$Folder\finish.json")){throw "Unexpected exit for $Run"}
    $F=Get-Content "$Folder\finish.json" -Raw|ConvertFrom-Json
    $Log=Get-Content "$Folder\engine.log"
    $Walk=$Log|Where-Object {$_ -match 'THAMES_FOOT_TEST pass='}|Select-Object -Last 1
    $Priority=$Log|Where-Object {$_ -match 'THAMES_PRIORITY ' }|Select-Object -Last 1
    $Values=@{}
    foreach($line in @($Walk,$Priority)){
        foreach($m in [regex]::Matches([string]$line,'([A-Za-z_]+)=([-0-9.]+)')){$Values[$m.Groups[1].Value]=$m.Groups[2].Value}
    }
    $Pass=($Launch.exitCode -eq 0) -and $F.ok -and ($Values.pass -eq '1') -and ($F.missing_floor -eq 0) -and !$F.flight -and ($Isolate -or ($Values.failed -eq '0'))
    if($Test.wait -and !$Isolate){$Pass=$Pass -and ([int]$Values.yields -gt 0) -and ([double]$Values.stationary_s -gt 1) -and ([double]$Values.headway_cm -gt 0)}
    if(!$Pass){$OK=$false}
    $Outcome=[pscustomobject][ordered]@{
        Run=$Run;Package=$Stage;Pass=$Pass;Found=$F.ground_checks;Missing=$F.missing_floor;Hits=$F.blocked;Metres=$F.walk_m;
        Segment=$F.segment;GuideDist=$Values.away_m;Reached=$Values.reached;Of=$Values.of;Barrier=$Test.barrier;
        Up=$Values.steps_up;Down=$Values.steps_down;Ascent=$Values.rise_m;Descent=$Values.fall_m;
        Yields=$Values.yields;VehicleBlocks=$Values.contacts;InTraffic=$Values.failed;MinClearance=$Values.min_cm;Headway=$Values.headway_cm;Stopped=$Values.stationary_s;Follow=$Values.following
    }
    Write-Host "$Run $Pass $($F.walk_m)m, away=$($Values.away_m)m, hits=$($F.blocked), yields=$($Values.yields)"
    $Outcome
}
$Rows|Export-Csv "$Root\analysis\$Tag.csv" -Encoding utf8
if(!$OK){exit 2}
