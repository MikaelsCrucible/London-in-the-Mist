"""Collect native object assets from S11. The output only stores the selected assets and their dependencies.
Run in Blender background on S11.blend. Follow with showroom.py on an empty file.
"""
from pathlib import Path
import bpy,os,sys,re,uuid,collections,json,math
from mathutils import Matrix,Vector
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
CAT={
'01':'01 · 桥梁与河运 / Crossings and boats',
'02':'02 · 城市街具 / Street furniture',
'03':'03 · 公交与车辆 / Transport',
'04':'04 · 酒馆与露台 / Terrace and pub',
'05':'05 · 人物与衣着 / Londoners',
'06':'06 · 动作与装配零件 / Rig parts',
'07':'07 · 花园和行道树 / Trees and gardens',
'08':'08 · 哥特式构件 / Gothic',
'09':'09 · 历史立面 / Street architecture',
'10':'10 · 窗系列 / Windows',
'11':'11 · 工程与机械 / Engineering',
'12':'12 · 砖石 / Stone and brick',
'13':'13 · 金属和涂料 / Metals and paint',
'14':'14 · 道路与室内 / Paving and finishes'}
CAT={k:v.replace(' / ','   ·   ') for k,v in CAT.items()}
MATS={'12':'Anston|Anston light|Anston smoke|Portland|Bath|Ashlar|Stone|Limestone grey|Brick|Brick red|Concrete|Repoint|Aberdeen granite|Stock|Cut stone|Fired tile|Dressed|Civic cream|Slate|Face stone',
'13':'Alloy|Black bronze|Blue steel|Bronze|Bell metal|Bridge blue|Corten|Cable|Gilt|Old gilt|New gilt|Goldleaf|Gunmetal|Roof lead|Tarnished copper|Tarred iron|Verdigris|Zinc|Steel|Wrought|Patinated|Verde|Bus red|Cab blue',
'14':'Road|Pavement|Setts|Reinstated|Trackbed|Wayline|Concrete flags|Bark|Oak|Old oak|Teak|Walnut|Leather hide|Linen|Waxed wood|Red moquette|Bar tiles|Hearth|Glints|Enamel|Porcelain|Ceramic|Crown glass|Laminated|Lantern red|Wool seat|Table green'}
ROOTID=uuid.UUID('26943642-a855-5ad6-a728-6cac50d05503')
def uid(k):return str(uuid.uuid5(ROOTID,k))
def classify(name):
 if name.startswith('Fenestration'):return '10'
 if name.startswith(('Observer','Pace','Londoner','Umbrella','EOS')):return '05'
 if '• live' in name or name.startswith(('Axle','Riding','Denim','Pedal','Black tip','700c','Commuter')):return '06'
 if name.startswith(('London cab','Saloon','New London','Networker','Hybrid')):return '03'
 if name.startswith(('Garden','Platanus','Late seed','Border','New Palace Yard','Trough','Larus')):return '07'
 if name.startswith(('Bistro','House pour','Open shade','Stowed shade','Fold')):return '04'
 if name.startswith(('Butler','Embankment','River ','Lifebuoy')):return '01'
 if name.startswith(('Elizabeth','Hour pointer','Minute pointer')):return '08'
 if name.startswith(('Treasury','Brydon','Scott','Archer','Vincent','Young','Richmond','New Scotland')):return '09'
 if name.startswith(('Rain curtains','Union flag')):return '11'
 return '02'
def export():
 out=ROOT/'library';out.mkdir(exist_ok=True)
 cats=['# Asset catalog definition file for Blender','VERSION 1','',f'{uid("base")}:Thames:Thames']
 for k,v in CAT.items():cats.append(f'{uid(k)}:Thames/{v}:{v}')
 (out/'blender_assets.cats.txt').write_text('\n'.join(cats)+'\n',encoding='utf8')
 src=B.collections['98   PARTS • edit originals']
 idx=[];blocks=set()
 def mark(obj,k,origin,src_name):
  tag=CAT[k]
  obj.asset_mark()
  d=obj.asset_data
  d.catalog_id=uid(k)
  d.author='Thames  /  London scene study'
  portrait=k=='05' and src_name.startswith(('Londoner','Pace','Observer'))
  if portrait:d.author='Mint  /  Thames'
  d.description=tag+'   •   '+origin+'   •   metric   •   '+src_name
  if hasattr(d,'copyright'):d.copyright=('Includes figure from Mint, CC0. ' if portrait else '')+'Textured in part with Poly Haven CC0 materials.'
  for t in ['London','metric',tag.split(' · ')[1].strip(),tag.split(' · ')[-1].strip()]:
   if not d.tags.get(t):d.tags.new(t)
  obj['Thames category']=k;obj['Thames source']=src_name
  blocks.add(obj)
  idx.append(dict(kind='model' if isinstance(obj,bpy.types.Object) else 'material',name=obj.name,source=src_name,category=k,group=tag,origin=origin))
 def component(o,k=None,name=None,origin='original local pivot'):
  v=o.copy();v.animation_data_clear();v.parent=None;v.constraints.clear();v.matrix_world=Matrix.Identity(4)
  v.hide_render=False;v.hide_viewport=False;v.hide_select=False
  if v.data.shape_keys:
   v.data=v.data.copy()
   v.data.shape_keys.animation_data_clear()
  if name:v.name='TH · '+name
  else:v.name='TH · '+o.name
  mark(v,k or classify(o.name),origin,o.name)
  return v
 for o in sorted(src.objects,key=lambda o:o.name):
  if o.type=='MESH' and o.data.polygons:component(o)
 def find(c,p):
  return sorted([o for group in B.collections if group.name.startswith(c+' ') for o in group.objects if o.type=='MESH' and o.name.startswith(p)],key=lambda o:o.name)
 for prefix,category,name in [('Barry • triple lantern','01','Westminster Bridge • Barry lantern'),('Trefoil panel','01','Westminster Bridge • trefoil bay')]:
  component(find('21',prefix)[0],category,name)
 for prefix in ['River service','Excursion']:
  source=next(o for o in find('71',prefix) if 'hull' in o.name)
  component(source,'01',prefix+' • waterline hull','local waterline')
 component(find('71','Fairway • buoy')[0],'01','Thames • mooring buoy','local waterline')
 for i in range(11):
  pick=next(o for o in find('52','Perpendicular bay') if re.search('• '+str(i)+'($|[.])',o.name))
  component(pick,'08','Palace • river elevation %02d'%(i+1),'base of bay')
 component(find('52','Thames • projecting pavilion')[0],'08','Palace • river pavilion','base of bay')
 component(find('51','Dial • 7 m')[0],'08','Elizabeth • dial face','hand axis')
 for key in ['Capsule','Car fittings']:
  component(find('43',key)[0],'11','Wheel • '+key,'capsule bearing')
 for k,names in MATS.items():
  for name in names.split('|'):
   assert B.materials.get(name),name
   mark(B.materials[name],k,'shader',name)
 print('CATALOG',collections.Counter(r['category'] for r in idx),len(blocks),flush=True)
 (ROOT/'build'/'kit.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2),encoding='utf8')
 B.libraries.write(str(ROOT/'build/shelf.blend'),blocks,path_remap='RELATIVE_ALL',fake_user=True,compress=True)
 print('SHELF exported',flush=True)
export()

