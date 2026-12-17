from pathlib import Path
import bpy,sys
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1];S=bpy.context.scene
sys.path.insert(0,str(ROOT/'scripts'))
import levels
def camera(name,p,q,l,shift=0):
 o=bpy.data.objects.new(name,bpy.data.cameras.new(name));S.collection.objects.link(o)
 o.location=p;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler()
 if o.location.z<9:o.location.z+=levels.ground(*p[:2])
 o.data.lens=l;o.data.clip_end=5900;o.data.shift_y=shift
exec(compile((ROOT/'scripts/recon.py').read_text(encoding='utf8'),'recon.py','exec'))
exec(compile((ROOT/'scripts/render.py').read_text(encoding='utf8'),'render.py','exec'))

