param([string]$Batch='blocks',[string]$CameraIds='230,244,075,262,248,255',[string]$Weather='1,4',[int]$Width=2560,[int]$Samples=64,[switch]$Wide)
. "$PSScriptRoot\settings.ps1"
if($Batch -notmatch '^[A-Za-z0-9_-]+$' -or $CameraIds -notmatch '^\d+(,\d+)*$' -or $Weather -notmatch '^[1-6](,[1-6])*$'){throw "Expected a plain batch identifier and comma separated lens and weather numbers"}
if(Get-Process -Name Thames,Thames-Win64-Shipping,UnrealEditor,UnrealEditor-Cmd,blender -ErrorAction SilentlyContinue){throw 'Reserve the GPU for one job at a time'}
$Source=Join-Path $SourceRoot 'Thames_Survey.blend'
$log=Join-Path $Root "logs\plates_$Batch.log"
$flags=@('--background','--factory-startup','--disable-autoexec',$Source,'--python-exit-code','7','--python',"$Root\scripts\reference.py",'--','--width',"$Width",'--samples',"$Samples",'--shots',$CameraIds,'--skies',$Weather)
if(!$Wide){$flags+='--native'}
& $Blend @flags *> $log
$code=$LASTEXITCODE
Select-String -LiteralPath $log -Pattern '^MAKE |^DONE |^BEGIN |Error:|Traceback'|ForEach-Object {$_.Line}|Select-Object -Last 14
if($code -ne 0){Get-Content $log -Tail 8;exit $code}
$Dir=Join-Path $Root 'reference'
if(!$Wide){$Dir=Join-Path $Dir 'Native'}
foreach($K in $Weather.Split(',')){
 foreach($i in $CameraIds.Split(',')){
    $file=Join-Path $Dir ('W{0}_C{1:D3}' -f $K,[int]$i)
    $ref=Get-Content -LiteralPath "$file.json" -Raw|ConvertFrom-Json
    if($ref.width -ne $Width -or $ref.samples -ne $Samples -or (Get-FileHash -LiteralPath "$file.png").Hash -ne $ref.hash){throw "Reference check failed $file"}
 }
}
