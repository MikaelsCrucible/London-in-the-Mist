"""Assemble a portable local review archive without the large survey downloads."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile

from review import BASE,STUDIO,ROOT,CREDIT,build


def bundle(partial=False):
    sections=build(partial=partial,north=True)
    photos=set()
    for group in sections:
        for view in group['entries']:
            for ref in [view['old'],*view['src'].values()]:
                if ref:
                    photos.add((STUDIO/ref).resolve().relative_to(BASE.resolve()))
    district=Path('bayswater')
    data=[district/name for name in ('SouthKen.blend','route.json','transit.json','manifest.json',
                                    'railways.json','SouthKen.html')]
    data+=[Path('studio/index.html'),Path('studio/map.html')]
    notes=f"""London in the Mist   /   Kensington & Bayswater

解压后打开 studio/index.html，可以在浏览器中对照不同版本。
图册中的地图按钮可跳到机位。选择路线可按里程定位，查看近似动画帧和站内投影。请保留目录结构。页面不需要联网，高清图片使用相对路径。
本包包含 {sum(len(g['entries']) for g in sections)} 个检查机位，含旧版对照在内共 {len(photos)} 张实际渲染。

在 Blender 5.2 中打开 bayswater/SouthKen.blend，贴图已打包。
在时间轴输入图册标注的帧号，按数字小键盘 0 可进入相机视图。
bayswater/route.json 提供四条地面路线与两条站内相机路径的起止帧。
bayswater/transit.json 含五条站内路径和四处站台端点。打开 bayswater/SouthKen.html 可看地理底图。

这是游戏用的独立美术研究。站内高程、商户与街道细节为近似设计，不可用于现实导航。
尚未接入 PlaneWalk。未测量运行时加载和显存。
复现步骤和建筑参考见 KENSINGTON.md，源码在 codex/kensington-map 分支。

{CREDIT}
https://www.openstreetmap.org/copyright
https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
https://polyhaven.com/license
"""
    archive=BASE/'Kensington-Studio.zip'
    pending=archive.with_suffix('.zip.part')
    with ZipFile(pending,'w',compression=ZIP_STORED) as dest:
        for path in [*data,*sorted(photos)]:
            dest.write(BASE/path,path.as_posix())
        dest.write(ROOT/'docs/KENSINGTON.md','KENSINGTON.md')
        dest.writestr('打开说明.txt',notes)
    with ZipFile(pending) as src:
        if src.testzip() is not None:
            raise ValueError('Invalid archive')
        meta=json.loads(src.read('bayswater/route.json'))
        assert 'bayswater' in meta and len(meta['rail'])==2
        assert len(src.namelist())==len(set(src.namelist()))
    pending.replace(archive)
    print(archive,archive.stat().st_size,'bytes')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--partial',action='store_true',help='include only finished views')
    bundle(p.parse_args().partial)
