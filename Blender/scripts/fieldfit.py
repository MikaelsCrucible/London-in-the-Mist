"""Bundle camera solves and verified, full-frame Cycles studies for local viewing."""
from pathlib import Path
from PIL import Image
import os,sys,json,hashlib,math
root=Path(__file__).resolve().parents[1];os.chdir(root)
text=lambda p:Path(p).read_text(encoding='utf-8-sig')
read=lambda p:json.loads(text(p))
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dimensions(p,expected):
 with Image.open(p) as im:
  im.load();assert list(im.size)==expected,(p,im.size,expected)
notes={
 'Lon9':('金禧桥','Golden Jubilee Bridges','01','hub','金禧桥人行道。照片中轮轴、郡政厅塔顶与钟楼分列两岸。相机解距官方 17A.2 约 21 米，视角更窄。保留工程中 01 号的官方眼位。'),
 'Sight05':('西敏桥','Westminster Bridge','02','shellW','用桥灯判断脚下的桥跨。两种候选相差约一跨。壳牌中心的三条竖边参与了候选取舍，因此这三点另作参照。'),
 'Sight10':('女王步道','The Queen’s Walk','03','central','从南岸侧看桥、钟楼和议会。先用钟塔、旗杆、东钟面和桥栏解相机，再查看中央塔的尖顶。老照片里的沿岸树冠与秋景有别。'),
 'Sight08':('向北三十米','County Hall, riverside','03','central','沿步道向北约 33 米。斜向透视改变了钟面与桥墩的相对位置，中央塔尖仍可独立辨认。'),
 'Sight07':('同岸异时','Across the Thames','03','central','另一位摄影者在相近位置取景。没有用塔尖参与相机解算。两张照片的相机位置相似，可检验重复性。'),
 'Sight09':('从河上望去','River approach','03','central','估算眼位落在河面上方。拍摄平台无法确认。较远的斜角视线给出了第四条塔尖高度约束。'),
 'Court06':('白厅宫苑','Whitehall Court','315','rear','从禧年花园望向两座主亭和国家自由俱乐部。留出的烟道坐标也帮助选定了屋脊的做法。修订后的露台与高层墙体沿进深错开。')}
names={
 'hub':'轮毂外端','shaft':'轴承内端','lantern':'郡政厅尖顶','crown':'铜顶肩部','elizabeth':'伊丽莎白塔','mast':'维多利亚塔旗杆','central':'中央塔尖','east':'东钟面','northFace':'北钟面','xMin':'舱心轨迹左缘','xMax':'舱心轨迹右缘','yMin':'舱心轨迹最高','yMax':'舱心轨迹最低','rimLamp1':'桥灯','hall2':'郡政厅右檐','hall3':'郡政厅左檐','base2':'右侧基座','base3':'左侧基座','shellW':'壳牌中心西角','shellS':'壳牌中心南角','shellE':'壳牌中心东角',
 'court0':'南端屋顶','court1':'主亭南','court2':'主亭北','club':'俱乐部尖顶','bal1':'南侧栏杆','bal2':'北侧栏杆','plinth1':'南拱廊顶','plinth2':'北拱廊顶','rear':'街侧屋脊','clubBand':'八角塔檐',
 **{'parapet%d'%i:'西敏桥栏 %d'%i for i in range(6)},**{'flue%d'%i:'烟道 %d'%i for i in range(1,5)}}
def main():
 entries=read('build/fit_cameras.json')
 refs={row['id']:row for row in read('refs/index.json')}
 records={}
 for ed in ['S11','S13']:
  p=Path('logs/register-'+ed+'.jsonl')
  records[ed]={r['key']:r for r in (json.loads(line) for line in text(p).splitlines() if line)} if p.exists() else {}
 results=[];checks=[];n=0
 for k,(label,en,camera,lead,note) in notes.items():
  r=next(x for x in entries if x['key']==k)
  assert r['accepted'] and (set(r['fit'])|set(r['check']))<=set(names)
  photo=refs[k];assert digest(photo['local'])==photo['sha256']
  dimensions(photo['local'],r['size'])
  renders={};measure=None
  for edition,rec in records.items():
   if k not in rec:continue
   s=rec[k];assert s['edition']==edition and s['key']==k and s['build']==edition+'.blend'
   assert s['readback']['max_pixel_error']<.005
   dimensions(s['src'],r['size'])
   assert digest(s['src'])==s['sha256']
   if measure:
    assert measure==s['physical'],{key:(v,s['physical'][key]) for key,v in measure.items() if v!=s['physical'][key]}
   measure=s['physical'];renders[edition]=s['src'];n+=1
  if '--final' in sys.argv:assert len(renders)==2,(k,renders)
  results.append(dict(**r,label=label,en=en,camera=camera,lead=lead,note=note,photo=photo,renders=renders,physical=measure))
  checks.append(dict(key=k,px=r['size'],source=photo['sha256'],checks=len(r['check']),matched_pair=len(renders)==2,studies=renders))
 others=[r for r in entries if not r['accepted']]
 report=dict(points=names,views=results,refused=others)
 Path('docs/atlas/fits.js').write_text('window.SIGHT='+json.dumps(report,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
 Path('logs/fit-show.json').write_text(json.dumps(checks,ensure_ascii=False,indent=1),encoding='utf8')
 print('Photo registration',len(results),'sources',n,'full gates',len(others),'not used for camera creation')
if __name__=='__main__':main()
