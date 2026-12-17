$ErrorActionPreference='Stop'
$Root=Split-Path -Parent $PSScriptRoot
$SourceRoot=Join-Path $Root 'Blender'
if ($env:LONDON_BLENDER_ROOT) { $SourceRoot=$env:LONDON_BLENDER_ROOT }
$UE='D:\Unreal\UE_5.8\Engine'
if ($env:LONDON_UE_ENGINE) { $UE=$env:LONDON_UE_ENGINE }
$Proj=Join-Path $Root 'Thames\Thames.uproject'
$Editor=Join-Path $UE 'Binaries\Win64\UnrealEditor-Cmd.exe'
$Py=Join-Path $SourceRoot 'tools\py\python.exe'
$Blend=Join-Path $SourceRoot 'tools\Blender\blender.exe'
$ffmpeg=Join-Path $SourceRoot 'tools\py\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
if ($env:LONDON_PYTHON) { $Py=$env:LONDON_PYTHON }
if ($env:LONDON_BLENDER) { $Blend=$env:LONDON_BLENDER }
foreach ($sub in @('logs','tmp','build')) { $null=New-Item -ItemType Directory -Path (Join-Path $Root $sub) -Force }
$env:PYTHONDONTWRITEBYTECODE='1'
$env:TEMP=Join-Path $Root 'tmp'
$env:TMP=$env:TEMP
$env:DOTNET_CLI_TELEMETRY_OPTOUT='1'
$env:UE_SDKS_ROOT=$null
[Environment]::SetEnvironmentVariable('UE-ZenDataPath',(Join-Path $Root 'build\Zen'),'Process')
[Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',(Join-Path $Root 'build\Cache'),'Process')
$Common=@('-unattended','-NoP4','-NoSplash','-NoLiveCoding','-NoSound','-NoAutoLoadProject','-NoCrashDialog','-NoAnalytics','-culture=en','-NoStartupMovies','-RenderOffscreen','-windowed','-ResX=1104','-ResY=621','-NoShaderWorkerDebug','-NoLogTimes')
Set-Location -LiteralPath $Root


# Keep one graphics job on this adapter. The interactive application has priority.
function Confirm-ThamesGraphicsSlot {
    $other=Get-Process -Name 'Thames','Thames-Win64-Shipping','UnrealEditor','UnrealEditor-Cmd','blender' -ErrorAction SilentlyContinue |
        Where-Object {$_.Name -ne 'blender' -or $_.WorkingSet64 -gt 900MB}
    if($other){ throw 'The graphics adapter is in use by an interactive session or a render. The next test is deferred.' }
}
