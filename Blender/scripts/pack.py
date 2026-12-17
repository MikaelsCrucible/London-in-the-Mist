"""Create an offline master without changing the production scene, caches or user's startup file."""
import bpy,sys,os,math,hashlib,json,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B=bpy.data;S=bpy.context.scene
def option(k,d):return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
def refresh_text(path,name):
 value=(ROOT/path).read_text(encoding='utf-8-sig')
 t=B.texts.get(name) or B.texts.new(name);t.clear();t.write(value);t.cursor_set(0)
 t.use_module=False
 return t
def main():
 assert S.get('Preview batches') and S.get('Quick view') and B.objects.get('Walk | proxy')
 assert len(json.loads(B.texts['Walk paths.json'].as_string()))==14
 survey=S.get('Landmark pass',0)>=13
 welcome=refresh_text('docs/工程内说明.txt' if survey else ('build/archive12/docs/工程内说明.txt' if (ROOT/'build/archive12/docs/工程内说明.txt').exists() else 'docs/工程内说明.txt'),'00  ·  使用说明  /  Read me')
 panel=refresh_text('scripts/panel.py','London.py')
 refresh_text('scripts/weather.py','Weather.py')
 refresh_text('assets/fonts/OFL.txt','OFL.txt')
 refresh_text('docs/walk/report.json','Walk audit.json')
 refresh_text('assets/cast/cast.json','Figures.json')
 if (ROOT/'docs/来源与许可.md').exists():refresh_text('docs/来源与许可.md','Credits.md')
 refresh_text('docs/camera_near.csv','Camera book.csv')
 # Warm start and a sensible master quality setting for F12 on an 8 GB GPU.
 S.camera=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith('01 |'))
 S.frame_start=1;S.frame_end=1584;S.render.fps=24;S.render.fps_base=1.
 S.frame_set(1);S.use_preview_range=False
 S.render.engine='CYCLES';C=S.cycles;R=S.render
 C.device='GPU';C.samples=192;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_use_gpu=False
 C.use_adaptive_sampling=True;C.adaptive_threshold=.0115;C.adaptive_min_samples=12;C.use_animated_seed=False;C.seed=37
 C.use_auto_tile=True;C.tile_size=2048;C.max_bounces=7;C.diffuse_bounces=2;C.glossy_bounces=3;C.transmission_bounces=4
 C.transparent_max_bounces=9;C.preview_samples=16;C.use_preview_denoising=True;C.preview_denoiser='AUTO'
 R.use_persistent_data=False;R.use_motion_blur=False;R.resolution_x=3840;R.resolution_y=2160;R.resolution_percentage=100
 R.filepath='//exports/Thames_';R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.image_settings.color_depth='16';R.image_settings.compression=26
 S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
 env={};exec(B.texts['Weather.py'].as_string(),env);env['weather'](1)
 S['Study edition']=('13' if survey else '12')+'    /    After the rain   ·   深秋雨歇'
 S['Start here']='Scripting > London.py > Alt + P    /    '+('03_Open_Survey.cmd' if survey else '01_Open_London.cmd')
 S['Units']='1 Blender Unit = 1 metre  ·  X east / Y north / Z AOD   ·   river +1.22 m'
 S['Route notes']='14 itineraries including the three-view traverse. The first 13 share pavements and stairs.'
 S['Lens notes']='1: 17A.2  E530454.6 N180274.1 AOD13.52. Camera 16 uses the same eye position, looking into the river.'
 S['Asset library']='library/ThamesAssets.blend    /    local originals in 98'
 S['Navigation limits']='Baked ground and street obstacles. Traffic, crowds and new edits are outside the collision cache.'
 S['Provenance']='OSM ODbL, Environment Agency 2022 OGL v3, Mint CC0, Poly Haven CC0, UnifrakturMaguntia OFL 1.1'
 if survey:
  S['Provenance']=S['Provenance'].replace('Agency 2022','Agency 2018/20/22')
  S['Photographs']='N > London > Field   ·   7 views solved from open photographs (see Survey cameras.json).'
  refresh_text('logs/wheel-scan.json','Wheel survey.json')
  refresh_text('logs/court-survey.json','Court survey.json')
  S['Survey']=S['Survey'].replace('Agency 2022','Agency 2018/20/22')
  planned=[r['key'] for r in json.loads(B.texts['Survey cameras.json'].as_string()) if r['accepted']]
  placed=[o['Reference'] for o in S.objects if o.type=='CAMERA' and o.get('Reference')]
  assert len(planned)==7 and sorted(planned)==sorted(placed),(planned,placed)
 S['Survey disclaimer']='Artistic reconstruction, mixed sources and dates. Not for survey or navigation.'
 # 8K is deliberately optional at runtime. The 4K world remains the low-memory default.
 sky=B.images.get('kloppenheim_07_puresky_8k.hdr') or B.images.load(str(ROOT/'assets/kloppenheim_07_puresky_8k.hdr'),check_existing=True)
 sky.use_fake_user=True
 small=B.images.get('kloppenheim_07_puresky_hdri.hdr');assert small
 small.use_fake_user=True
 for o in S.objects:
  if o.select_get():o.select_set(False)
 bpy.context.view_layer.objects.active=S.camera
 for screen in B.screens:
  for area in screen.areas:
   v=area.spaces.active
   if area.type=='TEXT_EDITOR':
    v.text=panel;v.show_line_numbers=True;v.show_syntax_highlight=True
   if area.type=='VIEW_3D':
    v.overlay.show_overlays=False;v.show_gizmo=False;v.clip_start=.046;v.clip_end=32000
    v.shading.type='SOLID';v.shading.color_type='MATERIAL';v.shading.show_cavity=False
    v.shading.light='STUDIO';v.shading.show_object_outline=False;v.shading.show_specular_highlight=True
    v.shading.background_type='VIEWPORT';v.shading.background_color=(.254,.311,.39)
    if screen==bpy.context.screen:
     v.show_region_toolbar=False;v.show_region_ui=False
     v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=7;v.region_3d.view_camera_offset=(0,0)
   if area.type=='PROPERTIES' and screen==bpy.context.screen:
    try:v.context='RENDER'
    except (TypeError,ValueError):pass
 bpy.context.view_layer.update()
 assert not B.libraries,[lib.filepath for lib in B.libraries]
 manifest=[]
 for row,items in [('texture',[i for i in B.images if i.source=='FILE']),('font',[f for f in B.fonts if f.filepath!='<builtin>'])]:
  for item in items:
   p=Path(bpy.path.abspath(item.filepath)).resolve()
   assert p.is_file(),p
   manifest.append(dict(kind=row,name=item.name,path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
 print('PACKING',len(manifest),sum(r['bytes'] for r in manifest),flush=True)
 (ROOT/'docs/dependencies.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1),encoding='utf8')
 refresh_text('docs/dependencies.json','Dependencies.json')
 bpy.ops.file.pack_all()
 # Resolve absolute hints such as the optional HDR while the current file is still in build/.
 bpy.ops.file.make_paths_relative()
 for r in manifest:
  item=(B.images if r['kind']=='texture' else B.fonts)[r['name']]
  assert item.packed_file and item.packed_file.size==r['bytes'],r
  assert item.filepath.startswith('//'),(item.name,item.filepath)
 # Store both a root master and a distinct snapshot with properly rebased external hints.
 bpy.context.preferences.filepaths.save_version=0
 for path in option('--dest','versions/S13.blend,Thames_Survey.blend' if survey else 'versions/S12.blend,Thames.blend').split(','):
  target=(ROOT/path).resolve()
  target.relative_to(ROOT)
  if target==Path(B.filepath).resolve():raise RuntimeError('Specify a different destination')
  if target.exists() and '--overwrite' not in sys.argv:raise FileExistsError(target)
  bpy.ops.wm.save_as_mainfile(filepath=str(target),relative_remap=True,compress=True)
  print('SAVED MASTER',target.name,target.stat().st_size,flush=True)
if __name__=='__main__':main()

