"""Isolate Whitehall Court. Compare camera positions, not perspective-warped images."""
from pathlib import Path
import ast
exec(compile(Path(__file__).with_name('core.py').read_text(encoding='utf8'),'core.py','exec'))
sys.path.insert(0,str(ROOT/'scripts'));import levels
stage=11 if '--old' in sys.argv else 13
Random=random.Random;UVKEY=set()
def subset(k,which=None,skip=()):
 source=(ROOT/'scripts'/(k+'.py')).read_text(encoding='utf-8-sig')
 t=ast.parse(source);t.body=[v for v in t.body if isinstance(v,ast.FunctionDef) and (not which or v.name in which) and v.name not in skip]
 exec(compile(t,k+'.py','exec'),globals())
subset('materials',['material']);subset('lookdev')
subset('city',['local']);subset('gothic',['pyramid','lancet','spire']);subset('classical');subset('minster',['rosette'])
subset('scott',['putbay','upperhead']);subset('derby',['gable']);subset('county',['sash','roman'])
subset('waterside',['asset']);subset('whitehall',['crowncap'])
req='Teak|Bronze|Jones|Soane|Victorian|Paine|Cedar|Tarred iron|Rustication|Lambeth stock|Steel|St James red|Wrought|Drape|Ivory|Parlour|Crown glass|Lamp bay|Streetlamp|Gilt|Nickel|Ashlar|Slate|Roof lead|Office|Window|Dressed|Recess|Dull lead|Desk|Half blind|Curtain|Tarred iron|Stone sash|Sill chalk|Relief|Pavement|Marl|Reveals|Dull brass|Pilot screen|Patina|Resin shade|Civic cream|Tournai|Cornflower|St James coal|Blackout|Dark glass|Oak|Cable|Moulding|Iron|Bath|Redding|Light grey|Cut stone|Map|Black'.split('|')
with B.libraries.load(str(ROOT/'versions/S12.blend'),link=False) as (src,dst):
 dst.materials=[m for m in src.materials if m in req]
mats={m.name:m for m in dst.materials};UVKEY.update(mats)
run('scatter');run('mansions');flush();uvmap()
S.world=B.worlds.new('Court overcast');S.world.use_nodes=True
nt=S.world.node_tree;bg=nt.nodes.get('Background')
tex=nt.nodes.new('ShaderNodeTexEnvironment')
tex.image=B.images.load(str(ROOT/'assets/kloppenheim_07_puresky_hdri.hdr'))
nt.links.new(tex.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.622
light1=light('Afternoon • profile','SUN',(200,-70,180),1.22,'fff6e8');light1.rotation_euler=(.69,.64,-.72);light1.data.angle=.216
light1.rotation_euler=(-V((-.76,1.,-.79))).to_track_quat('Z','Y').to_euler()
S.camera=camera('A | Garden front',(151.655,139.522,7.247),(-198,193.24,28.916),67.52)
camera('B | Corner from gardens',wc(94,-24,1.79),wc(68,6.7,16.87),24,.062)
camera('C | The south lantern',wc(29.72,-21,43.116),wc(51.95,14.63,43.165),26)
camera('D | Looking south',wc(153.744,-29,36.384),wc(96.45,12.731,32.107),31)
camera('E | Arcade',wc(25.31,-13.374,1.69),wc(16.7,6,10.733),23,.047)
camera('F | Along the terrace',wc(2.69,2.054,6.219),wc(23.489,5.377,9.428),23,.053)
camera('G | The service side',wc(94.72,88.17,8.494),wc(62.561,38.082,16.142),24,.09)
camera('H | From above',wc(71.654,-31.99,147.549),wc(81.356,18.68,15.),29)
camera('I | Ironwork',wc(82.199,.85,22.471),wc(85.032,7.829,23.765),31)
camera('J | Waterhouse',wc(145.311,-37.755,9.86),wc(156.271,9.926,27.921),20)
camera('M | South lantern in frame',wc(29.72,-21,43.116),wc(51.95,14.63,43.165),22,.031)
camera('N | Club tower',wc(137.311,-25.755,24.86),wc(156.271,9.926,32.921),24,.023)
camera('O | Lower court',wc(71.113,-11.241,19.252),wc(76.63,8.257,38.523),38)
camera('K | Gardens 315',(-128.5887,103.9478,6.836),(-184.422,156.873,10.336),36,.034)
camera('L | Front cupolas',wc(78.416,-95.3,13.65),wc(76.63,10.741,40.677),51)
S.frame_set(1);S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.use_denoising=True;C.denoising_use_gpu=False;C.samples=24;C.adaptive_threshold=.022;C.max_bounces=5
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
path=ROOT/'build'/('Court%02d.blend'%stage)
bpy.ops.wm.save_as_mainfile(filepath=str(path),relative_remap=True,compress=True)
print('WROTE',path,len(B.objects),sum(len(q.polygons) for q in B.meshes))
