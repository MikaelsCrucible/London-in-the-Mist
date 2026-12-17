from pathlib import Path
import bpy,sys,os,math
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1];S=bpy.context.scene
out=ROOT/'tests'/'audit'
out.mkdir(parents=True,exist_ok=True)
if '--review-old' in sys.argv:
 def retarget(c,p,t,l):
  o=next(k for k in S.objects if k.type=='CAMERA' and k.name[:len(c)+2]==c+' |')
  o.location=Vector(p)
  o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
  o.data.lens=l
 def wp(x,y,z):return (-37+x*math.cos(-.0184)-y*math.sin(-.0184),-338.32+x*math.sin(-.0184)+y*math.cos(-.0184),10.57-1.82*(x/124.5)**2+z)
 retarget("49",wp(6.545,-10.188,1.816),wp(19,-4.781,2.018),36)
 retarget("116",(61.821,-533.61,9.121),(-191,-506,34.161),24)
 retarget("119",(-166.133,-532.46,60.187),(-236.75,-505.75,66.026),21)
def number(o):return o.name.split(' ')[0]
numbers=sorted([number(o) for o in S.objects if o.type=='CAMERA' and o.name[0].isdigit() and not (out/(number(o)+'.png')).exists()],key=int)
if numbers:
 sys.argv.extend(['--dest','tests/audit','--prefix','','--cams',','.join(numbers)])
 exec(compile((ROOT/'scripts/render.py').read_text(encoding='utf8'),'render.py','exec'))
