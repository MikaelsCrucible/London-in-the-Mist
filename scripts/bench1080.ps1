param(
    [Parameter(Mandatory)][string]$Run,
    [string]$Stage,
    [switch]$LegacyStreaming,
    [switch]$JsonLights,
    [switch]$FullTrace,
    [switch]$BufferedClips
)
$ErrorActionPreference='Stop'
$flags=@('-THRes=2','-THQuality=0','-THAA=0','-THFG=0','-THSky=3','-THRoute=11',
    '-THAt=208','-THMetres=80','-THSeconds=0','-THVelocity=300','-THWarm=5','-THInterface','-NoShaderWorkerDebug')
if($LegacyStreaming){$flags+='-THLegacyStreaming'}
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
