"""Make the friend build directly from a clean UE Shipping archive; install only from that ZIP."""
from pathlib import Path
import sys,zipfile,shutil,hashlib,json,os,re
R=Path(__file__).resolve().parents[1]
UE=Path('D:/Unreal/UE_5.8/Engine')
inp=R/'packages'/sys.argv[1]/'Windows'
dist=R/'Release'
dist.mkdir(exist_ok=True)
prefix='London_in_the_Mist_1.0'
title='雾岸伦敦'
exe=title+'.exe'
folder=dist/prefix
archive=dist/(title+'_1.0_Windows_x64.zip')
tmp=archive.with_suffix('.zip.partial')
assert not any(p.exists() for p in [folder,archive,tmp])
assert (inp/'Thames/Binaries/Win64/Thames-Win64-Shipping.exe').is_file()
assert (inp/'Thames/Content/Paks/Thames-Windows.ucas').stat().st_size>3000000000
assert 'LondonSky.bgra' in (inp/'Manifest_UFSFiles_Win64.txt').read_text('utf-8-sig')
files={}
for path in inp.rglob('*'):
    if not path.is_file():continue
    a=path.relative_to(inp)
    if a.parts[0] not in ['Thames','Engine','NOTICES.txt','Thames.exe',exe]:continue
    if 'Saved' in a.parts or 'Development' in a.parts or 'Intermediate' in a.parts:continue
    assert path.suffix.lower() in ['.exe','.pak','.ucas','.utoc','.cur','.bin','.ini','.dll','.txt'],a
    name=exe if a.as_posix()=='Thames.exe' else a.as_posix()
    files[name]=path
assert exe in files and 'NOTICES.txt' in files
files['Support/VC_redist.x64.exe']=UE/'Extras/Redist/en-us/vc_redist.x64.exe'
files['开始游玩.txt']=R/'docs/Mist_Quickstart.txt'
files['Credits/NVIDIA_RTX_SDK_LICENSE.txt']=R/'Thames/Plugins/DLSS/Source/ThirdParty/NGX/LICENSE.txt'
files['Credits/OFL.txt']=Path('D:/伦敦复刻/assets/fonts/OFL.txt')
source=(R/'docs/来源与许可.md').read_text('utf-8-sig')
stock='\n'.join(s for s in source.splitlines() if s.startswith('| ['))
credit="""雾岸伦敦    LONDON IN THE MIST    /    CREDITS

Unreal® Engine
London in the Mist uses Unreal® Engine. Unreal® is a trademark or registered trademark of Epic Games, Inc. in the United States of America and elsewhere.
Unreal® Engine, Copyright 1998 – 2026, Epic Games, Inc. All rights reserved.

NVIDIA RTX™    /    NVIDIA DLSS    /    NVIDIA Reflex
This application uses the NVIDIA DLSS and NGX SDKs and NVIDIA Streamline. NVIDIA, the NVIDIA logo, NVIDIA RTX, DLSS and Reflex are trademarks and/or registered trademarks of NVIDIA Corporation in the United States and other countries.
See NVIDIA_RTX_SDK_LICENSE.txt.

© OpenStreetMap contributors
https://www.openstreetmap.org/copyright
Data made available under the Open Database License (ODbL) 1.0.
https://opendatacommons.org/licenses/odbl/1-0/
London data extract by Geofabrik, https://download.geofabrik.de/europe/united-kingdom/england/greater-london.html

© Environment Agency copyright and/or database right 2018, 2020, 2022. All rights reserved.
Contains public sector information licensed under the Open Government Licence v3.0.
https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
National LIDAR Programme and 2022 composite DSM and DTM. TQ2575, TQ2580, TQ3075, TQ3080.

Characters  ·  Mint, Everyday People (CC0)
https://mint.gg/free-3d-models/collection/everyday-people/realistic
Title lettering is rasterized artwork. The UnifrakturMaguntia licence is included as OFL.txt.
Environmental recordings  ·  BigSoundBank CC0
Instrument samples  ·  Versilian Studios VSCO 2 Community Edition
https://versilian-studios.com/vsco-community/
Materials and skies  ·  Poly Haven, CC0
https://polyhaven.com/license
"""+stock+"""

This independent recreation is not affiliated with the businesses or public institutions shown.
商号及地标用于呈现场景。地图和天气为艺术重建，地点信息仅供游戏内参考。
"""
creditfile=R/'docs/Mist_Credits.txt'
creditfile.write_text(credit,'utf-8-sig')
files['Credits/Credits.txt']=creditfile
licenses=UE/'Source/ThirdParty/Licenses'
for name in ['Freetype2.14.1_License.TXT','libOgg_v1.3.5.LICENSE.txt','libPNG_v1.6.44_License.txt','libvorbis_v1.3.7.LICENSE.txt','MsQuic_License.txt','oneTBB_LICENSE.txt','Onnxruntime_v1.24.1.license','Harfbuzz_v12.2.0.license','ICU_v78.1.license','Zlib_License.txt','OpenSSL_License.txt','openssl_openssl_v3.4.1.license','libjpeg-turbo_License.txt','pcre2_License.txt','libxml2_License.txt','Libsamplerate_License.txt','directx_headers_v1.613.1.license','libFLAC_v1.4.3.LICENSE','TinyXML2_v9.0.0.license']:
    if (licenses/name).is_file():files['Credits/ThirdParty/'+name]=licenses/name
