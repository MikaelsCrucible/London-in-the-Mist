param(
    [Parameter(Mandatory)][string]$Run,
    [string]$Stage,
    [ValidateSet('Route11','Turns11','Garden15','Across15')][string]$Walk='Route11',
    [string]$UserDir,
    [switch]$LegacyStreaming,
    [switch]$LegacyVegetation,
    [switch]$CellEvents,
    [ValidateSet(0,16,181)][int]$WalkProbe=0,
    [switch]$JsonLights,
    [switch]$FullTrace,
    [switch]$BufferedClips,
    [switch]$VerifyClips
)
$ErrorActionPreference='Stop'
$flags=@('-THRes=2','-THQuality=0','-THAA=0','-THFG=0','-THSky=3',
    '-THSeconds=0','-THWarm=5','-THInterface','-NoShaderWorkerDebug')
if($Walk -ne 'Across15'){$flags+='-THVelocity=300'}
switch($Walk){
    'Route11' {$flags+=@('-THRoute=11','-THAt=208','-THMetres=80')}
    'Turns11' {$flags+=@('-THRoute=11','-THAt=24','-THMetres=354','-THTurns','-THInterval=9')}
    'Garden15' {$flags+=@('-THRoute=15','-THAt=270','-THMetres=109')}
    'Across15' {$flags+=@('-THRoute=15','-THAt=1','-THMetres=740','-THVelocity=450',
        '-THBack=377','-THTurns','-THInterval=13')}
}
if($UserDir){$flags+="-UserDir=$UserDir"}
if($LegacyStreaming){$flags+='-THLegacyStreaming'}
if($WalkProbe -and $LegacyStreaming){throw 'WalkProbe requires staged streaming.'}
if($CellEvents -or $WalkProbe){$flags+='-THCellEvents'}
if($WalkProbe){$flags+="-THWalkProbe=$WalkProbe"}
if($LegacyVegetation){$flags+='-THLegacyVegetation'}
if($VerifyClips -and $BufferedClips){throw 'VerifyClips requires compact storage.'}
if($VerifyClips){$flags+='-THVerifyClips'}
if($BufferedClips){$flags+='-THBufferedClips'}
if($JsonLights){$flags+="-THJsonLights"}
$opts=@{Run=$Run; Width=1920; Height=1080; ParamsUE=$flags}
if($FullTrace){$opts.FullTrace=$true}
if($Stage){$opts.Stage=$Stage}else{$opts.EditorGame=$true}
& "$PSScriptRoot\trial.ps1" @opts
if($LASTEXITCODE){exit $LASTEXITCODE}
$folder=Join-Path (Split-Path $PSScriptRoot) "captures\$Run"
$frames=Import-Csv "$folder\frames.csv" | Where-Object phase -eq 1
if(!$frames -or ($frames | Where-Object { $_.out_x -ne '1920' -or $_.out_y -ne '1080' })){
    throw 'Measured frames must be 1920 x 1080.'
}
