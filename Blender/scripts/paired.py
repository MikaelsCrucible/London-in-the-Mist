"""Accept only same-camera pairs, check both hashes, then prepare bilingual inspection records."""
from pathlib import Path
import json,csv,sys,os,hashlib
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
REFS=[
 ('129','骑兵卫队','Horse Guards',0,'路面标线保持原位。门前的两座拱亭靠近路边，院内的门楼和钟塔退到它们后方，左右两翼由红砖改成浅色石墙。','Hall11'),
 ('130','宴会厅','Banqueting House',0,'先比较底层和二层开窗比例，再看柱身高度、石砌基座和窗上三角与弧形山花的节奏。','Hall1'),
 ('131','向南沿白厅大街','Whitehall',0,'看右侧檐口如何转入侧街，左侧路树和街灯如何遮挡远端塔楼。','Hall9'),
 ('263','向北经过德比巷','Parliament Street',0,'沿议会街逆向看白厅，近处右边的商铺转角和对街入口是检查重点。','District2'),
 ('308','红狮门前','The Red Lion',1,'酒馆位于议会街与德比巷交角。看招牌与灯具的固定方式、灯下投影和门洞内退。','District1'),
 ('309','招牌下的窗','Gold leaf and glass',1,'旧视角正对砖墙。对照玻璃、木框内沿和透过反射看到的酒瓶。',''),
 ('310','拐进德比巷','Derby Gate',1,'从侧巷回望主街。观察临街线脚是否转过墙角，窗灯与侧墙之间有无厚度。','Gate10'),
 ('311','贴墙向北','Along the wall',1,'近端窗洞的内侧面和窗台底下的阴影最能说明厚度。再看较远处的连续窗距。',''),
 ('317','路缘与窗台','The sill',1,'沿同一排窗口再向前走，观察砖石尺度、窗下雨痕、墙脚和接缝。',''),
 ('318','黄铜栏杆','Brass and joinery',1,'窗前的低机位。对照窗台、玻璃后的物件和临街金属饰条。','District1'),
 ('319','吧台内侧','Behind the bar',1,'旧版这里是未做内景的封闭体量，固定机位落在暗处。保留同一位置，检查新版的吧台、灯罩、货架和玻璃瓶。',''),
 ('271','门上的扇形窗','Fanlight over the door',1,'仰视门上的扇形窗和砖石拱券。沿墙向远处看，门套有了进深，玻璃映出阴天的亮面。这张构图没有拍到门槛。','Gate9'),
 ('313','路线一 · 郡政厅','County Hall',2,'面向普通店铺，观察招牌的支承、玻璃反射与室内景深。',''),
 ('314','路线二 · 河畔咖啡座','Festival Hall terrace',2,'比较花箱、桌椅、遮阳棚和玻璃后方的柜台。注意不要把树枝变化当作结构变化。',''),
 ('315','路线三 · 堤岸花园','Victoria Embankment',2,'隔着悬铃木从西岸看对街。观察建筑开间与转角，辨认树冠密度对可见范围的影响。',''),
 ('316','路线四 · 车站旁','Parliament Street',2,'沿人行道看电话亭与车站之间的通道。比较右侧底层窗套、门槛和墙体。',''),
 ('33','西敏地铁站','Westminster station',3,'站口的标识、侧向通道和闸口都有不同进深。地铁站台不在制作范围内。','XWestmi0'),
 ('34','闸门大楼','Portcullis House',3,'桥头回看河岸一侧的办公楼。重点看竖向分格、屋面通风塔、底商与车站的连接。','XPortcu0'),
 ('37','白厅大街中轴','Whitehall',3,'检查纪念碑的台座和路缘，比较两边街墙、屋顶天际线和侧路的开口。','XThe_Ce0'),
 ('44','议会广场','Parliament Square',3,'从广场看路口开敞度、树冠和钟楼。对照远处塔楼与前景人行道的相对尺度。',''),
 ('47','隔着围栏看桥街','Bridge Street',3,'透过近景的栏杆空隙，观察对面办公楼的分层、远端街口和前院。','Yard0'),
 ('240','议会街南端','At the crossing',3,'路口广角可以同时检查转角两面，留意屋顶轮廓、入口以及街道首层的用途。','Gate6'),
 ('247','桥街的窄转角','The narrow corner',3,'原来近旁的楼层有相同的高度和窗框。检查转角处开间、基座和侧巷是否得到区分。','Gate8'),
 ('269','路树下','Below the trees',3,'两次拍摄的路树与石板基本相同。比较靠河的灯具与远处街角，注意砖红屋顶和浅色石材的层次。',''),
 ('39','临河店面','The Queen’s Walk',4,'观察招牌固定位置、石墙分缝和底层商铺之间的关系。近处立柱须跟随弧线。',''),
 ('75','北侧店门','The north doors',4,'从正面看雨棚、招牌下方布光、玻璃和入口。沿着檐口把视线移到侧边。',''),
 ('77','花箱旁','Espresso',4,'从露台细看花箱内的叶片、桌脚、吧台和灯，观察暗部保留了哪些细节。','')]
