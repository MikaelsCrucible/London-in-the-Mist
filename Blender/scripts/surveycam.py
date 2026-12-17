"""Transfer the fitted photographic poses to the Blender pinhole camera.
No photograph is projected into the scene. No compositing nodes or background images are used.
"""
from pathlib import Path
import bpy,json,math
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view
ROOT=Path(__file__).resolve().parents[1]
VIEWS={'Lon9':'Golden Jubilee Bridge','Sight05':'Westminster Bridge','Sight10':'Queen’s Walk  I','Sight08':'Queen’s Walk  II','Sight07':'Queen’s Walk  III','Sight09':'Charing Cross reach','Court06':'Whitehall Court'}
def readings():
 src=bpy.data.texts.get('Survey cameras.json')
 rows=json.loads(src.as_string() if src else (ROOT/'build/fit_cameras.json').read_text(encoding='utf-8-sig'))
 return [r for r in rows if r['accepted']]
def create():
 B=bpy.data;S=bpy.context.scene
 group='00s   Field photography'
 if not B.collections.get(group):
  c=B.collections.new(group);S.collection.children.link(c)
 else:c=B.collections[group]
 src=B.texts.get('Survey cameras.json')
 if not src:
  src=B.texts.new('Survey cameras.json');src.write((ROOT/'build/fit_cameras.json').read_text(encoding='utf8'));src.cursor_set(0)
 for row in readings():
  k=row['key'];name='REF · '+k+'   /   '+VIEWS[k]
  if B.objects.get(name):continue
  cam=B.objects.new(name,B.cameras.new(name));c.objects.link(cam);d=cam.data
  d.clip_start=.044;d.clip_end=32000;d.display_size=.386
  d.lens=row['pose'][6];d.sensor_fit='HORIZONTAL';d.sensor_width=36.
  mat=Matrix(row['matrix']);mat[2].negate()
  mat=mat.transposed().to_4x4();mat.translation=row['origin']
  cam.matrix_world=mat
  cam['Survey fixed']=True;cam['Reference']=k;cam['Source pixels']=row['size']
  cam['Fit px']=round(row['rmse_fit'],3);cam['Additional points px']=round(row['rmse_check'],3)
  cam['Photograph']='refs/'+k+'.jpg  ·  credits in docs/照片署名.csv'
  cam['Scope']='Estimated perspective pose, source format. Landmark geometry unchanged.'
 bpy.context.view_layer.update()
 return {o['Reference']:o for o in c.objects if o.get('Reference') and o.type=='CAMERA'}
def verify(cam,row):
 S=bpy.context.scene
 w,h=row['size'];p=Vector(row['origin'])
 right,up,dir=map(Vector,row['matrix']);lens=row['pose'][6]
 offset=(cam.matrix_world.translation-p).length
 assert offset<.001,(cam.name,offset)
 assert [S.render.resolution_x,S.render.resolution_y]==[w,h]
 test=[]
 for u in (.022,.5,.717,.968):
  for v in (.056,.397,.826,.933):
   for dist in [30.,895.]:
    world=p+(dir+right*((u-.5)*36/lens)+up*((.5-v)*36*h/(w*lens)))*dist
    x,y,z=world_to_camera_view(S,cam,world)
    test.append(math.hypot((x-u)*w,(1-y-v)*h));assert z>0
 assert max(test)<.005,(cam.name,max(test))
 return {'name':cam.name,'source_px':row['size'],'rays':len(test),'max_pixel_error':max(test),'origin_error_m':offset}
def check():
 S=bpy.context.scene;R=S.render;old=(R.resolution_x,R.resolution_y)
 cameras=create();logs=[]
 try:
  for row in readings():
   R.resolution_x,R.resolution_y=row['size']
   logs.append(verify(cameras[row['key']],row))
 finally:R.resolution_x,R.resolution_y=old
 print('POSES',len(logs),'projection max px',max(l['max_pixel_error'] for l in logs),flush=True)
 return logs
if __name__=='__main__':
 (ROOT/'logs/pose-readback.json').write_text(json.dumps(check(),indent=2,ensure_ascii=False),encoding='utf8')

