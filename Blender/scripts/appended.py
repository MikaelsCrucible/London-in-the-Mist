"""Read back the example from disk and verify dependencies, materials, text, local objects and links."""
import bpy,sys,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
B=bpy.data;S=bpy.context.scene
check=json.loads((ROOT/'logs/append.json').read_text(encoding='utf8'))
assert all(B.objects[n].type=='MESH' for n in check['models'])
assert all(B.materials[n].node_tree for n in check['materials'])
textures=[i for i in B.images if i.source=='FILE']
assert len(textures)==check['packed']
assert all(i.packed_file and i.size[0] and i.size[1] for i in textures)
assert not B.libraries
assert not any(x.library for x in B.user_map())
assert S.camera and S.render.engine=='CYCLES' and S.unit_settings.system=='METRIC'
assert all(o.parent for o in B.objects if o.type=='FONT')
print('EXAMPLE',len(B.objects),'textures',len(textures),'packed',sum(i.packed_file.size for i in textures),'external',len(B.libraries),'resolution',S.render.resolution_x,S.render.resolution_y,flush=True)
print('READ BACK OK',flush=True)
