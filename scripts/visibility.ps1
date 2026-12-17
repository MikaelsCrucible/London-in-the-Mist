param([int]$Samples=28,[int]$Jobs=13,[switch]$Rebuild,[switch]$CompileOnly,[switch]$Quick,[switch]$Contact)
. "$PSScriptRoot\settings.ps1"
$vs=Join-Path 'D:\VS2022\Community' 'VC\Auxiliary\Build\vcvars64.bat'
$e=Join-Path $UE 'Source\ThirdParty\Intel\Embree\Deploy\embree-4.3.3'
if(!(Test-Path -LiteralPath $vs)){throw "MSVC missing at $vs"}
if($Contact){
    & cmd.exe /d /c "call ""$vs"" >NUL && cl /nologo /O2 /fp:fast /EHsc /MD /std:c++17 /LD /I""$e\include"" scripts\contact.cpp /Fo:build\contact.obj /Fe:build\ThamesTrace.dll /link /LIBPATH:""$e\VS2015\x64\lib"" embree4.lib"
    exit $LASTEXITCODE
}
if($Rebuild -or !(Test-Path -LiteralPath 'build\ThamesAO.dll') -or (Get-Item scripts\visibility.cpp).LastWriteTime -gt (Get-Item build\ThamesAO.dll).LastWriteTime){
    & cmd.exe /d /c "call ""$vs"" >NUL && cl /nologo /O2 /fp:fast /EHsc /MD /std:c++17 /LD /I""$e\include"" scripts\visibility.cpp /Fo:build\visibility.obj /Fe:build\ThamesAO.dll /link /LIBPATH:""$e\VS2015\x64\lib"" embree4.lib"
    if($LASTEXITCODE -ne 0){exit $LASTEXITCODE}
}
if($CompileOnly){exit 0}
$Opts=@('-B','-X','utf8','-u',"$PSScriptRoot\visibility.py",$Samples,$Jobs)
if($Quick){$Opts+='--probe'}
& $Py @Opts
exit $LASTEXITCODE