for k,p in files.items():
    assert p.is_file(),p
    assert not re.search('(^|/)(Saved|Config/Windows|Logs|Crashes|Source|Intermediate|Development)/',k)
    assert '\\' not in k and ':' not in k
print('Shipping files',len(files),'bytes',sum(f.stat().st_size for f in files.values()),flush=True)
assert sum(f.stat().st_size for f in files.values())<4200000000
zipfile.ZIP64_LIMIT=0xffffffff
h={}
with zipfile.ZipFile(tmp,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=2,allowZip64=True)as z:
    for name,path in sorted(files.items()):
        info=zipfile.ZipInfo.from_file(path,arcname=prefix+'/'+name)
        info.compress_type=zipfile.ZIP_STORED if path.suffix in {'.pak','.ucas'}else zipfile.ZIP_DEFLATED
        info._compresslevel=2
        digest=hashlib.sha256()
        with path.open('rb')as src,z.open(info,'w')as dest:
            while chunk:=src.read(4<<20):digest.update(chunk);dest.write(chunk)
        h[name]=digest.hexdigest()
print('ZIP bytes',tmp.stat().st_size,flush=True)
with zipfile.ZipFile(tmp,'r')as z:
    assert len(z.infolist())==len(h)
    for item in z.infolist():
        assert item.filename.startswith(prefix+'/')
        name=item.filename.split('/',1)[1]
        assert name in files
        out=folder/name
        out.parent.mkdir(exist_ok=True,parents=True)
        value=hashlib.sha256()
        with z.open(item)as src,out.open('xb')as sink:
            while chunk:=src.read(4<<20):value.update(chunk);sink.write(chunk)
        assert value.hexdigest()==h[name],name
assert (folder/exe).is_file()
with tmp.open('rb')as f:
    hashzip=hashlib.sha256()
    while chunk:=f.read(8<<20):hashzip.update(chunk)
tmp.rename(archive)
archive.with_suffix('.sha256').write_text(hashzip.hexdigest()+'  '+archive.name+'\n',encoding='utf-8')
meta={'name':title,'build':'1.0','target':'Windows Shipping','scene':'City_62 / PlaneWalk','archive':str(archive),'bytes':archive.stat().st_size,'sha256':hashzip.hexdigest(),'files':h}
(inp.parent/'build.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),'utf8')
print('Extracted. Verified matching CRC, SHA-256 for',len(h),'files.',hashzip.hexdigest(),flush=True)