def table(ver):
 path=Path('logs/streets_'+ver+'.jsonl')
 if not path.exists():return {}
 return {r['view']:r for r in map(json.loads,path.read_text(encoding='utf-8-sig').splitlines())}
def image(r):
 p=Path('tests/pairs')/r['path']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 with Image.open(p) as im:
  assert im.size==tuple(r['physical']['dimensions']) and im.mode=='RGB'
  im.load()
  return np.array(im,dtype='f')
def run():
 a,b=table('A'),table('B');out=[];audit=[]
 c=table('C')
 notes={
  '269':'看挡住路面的前景主干。树根和枝杈重塑为连续的树皮，捡出飘在路面上方的落叶重新贴地。沿岸树木处在原来的坐标。',
  '315':'从同一株悬铃木的枝叶之间，看白厅宫苑退后的拱廊、高窗和双层阳台。两次拍摄的季节与光照固定。',
  '314':'检查悬铃木修枝处和根部的接合，再看树叶透光。咖啡店与桌椅保留摄影版的位置。',
  '313':'树荫下的碎光和落叶位置发生变化。近处店面保持摄影版的建模。'
 }
 poses={r['camera']:r for r in json.loads(Path('docs/poses.json').read_text(encoding='utf-8-sig'))}
 assert len({k for k,*_ in REFS})==len(REFS)
 for key,title,en,group,note,ref in REFS:
  if key not in a or key not in b:continue
  l,r=a[key],b[key]
  assert l['physical']==r['physical'],(key,[(k,v,r['physical'][k]) for k,v in l['physical'].items() if r['physical'][k]!=v])
  src,dst=image(l),image(r)
  p=l['physical']
  centre=[row[3] for row in p['matrix'][:3]]
  assert np.linalg.norm(np.array(centre)-np.array([poses[key][k] for k in ('x','y','aod')]))<.002
  assert p['lens']==poses[key]['lens_mm'] or abs(p['lens']-poses[key]['lens_mm'])<.0001
  info=dict(camera=key,settings_match=True,physical=p,sha_A=l['sha256'],sha_B=r['sha256'],mean_A=round(src.mean().item(),4),mean_B=round(dst.mean().item(),4),std_A=round(src.std().item(),4),std_B=round(dst.std().item(),4),mae=round(np.abs(dst-src).mean().item(),4))
  assert info['std_B']>4.0,(key,info['std_B'])
  if key!='319' and info['std_A']<4:print('Inspect A',key,info['std_A'])
  audit.append(info)
  print('PAIR',key,info['mean_A'],info['mean_B'],info['mae'])
  out.append(dict(key=key,title=title,en=en,group=group,note=note,ref=ref,pose=poses[key],A=l['path'],B=r['path'],ev=round(p['ev'],3)))
  if key in c:
   item=c[key];assert p==item['physical'] and item['scene']=='S13.blend',(key,p,item)
   model=image(item)
   info.update(sha_C=item['sha256'],mae_BC=round(np.abs(dst-model).mean().item(),4))
   assert model.std()>4
   out[-1].update(C=item['path'],noteC=notes.get(key,'相同取景下的测绘修订。'))
   del model
  del src,dst
 if '--final' in sys.argv:assert len(audit)==27
 Path('logs/pairs.json').write_text(json.dumps(audit,ensure_ascii=False,indent=1),encoding='utf8')
 Path('docs/atlas/pairs.js').write_text('window.streetPairs='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
 print('VERIFIED',len(out),'of',len(REFS))
if __name__=='__main__':run()
