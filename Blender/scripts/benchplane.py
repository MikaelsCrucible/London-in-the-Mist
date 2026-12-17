"""Same shape, overcast, sunless camera, four distances, either stem construction."""
from pathlib import Path
exec(compile(Path(__file__).with_name('core.py').read_text(encoding='utf8'),'core.py','exec'))
stage=11 if '--old' in sys.argv else 13
Random=random.Random;parts='01   Specimens'
def prefix(k,end):
 source=(ROOT/'scripts'/(k+'.py')).read_text(encoding='utf-8-sig').split(end)[0]
 exec(compile(source,k+'.py','exec'),globals())
prefix('materials','def sky()')
prefix('lookdev','for k,h in [(')
material('Bark','54483f')
stone('Bark','bark_platanus',1.77,.71,0.,True,False,.024)
prefix('trees','def trees():')
for idx,l,x,y in [(0,0,0,0),(3,0,6.17,6.62),(1,1,-3.5,8.6),(2,1,-.27,14.7)]:
 ob0=plane(idx,l);ob0.location=(x,y,0.)
m=Mesh();m.box((0,0,-.251),(120,120,.5),'Pavement')
m.finish('Test floor',parts)
uvmap()
S.world=B.worlds.new('Turntable daylight');S.world.use_nodes=True
nt=S.world.node_tree;bg=nt.nodes.get('Background')
tex=nt.nodes.new('ShaderNodeTexEnvironment')
tex.image=B.images.load(str(ROOT/'assets/kloppenheim_07_puresky_hdri.hdr'))
nt.links.new(tex.outputs[0],bg.inputs[0])
bg.inputs[1].default_value=1.427
S.camera=camera('A | Junction',(-2.51,-1.146,1.698),(0,0,3.35),24)
camera('B | Root',(.319,-2.76,1.276),(0,0,.831),29)
camera('C | Stem',(-.711,-.813,1.774),(-.181,0,1.982),43)
camera('D | Along the street',(-4.53,-12.62,1.667),(-1.47,1.39,5.523),23,.062)
camera('E | Crown',(-2.391,-4.625,5.722),(.27,1.151,7.419),41)
camera('F | Scar',(1.159,1.942,3.318),(0,0,2.638),36)
S.frame_set(1);S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.use_denoising=True;C.denoising_use_gpu=False;C.samples=24;C.adaptive_threshold=.022;C.max_bounces=5
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
path=ROOT/'build'/('Tree%02d.blend'%stage)
bpy.ops.wm.save_as_mainfile(filepath=str(path),relative_remap=True,compress=True)
print('WROTE',path,len(B.objects),sum(len(q.polygons) for q in B.meshes))
