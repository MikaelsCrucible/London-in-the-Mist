"""Verify the bytes packed in an isolated .blend, independent of all files at previous paths."""
from pathlib import Path
import bpy,sys,hashlib,json,math,collections,datetime
ROOT=Path(__file__).resolve().parents[1];S=bpy.context.scene;B=bpy.data
def arg(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def main():
 kit='--kit' in sys.argv
 report={'file':Path(B.filepath).name,'version':bpy.app.version_string,'isolated':('--isolated' in sys.argv),'links':[l.name for l in B.libraries],'textures':0,'fonts':0,'pack_bytes':0,'independent':0,'live_paths':0,'hash_errors':[],'empty':[]}
 assert not B.libraries
 descriptions={}
 if not kit:
  descriptions={r['name']:r for r in json.loads(B.texts['Dependencies.json'].as_string())}
  assert len(descriptions)==93
 for typ,items in [('textures',[i for i in B.images if i.source=='FILE']),('fonts',[f for f in B.fonts if f.filepath!='<builtin>'])]:
  for item in items:
   report[typ]+=1
   src=Path(bpy.path.abspath(item.filepath))
   if not src.exists():report['independent']+=1
   else:
    report['live_paths']+=1
    if '--isolated' in sys.argv:print('LIVE PATH',item.name,item.filepath,flush=True)
   assert item.packed_file and item.packed_file.size>0,(item.name,src)
   packed=item.packed_file
   payload=packed.data
   if typ=='textures':
    if item.size[0]<1 or item.size[1]<1:report['empty'].append(item.name)
   if len(payload)!=packed.size:report['empty'].append(item.name)
   report['pack_bytes']+=packed.size
   original=descriptions.get(item.name)
   if kit:
    assert Path(item.filepath).name not in ('.','..')
    original=next((k for k in json.loads((ROOT/'docs/dependencies.json').read_text(encoding='utf8')) if k['name']==item.name),None)
    if original is None:
     f=next((p for p in (ROOT/'assets').rglob(Path(item.filepath).name) if p.is_file()),None)
     if f:original=dict(sha256=hashlib.sha256(f.read_bytes()).hexdigest())
   if not original or hashlib.sha256(payload).hexdigest()!=original['sha256']:report['hash_errors'].append(item.name)
 if kit:
  items=[o for objects in [B.objects,B.materials] for o in objects if o.asset_data]
  assets={r['name']:r for r in json.loads((ROOT/'library/index.json').read_text(encoding='utf8'))}
  assert len(assets)==len(items)==450
  bad=[]
  for obj in items:
   r=assets[obj.name]
   if not obj.preview or not obj.preview.image_size[0] or obj.asset_data.catalog_id!=r['catalog']:bad.append(obj.name)
  report.update(assets=len(items),previews_missing=bad,categories=len(set(o.asset_data.catalog_id for o in items)))
  if bad:print('MISSING metadata',bad[:10],flush=True)
 else:
  assert S.render.engine=='CYCLES' and S.view_settings.view_transform=='AgX'
  assert S.render.resolution_x==3840 and S.render.resolution_y==2160 and S.render.image_settings.color_depth=='16'
  assert S.world.name.startswith('1  •') and S.camera.name.startswith('01 |') and S.frame_current==1
  assert len(B.worlds)>=6
  assert S.unit_settings.system=='METRIC' and S.unit_settings.scale_length==1.
  assert len(json.loads(B.texts['Walk paths.json'].as_string()))==14
  assert not any(t.use_module for t in B.texts)
  assert B.objects['Walk | proxy'].users_collection[0].hide_render
  assert len(B.objects['Walk | proxy'].data.polygons)>3000000
  assert not any(bpy.data.texts[q].as_string().strip()!=(ROOT/('scripts/'+p)).read_text(encoding='utf-8-sig').strip() for p,q in [('panel.py','London.py'),('weather.py','Weather.py')])
  for frame in (1,917,1441):
   S.frame_set(frame)
   disabled=[(o.name,f.data_path) for items in (B.objects,B.shape_keys) for o in items if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid]
   assert not disabled,disabled[:3]
  S.frame_set(1)
  report.update(texts=[t.name for t in B.texts],areas=len(B.collections),start=S.camera.name,sky=S.world.name,routes=14,proxy=len(B.objects['Walk | proxy'].data.polygons))
 print('AUDIT',json.dumps(report,ensure_ascii=False),flush=True)
 (ROOT/'logs'/(arg('--tag','Isolated')+'.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
 assert not report['empty'] and not report['hash_errors']
 if '--isolated' in sys.argv:assert report['live_paths']==0,report
 if kit:assert not report['previews_missing']
 print('VALIDATED',report['file'],report['pack_bytes'],flush=True)
main()

