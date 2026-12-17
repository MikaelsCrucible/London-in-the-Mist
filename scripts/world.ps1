param(
    [ValidateSet('pilot','city','basin','boroughs','streets','riverbank','boroughsA','boroughsB','mayfair','chinatown','avenue','parkland','theatre','southwark','arcade','terrace','oxford','tavern','regent','george','georgian','soho','borough','capital','fitzrovia','greatportland','waterloo','southbank','saville','bank','thameswalk','strand2','victoria','meridian','britannia','portland','voyage','marlowe','skylark','wren','haymarket','greenlane','minster','whitehall','horseguards','abbeywalk','countyhall','waterfront','lamplight','chiswick','charing','nightfall','rainstreet','belvedere','gardenwalk','boatwalk','canaletto','icon','bridge','chatham','surrey','anchor','greenwich','southbank2','hungerford','landing','festival','wharves','arcades','mall','villas','churchill','watchtower','victors','brasswork','duke','pennant','college','abbots','cooper','plume','office','regency','walkabout','residence','refectory','grid')][string]$Set='city',
    [Parameter(Mandatory=$true)][string]$MapName,
    [string]$Stage='',[int]$Cores=14,[int]$Jobs=6,
    [ValidateSet('Development','Shipping')][string]$Config='Development',
    [switch]$NoGeometry,[switch]$NoMap,[switch]$MapWithoutRenderer,[switch]$NoHLOD,[switch]$NoCompile,[switch]$FullCook)
. "$PSScriptRoot\settings.ps1"
Confirm-ThamesGraphicsSlot
if($MapName -notmatch '^[A-Za-z0-9_]+$'){throw 'Provide a simple new map name.'}
if(!$NoMap -and (Test-Path -LiteralPath "Thames\Content\Thames\Maps\$MapName.umap")){throw 'Use a new map name to retain the previous level.'}
if($Stage -and (Test-Path -LiteralPath "packages\$Stage\Windows\Thames.exe")){throw 'Use a new build name.'}
if((Get-Process -Name blender -ErrorAction SilentlyContinue|Where-Object {$_.WorkingSet64 -gt 3000MB})){throw "Finish the Cycles job before starting UE."}
if(!(Test-Path -LiteralPath "build\$Set\map.json")){throw "Missing build\$Set\map.json. Use pack.py first."}
function Invoke-ThamesEditorPass {
    param([string]$Key,[string[]]$Flags)
    Write-Output "$(Get-Date -Format s) $Key"
    & "$PSScriptRoot\editor.ps1" $Key @Flags |Out-Null
    $status=$LASTEXITCODE
    $outputFile="logs\$Key.log"
    Select-String -LiteralPath $outputFile -Pattern 'Geometry final|Saved [0-9]+ external|Map .* completed|Pass .* result|Built [0-9]+ HLOD actors|: Error:|Success -|Failure -' |Select-Object -Last 5|ForEach-Object {$_.Line}
    if($status -or !(Select-String -LiteralPath $outputFile -SimpleMatch 'Success - 0 error(s)' -Quiet)){throw "Editor $Key did not finish. See $outputFile."}
}
if(!$NoCompile){
    & "$PSScriptRoot\compile.ps1" -Target ThamesEditor -Jobs $Jobs |Out-Null
    if($LASTEXITCODE){throw 'ThamesEditor compilation failed.'}
}
if(!$NoGeometry){
    Invoke-ThamesEditorPass "Geometry_$MapName" @('-run=SurveyBake','-Pass=Geometry','-AllowCommandletRendering',"-CoreLimit=$Cores","-Set=$Set",'-Budget=326000')
}
if(!$NoMap){
    # Geometry and HLOD keep the full RHI. The optional pass serialises actor packages only.
    $MapRenderer=if($MapWithoutRenderer){'-nullrhi'}else{'-AllowCommandletRendering'}
    Invoke-ThamesEditorPass "Map_$MapName" @('-run=SurveyBake','-Pass=Map',$MapRenderer,"-CoreLimit=$Cores","-Set=$Set","-MapName=$MapName")
}
if(!$NoHLOD){
    Invoke-ThamesEditorPass "HLOD_$MapName" @("/Game/Thames/Maps/$MapName",'-run=WorldPartitionBuilderCommandlet','-Builder=WorldPartitionHLODsBuilder','-AllowCommandletRendering',"-CoreLimit=$Cores",'-SetupHLODs','-BuildHLODs')
}
& "$PSScriptRoot\set_map.ps1" -MapName $MapName -Set $Set -Playable
if($Stage){
    & "$PSScriptRoot\package.ps1" -Stage $Stage -MapName $MapName -Config $Config -Cores $Cores -Jobs $Jobs -Iterate:(!$FullCook)
    if($LASTEXITCODE){throw "Packaging failed. See logs\Package_$Stage.log"}
}
