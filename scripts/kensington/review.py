"""Build a local gallery of actual studio renders and a smaller portable review set."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'build/kensington'
STUDIO=BASE/'studio'
SECTIONS={
    'imperial':('Imperial College London','帝国理工',[
        ('Arrival','Exhibition Road · 正门南侧'),('Entrance','Imperial College · 正门'),
        ('Frames','列柱与车架'),('Portico','旋转门与门廊'),('Atrium','商学院玻璃中庭'),
        ('Northbound','Exhibition Road · 向北'),('Campus','校园鸟瞰'),('Lawn','Queen’s Lawn'),
        ('TowerSteps','Queen’s Tower · 塔下'),('Quad','Sherfield · 草坪北侧'),
        ('Library','Abdus Salam Library'),('ReadingRoom','图书馆东立面')]),
    'station':('South Kensington','街区',[
        ('Station','Thurloe Street · 北口'),('Ironwork','拱廊铁艺'),('Thurloe','Thurloe Street'),
        ('Books','街角书店'),('Westbound','沿街向西'),('Crescent','街角与入口'),
        ('Pelham','Pelham Street · 南口'),('Faience','旧站房红釉砖'),('Arcade','玻璃顶拱廊')]),
    'underground':('South Kensington Station','站内',[
        ('ToTrains','拱廊下行楼梯'),('TicketHall','售票厅'),('Barriers','检票闸机'),
        ('Subsurface','前往浅层站台'),('Island','District 与 Circle · 岛式站台'),
        ('Canopy','雨棚与钟'),('Escalator','前往 Piccadilly 线'),('LowerHall','下层联络厅'),
        ('Piccadilly','Piccadilly · 3 号站台'),('Platform4','Piccadilly · 4 号站台')]),
    'garden':('Kensington Gardens','花园',[
        ('Memorial','Albert Memorial'),('Gilding','浮雕与栏杆'),('Finial','塔尖与华盖'),
        ('Lancaster','Lancaster Walk'),('Pond','Round Pond'),('LakeEdge','湖滨'),
        ('Waterfowl','水面与天鹅'),('Palace','肯辛顿宫'),('EastFront','东立面'),
        ('Bridge','Serpentine Bridge'),('Crossing','桥上步道'),('Serpentine','湖面鸟瞰'),
        ('Gardens','Kensington Gardens · 全景')]),
    'north':('Bayswater','北区',[
        ('Queensway','Queensway 站'),('Corner','Bayswater Road 路口'),('HighStreet','Queensway 向北'),
        ('Bayswater','Bayswater 站'),('Zebra','斑马线与雨棚'),('Parade','沿街商铺'),
        ('Whiteleys','Whiteleys 转角'),('Cupola','圆顶与柱廊'),('Westbourne','Westbourne Grove'),
        ('Porchester','Porchester Hall'),('Moscow','Moscow Road · St Sophia'),('W2','街区鸟瞰')])
}
KEEP={'Arrival','Entrance','Lawn','Library','Campus','Station','Thurloe','Arcade','Pelham',
      'TicketHall','Piccadilly','Island','Escalator','Memorial','Bridge','Waterfowl','Palace','Pond',
      'Bayswater','Queensway','Whiteleys','Parade','Porchester'}
NIGHT={'Bayswater','Queensway','Whiteleys','Parade','Corner'}
CREDIT='© OpenStreetMap contributors (ODbL 1.0) · © Environment Agency copyright and/or database right 2022 (OGL v3.0) · OSTN15 derived from Ordnance Survey · Poly Haven CC0'


def previous(name):
    for folder in ('walk','gardens'):
        old=BASE/folder/(name+'.png')
        if old.exists():
            return old


def export_image(source,dest,small):
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists() or source.stat().st_mtime>dest.stat().st_mtime:
        if small:
            subprocess.run(['sips','-Z','1280','-s','format','jpeg','-s','formatOptions','84',
                            str(source),'--out',str(dest)],check=True,stdout=subprocess.DEVNULL)
        else:
            shutil.copyfile(source,dest)


def assets(section,name,small=False):
    modes=['cloud'] if section=='underground' else ['sun','cloud','dusk']
    if small and section!='underground':
        modes=['sun' if section=='garden' else 'cloud','dusk']
    if section=='north':
        modes=['cloud','dusk'] if name in NIGHT else ['cloud']
    if small and name not in {'Arrival','Entrance','Lawn','Station','Arcade','Memorial','Bayswater','Queensway'}:
        modes=modes[:1]
    folder=BASE/'bayswater' if section=='north' else STUDIO
    return {mode: folder/section/f'{name}-{mode}.png' for mode in modes}


def map_page(scene,sections,out):
    # Reuse the survey vector payload. The gallery runs entirely from file:// URLs.
    start='const [info,raw]='
    text=(scene/'SouthKen.html').read_text('utf-8')
    payload=text.partition(start)[2].lstrip()
    # Parse and escape again since the vector source contains user-contributed labels.
    source,_=json.JSONDecoder().raw_decode(payload)
    route=json.loads((scene/'route.json').read_text())
    colors={'park':'#367543','imperial':'#97482a','bayswater':'#b4466c'}
    paths=[(route['path'],'#2673a8')]
    paths.extend((route[key]['path'],color) for key,color in colors.items() if key in route)
    areas={'imperial':0,'station':1,'underground':1,'garden':5,'north':7}
    points=[]
    for section in sections:
        group=section['id']
        for view in section['entries']:
            points.append(dict(name=view['name'],label=view['label'],area=section['tag'],
                               sky=next(iter(view['src'])),rail=group=='underground',
                               frame=view['frame'],xy=view['xy'],group=areas[group]))
    def safe(data):
        return json.dumps(data,ensure_ascii=False,separators=(',',':'),allow_nan=False).replace('<',r'\u003c')
    html=Path(__file__).with_name('map.html').read_text('utf-8')
    body=html.replace('const tour=null;','const tour='+safe(dict(views=points,paths=paths))+';')
    (out/'map.html').write_text(body.replace('__DATA__',safe(source)),encoding='utf-8')


def build(small=False,partial=False,north=False):
    out=ROOT/'docs/kensington' if small else STUDIO
    out.mkdir(parents=True,exist_ok=True)
    scene=BASE/'bayswater' if north else STUDIO
    views={v['name']:v for v in json.loads((scene/'route.json').read_text())['views']}
    sections=[]
    total=0
    for key,(title,tab,rows) in SECTIONS.items():
        if key=='north' and not north:
            continue
        entries=[]
        for name,label in rows:
            if small and name not in KEEP:
                continue
            files=assets(key,name,small)
            sources={}
            for mode,path in files.items():
                if not path.exists():
                    if partial:
                        continue
                    raise FileNotFoundError(path)
                if small:
                    dest=out/'plates'/(path.stem+'.jpg')
                    export_image(path,dest,True)
                    path=dest
                if key=='north' and not small:
                    sources[mode]='../bayswater/north/'+path.name
                else:
                    sources[mode]=path.relative_to(out).as_posix()
            if not sources:
                continue
            old=previous(name)
            before=None
            if old:
                dest=out/('plates' if small else 'previous')/(name+('-before.jpg' if small else '.png'))
                export_image(old,dest,small)
                before=dest.relative_to(out).as_posix()
            total+=len(sources)
            entries.append(dict(label=label,src=sources,old=before,**views[name]))
        if entries:
            sections.append(dict(label=title,tag=tab,id=key,entries=entries))
    if not sections:
        raise ValueError('No rendered views found')
    template=Path(__file__).with_name('studio.html').read_text('utf-8')
    html=template.replace('__SECTIONS__',json.dumps(sections,ensure_ascii=False,separators=(',',':')))
    html=html.replace('__CREDIT__',CREDIT).replace('__SIZE__','1280 × 800' if small else '1920 × 1200')
    if not small:
        map_page(scene,sections,out)
        html=html.replace('id="locate" hidden','id="locate"')
    (out/'index.html').write_text(html,encoding='utf-8')
    print(out/'index.html',sum(len(s['entries']) for s in sections),'views,',total,'plates')
    return sections


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--review',action='store_true',help='also write reduced images to docs/kensington on macOS')
    p.add_argument('--partial',action='store_true',help='preview finished local images during a render')
    p.add_argument('--bayswater',action='store_true',help='use the extended camera timeline and W2 views')
    args=p.parse_args()
    if args.partial and args.review:
        p.error('Only full verified sets should be published')
    if args.review:
        build(small=True,north=args.bayswater)
    build(partial=args.partial or args.review,north=args.bayswater)
