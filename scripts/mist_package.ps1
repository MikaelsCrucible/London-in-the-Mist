param([string]$Name='Mist_1',[switch]$NoCompile)
. "$PSScriptRoot\settings.ps1"
if($Name -notmatch '^[a-zA-Z0-9_]+$'){throw 'Invalid build name'}
$Dest=Join-Path $Root "packages\$Name"
$Report=Join-Path $Root "logs\Package_$Name.log"
if(!(Test-Path "$Root\Thames\Saved\Cooked\Windows\Thames\Metadata\DevelopmentAssetRegistry.bin")){throw 'Cooked PlaneWalk assets required.'}
$BuildArgs=@('BuildCookRun',"-project=$Proj",'-NoP4','-utf8output','-unattended','-nocompileeditor','-skipbuildeditor','-platform=Win64','-target=Thames','-clientconfig=Shipping','-ubtargs=-MaxParallelActions=7','-skipcook','-map=/Game/Thames/Maps/PlaneWalk','-cookcultures=en+zh-Hans','-stage','-pak','-iostore','-compressed','-package','-archive',"-archivedirectory=$Dest",'-noSign','-NoDebugInfo','-unversionedcookedcontent')
if(!$NoCompile){$BuildArgs+='-build'}
& "$UE\Build\BatchFiles\RunUAT.bat" @BuildArgs *> $Report
$code=$LASTEXITCODE
if($code){Get-Content $Report|Select-String 'error C|: Error:|error LNK|Exception:|^ERROR|^Error:|^Unable|failed to'|Select-Object -First 8|% Line}
Get-Content $Report -Tail 9
exit $code
