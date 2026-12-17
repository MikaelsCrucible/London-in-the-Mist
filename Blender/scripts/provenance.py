"""Create reproducible asset and survey acknowledgements without external lookups.
Reads the cached provider metadata and hashes the exact files on disk.
"""
from pathlib import Path
import hashlib,os,sys,csv,json,collections
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def read(x):return json.loads(Path(x).read_text(encoding='utf-8-sig'))
def hs(f):return hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
def addtable(outfile,rows):
 with Path(outfile).open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def process():
 deps=read('docs/dependencies.json');files={r['path'] for r in deps}
 models=read('assets/cast/cast.json');actors={r['name']:r for r in models}
 info={**read('source/textures.json'),**read('source/hdris.json')}
 geo=[];cache=[]
 for f in sorted(Path('source/geo').glob('*.zip')):
  if f.name.startswith('survey_'):
   _,year,tile=f.stem.split('_')
   url='https://environment.data.gov.uk/tiles/collections/survey/national_lidar_programme_point_cloud/'+year+'/1/'+tile
   for file in [f,*sorted(Path('source/geo').glob(tile+'_'+year+'_*.laz'))]:
    geo.append(dict(file=file.as_posix(),bytes=file.stat().st_size,sha256=hs(file),provider='Environment Agency • National LIDAR Programme',license='OGL 3.0',url=url))
   continue
  group='dtm' if f.name.startswith('dtm') else 'last_return_dsm'
  url='https://environment.data.gov.uk/tiles/collections/survey/lidar_composite_'+group+'/2022/1/'+f.stem[3:]
  for file in [f,f.with_suffix('.tif')]:
   geo.append(dict(file=file.as_posix(),bytes=file.stat().st_size,sha256=hs(file),provider='Environment Agency',license='OGL 3.0',url=url))
 for file,credit,lic,url in [('London.osm.pbf','© OpenStreetMap contributors','ODbL 1.0','https://download.geofabrik.de/europe/united-kingdom/england/greater-london-latest.osm.pbf'),('uk_os_OSTN15_NTv2_OSGBtoETRS.tif','Ordnance Survey / OSGeo','BSD-2-Clause','https://cdn.proj.org/uk_os_OSTN15_NTv2_OSGBtoETRS.tif')]:
  f=Path('source/geo')/file
  geo.append(dict(file=f.as_posix(),bytes=f.stat().st_size,sha256=hs(f),provider=credit,license=lic,url=url))
 addtable('docs/地理原件.csv',geo)
 table=[];credits={};n=0
 for f in sorted(Path('assets').glob('*.*')):
  name=f.name;code=next((k for k in sorted(info,key=len,reverse=True) if name.startswith(k+'_')),None)
  assert code,name
  raw=read('source/'+code+'.json')
  provider=info[code];authors=' / '.join(provider.get('authors',{}))
  version='8k' if name.endswith('_8k.hdr') else '4k' if name.endswith('.hdr') else '2k'
  key='hdri' if name.endswith('.hdr') else f.stem[len(code)+1:]
  record=raw[key][version][f.suffix[1:]]
  assert record['md5']==hashlib.md5(f.read_bytes()).hexdigest(),name
  url='https://polyhaven.com/a/'+code
  status=f.as_posix() in files
  cache.append(dict(file=f.as_posix(),asset=provider['name'],type=key,resolution=version,by=authors,license='CC0 1.0',in_master=status,source=url,download=record['url'],sha256=hs(f)))
  if status:
   credits[code]=(provider['name'],authors,url)
   n+=1
 addtable('docs/材质与天空.csv',cache)
 cast=[]
 for glb in sorted(Path('assets/cast').glob('*.glb')):
  code=glb.stem
  assert 'CC0' in glb.with_suffix('.html').read_text(encoding='utf8')
  dig=hs(glb)
  if code in actors:assert actors[code]['hash']==dig
  count=sum(('assets/cast/'+code+'_') in p for p in files)
  cast.append(dict(file=glb.as_posix(),by='Mint',license='CC0 1.0',master_textures=count,used='figure' if code in actors else 'test only',url='https://mint.gg/free-3d-models/'+code,sha256=dig))
 addtable('docs/人物源模型.csv',cast)
 print('CREDIT',len(files),len(credits),n,len(geo),len(cache),len(cast),sum(r['master_textures'] for r in cast))
 text="""# 来源与许可

本项目在同一套真实地理坐标中进行艺术重建。下列说明区分数据、照片、现成资产、制作工具和输出作品。各来源链接及本地索引便于追溯。现场的标志、商号和外观只作为街景的一部分出现，未取得品牌背书。

## 城市平面与基准

**© OpenStreetMap contributors** · [版权与数据来源](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

伦敦城市平面来自 [Geofabrik Greater London](https://download.geofabrik.de/europe/united-kingdom/england/greater-london.html)。原始 PBF、抽取的 OSM 几何及相应的派生数据库按 ODbL 1.0 提供。可用 source/geo/London.osm.pbf、source/geo/local.json 和 scripts/extract.py、prepare.py 等重建处理结果。路线图显示署名，主片片尾和作品集保留数据说明。独立发布渲染、影片或数据时请参阅 [OSMF 署名指南](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)。最新下载链接会变动，本项目原件的字节数和 SHA-256 在 [地理原件清单](地理原件.csv)。

**© Environment Agency copyright and/or database right 2018, 2020, 2022. All rights reserved.**

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

采用英国环境署 2022 年组合高程数据的 [1 m 最后回波 DSM](https://environment.data.gov.uk/dataset/9ba4d5ac-d596-445a-9056-dae3ddec0178) 和 [1 m DTM](https://environment.data.gov.uk/dataset/13787b9a-26a4-4775-8523-806d13af58fc)。每种四幅，图号 TQ2575、TQ2580、TQ3075 和 TQ3080。版本年份不等于每一处的航测日期。用于建筑量高、地面起伏和树冠分析。

地标复核采用 [National LIDAR Programme 原始点云](https://environment.data.gov.uk/dataset/2e8d0733-4f43-48b4-9e51-631c25d1b0a9) 的两个相邻分幅。TQ3075 与 TQ3080 各有 2018、2020 两组，压缩文件内标注采集期分别为 2017 年 12 月 7 日至 2018 年 1 月 24 日、2020 年 12 月 12 日。未对回波做平移配准。建筑点位、实测投影和误差统计延用 OGL v3.0。标称分辨率、点密度和单一构件的量测误差须分别看待。两组下载入口保存在 [南幅](../source/geo/westminster-tile.json) 与 [北幅](../source/geo/embankment-tile.json) 的官方服务响应里。

坐标转换格网使用 [OSTN15](https://cdn.proj.org/uk_os_OSTN15_NTv2_OSGBtoETRS.tif)。Derived from work by Ordnance Survey. [BSD 2-Clause](https://opensource.org/license/bsd-2-clause) · [OSGeo 转换说明](https://github.com/OSGeo/PROJ-data/blob/master/uk_os/uk_os_README.txt)。原始 GeoTIFF 保留版权标签。

## 光照和材质

[Poly Haven](https://polyhaven.com/license) 按 CC0 提供资产。保留摄影和材料作者记录。工程使用实拍纯天空 HDR 和米制石材、路面、砖墙及树皮贴图。试验过的其他素材和逐文件校验见 [材质与天空](材质与天空.csv)。漫游中切换蓝调 8K 会使用同一拍摄的较高分辨率版本。

| 工程内来源 | 制作人 |
| --- | --- |
"""
 for k,(name,authors,url) in sorted(credits.items()):text+=f'| [{name}]({url}) | {authors} |\n'
 text+="""
## 人物、字体和资产库

- [Mint 的生活人物库](https://mint.gg/free-3d-models/collection/everyday-people/realistic) 提供 16 名人物的 GLB 源模型，均标注 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。项目对其做了尺度调整、姿势变化、材质和步态处理。另两份车辆 GLB 仅供模型比较。城市中的车辆出自 mobility.py、motorworks.py 等脚本。见 [逐项授权、原件哈希与原页](人物源模型.csv)。
- UnifrakturMaguntia Book 采用 [SIL Open Font License 1.1](../assets/fonts/OFL.txt)。保留字体原文件、版权说明与许可证。Blender 默认 Bfont 随软件提供。
- 伦敦眼、议会大厦、钟楼、桥梁、各街区和设施按公开平面及实景资料独立建模。构件库中的模型在 library/ThamesAssets.blend，原型和材质索引见 [资产清单](../library/inventory.csv)。部分模型保留动画组合所需的旋转轴原点。
- [主工程的打包明细](dependencies.json) 列出所有外部位图和字体的校验值。其余程序材质、节点、关键帧、几何和导航网格直接写入工程。

## 参考影像

[照片索引与逐图许可](参考照片.html) · [署名清单](照片署名.csv) · [机器可读索引](../refs/index.json)

120 条记录对应 119 张不同的 Wikimedia Commons 照片。以原文件或站点缩略版本保存在 refs，按原比例显示。照片和模型分别呈现。它们用于检查比例、色彩、店面、栏杆和轮廓，场景中没有将实景照片贴作假景。每张照片的署名和许可独立保留，包括 CC BY、CC BY-SA、公共领域、CC0 及部分英国政府的 OGL 授权。Hall8 的来源采用 [OGL v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/)，Lon6 采用 [OGL v1.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/)。研究时保存的网页和测绘元数据位于 source，只作出处核对。

## 声音与配乐

[《水线》与声音来源](声音.md) 逐项列出原始录音、作者、来源页与文件校验。乐器单音使用 [Versilian Studios · VSCO 2 CE](https://versilian-studios.com/vsco-community/)，环境采样使用 [BigSoundBank](https://bigsoundbank.com/) 中标注 CC0 的录音。配乐音符和声音编排为本项目编写。可单独获取 [混音](../film/audio/After_Rain.wav)、[环境](../film/audio/Field.wav)、[音乐](../film/audio/Waterline.wav) 和八条分轨。

## 工具

便携版 Blender 的许可文件在 [tools/Blender/license](../tools/Blender/license)，Python 与依赖库的许可随其本地发行包保留。调用 imageio-ffmpeg 提供的程序完成电影编码。软件、照片、数据和字体的许可分别适用。公开分发时建议分离作品文件与本地研究缓存，随同附上对应来源、许可证和必要的数据库说明。
"""
 book=json.loads(Path('refs/index.json').read_text(encoding='utf-8-sig'))
 text=text.replace('120 条记录对应 119 张不同的',f"{len(book)} 条记录对应 {len(set(r['sha256'] for r in book))} 张不同的")
 Path('docs/来源与许可.md').write_text(text,encoding='utf8')
if __name__=='__main__':process()

