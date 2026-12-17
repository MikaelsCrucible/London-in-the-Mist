param([switch]$CompileOnly)
. "$PSScriptRoot\settings.ps1"
$vs=Join-Path 'D:\VS2022\Community' 'VC\Auxiliary\Build\vcvars64.bat'
if(!(Test-Path -LiteralPath $vs)){throw "Missing MSVC at $vs"}
if(!(Test-Path -LiteralPath 'build\ThamesGrade.dll') -or (Get-Item scripts\drape.cpp).LastWriteTime -gt (Get-Item build\ThamesGrade.dll).LastWriteTime){
    & cmd.exe /d /c "call ""$vs"" >NUL && cl /nologo /O2 /fp:precise /EHsc /MD /std:c++17 /LD scripts\drape.cpp /Fo:build\drape.obj /Fe:build\ThamesGrade.dll"
    if($LASTEXITCODE -ne 0){exit $LASTEXITCODE}
}
if(!$CompileOnly){ & $Py -B -X utf8 -u "$PSScriptRoot\levels.py" }
