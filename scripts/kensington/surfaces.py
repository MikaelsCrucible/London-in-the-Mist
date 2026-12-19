"""Metre UVs, Poly Haven PBR channels and street lighting for the standalone Blender study."""
from math import pi, cos, sin
import bpy
import numpy as np
from mathutils import Vector
from stock import CACHE, verify

# Source, approximate repeat in metres, contribution of the source colour.
STOCK = {
    'stockbrick': ('brown_brick_02',2.51,.33),
    'londonstock': ('brown_brick_02',2.48,.48),
    'stonepier': ('white_sandstone_blocks_02',3.74,.39),
    'grit': ('worn_asphalt',3.16,.27),
    'porphyry': ('granite_tile_04',1.91,.16), 'aberdeen': ('granite_tile_04',1.91,.17),
    'carving': ('white_sandstone_blocks_02',2.31,.071),
    'yellowbrick': ('brown_brick_02',2.44,.47), 'ballast': ('worn_asphalt',1.84,.8),
    'platform': ('granite_tile_04',2.4,.33),
    'shopstone': ('granite_tile_04', 2.7, .65), 'tilefloor': ('concrete_pavement_02', 2, .91),
    'setts': ('granite_tile_04', 1.2, .46), 'cream': ('white_sandstone_blocks_02', 3.2, .16),
    'brick': ('red_bricks_04', 2.65, .95), 'band': ('brown_brick_02', 2.4, .85),
    'terra': ('red_bricks_04', 2.8, .62), 'ochre': ('brown_brick_02', 2.3, .48),
    'portland': ('white_sandstone_blocks_02', 3.8, .53),
    'ivory': ('white_sandstone_blocks_02', 3.4, .52),
    'stone': ('white_sandstone_blocks_02', 3.5, .66),
    'buff': ('brown_brick_02', 2.65, .42),
    'sand': ('white_sandstone_blocks_02', 3.7, .59),
    'ashlar': ('granite_tile_04', 3.1, .48),
    'slab': ('granite_tile_04', 4.2, .51),
    'concrete': ('concrete_pavement_02', 4, .49),
    'ground': ('concrete_pavement_02', 4, .82),
    'plaza': ('concrete_pavement_02', 3.3, .90),
    'walk': ('concrete_pavement_02', 3.5, .94),
    'road': ('worn_asphalt', 3.6, .74), 'cycle': ('worn_asphalt', 3.6, .67),
    'green': ('grass_ground', 3.8, .94), 'lawn': ('grass_ground', 3.8, .91),
    'oak': ('weathered_brown_planks', 1.58, .44), 'wood': ('weathered_brown_planks', 1.52, .52),
    'bark': ('bark_platanus', 1.64, 1), 'umber': ('brown_brick_02', 2.28, .92)
}
SKIES = {'cloud':'kloofendal_overcast_puresky', 'sun':'kloofendal_43d_clear_puresky',
         'dusk':'belfast_sunset_puresky'}
HARD = {'ripple':(.76,.177),'rooflead':(.64,.416),'ironwork':(.62,.39),
        'gilt':(.79,.262),'lapis':(.53,.342),'vine':(.69,.421),
        'ceramic':(.14,.35),'cooltile':(.12,.29),'railhead':(.73,.27),'clock':(.09,.34),
        'oxblood':(.24,.21),'tilewine':(.33,.26),'claret':(.26,.19),'bronze':(.47,.27),
        'mirror':(.77,.067), 'tint':(.72,.088), 'riser':(.38,.27), 'mullion':(.53,.21),
        'metal':(.78,.37), 'enamel':(.26,.27), 'aluminium':(.72,.35), 'stainless':(.84,.21),
        'steel':(.78,.4), 'rail':(.6,.34),'copper':(.63,.42), 'gold':(.79,.32), 'patina':(.46,.55),
        'frit':(.27,.34),'opal':(.29,.29),'fin':(.53,.33),'gasket':(.16,.46),'grille':(.48,.57),
        'pane':(.63,.13),'glass':(.58,.15),'sky':(.6,.14),'smoke':(.39,.19),'ambient':(.53,.2),
        'night':(.46,.22),'spandrel':(.53,.29)}


def unwrap(obj):
    """Project on the dominant local face plane. Keep urban ground continuous at tile cuts."""
    mesh = obj.data
    if mesh.uv_layers or not mesh.loops:
        return
    number=len(mesh.loops)
    index=np.empty(number,dtype=np.int32)
    mesh.loops.foreach_get('vertex_index',index)
    vertices=np.empty(3*len(mesh.vertices),dtype=np.float32)
    mesh.vertices.foreach_get('co',vertices)
    p=vertices.reshape(-1,3)[index]
    if obj.name.endswith('_ground') or obj.name.startswith('Exhibition • setts'):
        uvs=p[:,:2].copy()
        if obj.name.endswith('_ground'):
            uvs+=np.array(obj.location[:2])
        else:
            uvs[:,1]+=round((obj.location.y+627)/cos(.145))
    else:
        faces=np.empty(3*len(mesh.polygons),dtype=np.float32)
        counts=np.empty(len(mesh.polygons),dtype=np.int32)
        mesh.polygons.foreach_get('normal',faces)
        mesh.polygons.foreach_get('loop_total',counts)
        normals=np.repeat(faces.reshape(-1,3),counts,axis=0)
        axis=np.argmax(abs(normals),axis=1)
        u=np.where(axis==0,p[:,1]*np.sign(normals[:,0]),p[:,0])
        u=np.where(axis==1,-u*np.sign(normals[:,1]),u)
        uvs=np.column_stack((u,np.where(axis==2,p[:,1],p[:,2])))
    uv=mesh.uv_layers.new(name='Metres',do_init=False)
    uv.data.foreach_set('uv',np.ascontiguousarray(uvs,dtype=np.float32).ravel())


class Graph:
    """Attach a compact, inspectable network to one material."""
    def __init__(self,material):
        self.tree=material.node_tree
        self.tree.nodes.clear()
        self.bs=self.node('BsdfPrincipled',0,350)
        self.bs.inputs['Base Color'].default_value=material.diffuse_color
        self.bs.inputs['Roughness'].default_value=.76
        self.out=self.node('OutputMaterial',360,350)
        self.feed(self.out,'Surface',self.bs.outputs[0])

    def node(self,kind,x,y):
        n=self.tree.nodes.new('ShaderNode'+kind)
        n.location=x,y
        return n

    def feed(self,n,key,value):
        pin=n.inputs[key]
        if hasattr(value,'is_output'):
            self.tree.links.new(value,pin)
        else:
            pin.default_value=value

    def math(self,op,a,b,x,y):
        n=self.node('Math',x,y)
        n.operation=op
        self.feed(n,0,a)
        self.feed(n,1,b)
        return n.outputs[0]

    def mix(self,fac,a,b,x,y,op='MIX'):
        n=self.node('MixRGB',x,y)
        n.blend_type=op
        for i,value in enumerate((fac,a,b)):
            self.feed(n,i,value)
        return n.outputs[0]

    def stock(self,mat,source,scale,weight):
        uv=self.node('UVMap',-1650,400)
        uv.uv_map='Metres'
        st=self.node('VectorMath',-1430,400)
        st.operation='SCALE'
        self.feed(st,0,uv.outputs[0])
        self.feed(st,'Scale',1/scale)
        maps={}
        for i,key in enumerate(('Diffuse','AO','Rough','nor_gl')):
            n=self.node('TexImage',-1170,740-i*335)
            n.image=bpy.data.images.load(str(CACHE/source/(source+'_'+key+'.jpg')),check_existing=True)
            if key!='Diffuse':
                n.image.colorspace_settings.name='Non-Color'
            self.feed(n,'Vector',st.outputs[0])
            maps[key]=n.outputs[0]
        mat['source']='https://polyhaven.com/a/'+source
        mat['repeat_m']=scale
        tinted=self.mix(weight,mat.diffuse_color,maps['Diffuse'],-810,670)
        if mat.name in ('green','lawn'):
            tinted=self.mix(.86,tinted,(.35,.96,.13,1),-778,941,'MULTIPLY')
        patina=self.mix(.4,tinted,maps['AO'],-555,600,'MULTIPLY')
        self.feed(self.bs,'Base Color',patina)
        self.feed(self.bs,'Roughness',maps['Rough'])
        normal=self.node('NormalMap',-540,-230)
        normal.uv_map='Metres'
        self.feed(normal,'Color',maps['nor_gl'])
        self.feed(normal,'Strength',.8)
        self.feed(self.bs,'Normal',normal.outputs[0])

    def ripples(self):
        # Stretch noise across wind direction. The Metres layer continues over tile cuts.
        coord=self.node('TexCoord',-1200,200)
        stretch=self.node('VectorMath',-988,200)
        stretch.operation='MULTIPLY'
        self.feed(stretch,0,coord.outputs['UV'])
        self.feed(stretch,1,(1.73,4.79,1))
        waves=self.node('TexNoise',-746,300)
        self.feed(waves,'Vector',stretch.outputs[0])
        self.feed(waves,'Scale',1.418)
        self.feed(waves,'Detail',3.34)
        self.feed(waves,'Roughness',.574)
        broad=self.node('TexNoise',-746,-96)
        self.feed(broad,'Vector',coord.outputs['UV'])
        self.feed(broad,'Scale',.631)
        self.feed(broad,'Detail',2.)
        height=self.math('ADD',waves.outputs[0],broad.outputs[0],-478,273)
        bump=self.node('Bump',-238,236)
        self.feed(bump,'Strength',.583)
        self.feed(bump,'Distance',.043)
        self.feed(bump,'Height',height)
        self.feed(self.bs,'Normal',bump.outputs[0])
        self.feed(self.bs,'Base Color',(.016,.043,.042,1))
        self.feed(self.bs,'Roughness',.116)
        self.feed(self.bs,'Metallic',.218)
        self.feed(self.bs,'IOR',1.333)

    def glazing(self):
        # Thin architectural glass, without the double refraction of a solid pane.
        clear=self.node('BsdfTransparent',-10,590)
        self.feed(clear,'Color',(.82,.93,.906,1))
        self.feed(self.bs,'Base Color',(.75,.87,.88,1))
        self.feed(self.bs,'Metallic',1.)
        self.feed(self.bs,'Roughness',.058)
        fresnel=self.node('Fresnel',-560,800)
        self.feed(fresnel,'IOR',1.53)
        amount=self.math('ADD',fresnel.outputs[0],.113,-265,800)
        blend=self.node('MixShader',360,640)
        self.feed(blend,0,amount)
        self.feed(blend,1,clear.outputs[0])
        self.feed(blend,2,self.bs.outputs[0])
        self.out.location=(650,640)
        self.feed(self.out,'Surface',blend.outputs[0])

    def granite(self,edge):
        # G684 and G663: staggered granite modules aligned to two diagonal axes.
        uv=self.node('UVMap',-2540,340)
        uv.uv_map='Metres'
        rot=self.node('VectorRotate',-2310,320)
        rot.rotation_type='Z_AXIS'
        self.feed(rot,'Vector',uv.outputs[0])
        self.feed(rot,'Angle',pi/4)
        split=self.node('SeparateXYZ',-2060,640)
        self.feed(split,0,rot.outputs[0])
        bands=[]
        for j in range(2):
            y=990-215*j
            shifted=self.math('ADD',split.outputs[j],3.6,-1800,y)
            phase=self.math('FLOORED_MODULO',shifted,7.2,-1590,y)
            bands.append(self.math('LESS_THAN',phase,1.12,-1390,y))
        mask=self.math('MAXIMUM',*bands,-1160,930)
        charcoal=(.099,.105,.114,1)
        rose=(.65,.567,.49,1)
        base=self.mix(mask,charcoal if not edge else (.212,.218,.219,1),rose,-905,880)
        brick=self.node('TexBrick',-1570,313)
        self.feed(brick,'Vector',rot.outputs[0])
        for channel,val in [('Scale',1),('Brick Width',.291),('Row Height',.143),('Mortar Size',.0032),
                            ('Mortar Smooth',.75),('Color1',(.96,.96,.96,1)),
                            ('Color2',(.52,.51,.52,1)),('Mortar',(.135,.13,.12,1))]:
            self.feed(brick,channel,val)
        brick.offset=.5
        brick.offset_frequency=2
        coarse=self.node('TexNoise',-1800,-270)
        fine=self.node('TexNoise',-1240,-320)
        for node,f in ((coarse,.48),(fine,160)):
            self.feed(node,'Scale',f)
            self.feed(node,'Detail',4)
            self.feed(node,'Vector',uv.outputs[0])
        speck=self.math('MULTIPLY_ADD',fine.outputs[0],2.53,-978,-279)
        self.feed(speck.node,2,-.32)
        colors=self.mix(1,base,brick.outputs[0],-691,641,'MULTIPLY')
        fleck=self.mix(.57,colors,speck,-467,609,'MULTIPLY')
        self.feed(self.bs,'Base Color',self.mix(.25,fleck,coarse.outputs[0],-230,589,'MULTIPLY'))
        # Patches of damp stone retain the sky reflection between individual setts.
        ramp=self.node('ValToRGB',-902,170)
        ramp.color_ramp.elements[0].position=.32
        ramp.color_ramp.elements[1].position=.57
        for e,f in zip(ramp.color_ramp.elements,(.13,.69)):
            e.color=(f,f,f,1.)
        self.feed(ramp,0,coarse.outputs[0])
        self.feed(self.bs,'Roughness',ramp.outputs[0])
        self.feed(self.bs,'IOR',1.64)
        bump=self.node('Bump',-713,-254)
        self.feed(bump,'Height',fine.outputs[0])
        self.feed(bump,'Distance',.0019)
        self.feed(bump,'Strength',.33)
        recess=self.node('Bump',-358,-171)
        self.feed(recess,'Normal',bump.outputs[0])
        self.feed(recess,'Height',brick.outputs[0])
        self.feed(recess,'Distance',.004)
        self.feed(recess,'Strength',.73)
        self.feed(self.bs,'Normal',recess.outputs[0])


def daylight(scene,mode):
    tree=scene.world.node_tree
    tree.nodes.clear()
    sky=tree.nodes.new('ShaderNodeTexEnvironment')
    sky.location=(-380,0)
    name=SKIES[mode]
    sky.image=bpy.data.images.get(name+'.hdr') or bpy.data.images.load(str(CACHE/name/(name+'.hdr')),check_existing=True)
    bg=tree.nodes.new('ShaderNodeBackground')
    out=tree.nodes.new('ShaderNodeOutputWorld')
    out.location=(260,0)
    tree.links.new(sky.outputs[0],bg.inputs[0])
    tree.links.new(bg.outputs[0],out.inputs[0])
    sun=bpy.data.objects['Afternoon']
    sun.rotation_euler=Vector((-.85,.46,-.71)).to_track_quat('-Z','Y').to_euler()
    sun.data.energy,sun.data.angle,bg.inputs[1].default_value,scene.view_settings.exposure={
        'sun':(2.38,.026,.48,-.32),'cloud':(.48,.38,.94,.04),'dusk':(.11,.22,.29,-.3)}[mode]
    for key,power in [('trainlight',4.8),('litwhite',1.67),('tube',3.8),('luminous',2.2),('blindlit',.39)]:
        bs=next(n for n in bpy.data.materials[key].node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bs.inputs['Emission Color'].default_value=bpy.data.materials[key].diffuse_color
        bs.inputs['Emission Strength'].default_value=power*(3.75 if mode=='dusk' and key!='trainlight' else 1)
    if 'globe' in bpy.data.materials:
        glass=bpy.data.materials['globe']
        bs=next(n for n in glass.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bs.inputs['Emission Color'].default_value=glass.diffuse_color
        bs.inputs['Emission Strength'].default_value=6.4 if mode=='dusk' else .27
    for key in ('opal','frit','riser'):
        bs=next(n for n in bpy.data.materials[key].node_tree.nodes if n.type=='BSDF_PRINCIPLED')
        bs.inputs['Emission Color'].default_value=bpy.data.materials[key].diffuse_color
        bs.inputs['Emission Strength'].default_value=.04 if mode=='dusk' else .32
    for lamp in bpy.data.lights:
        if 'dusk' in lamp:
            lamp.energy=lamp['dusk' if mode=='dusk' else 'day']
    scene['sky']=mode


def finish(scene,materials):
    import practicals
    verify()
    practicals.fittings(scene)
    for obj in scene.objects:
        if obj.type=='MESH':
            unwrap(obj)
    for key,mat in materials.items():
        g=Graph(mat)
        if key in STOCK:
            g.stock(mat,*STOCK[key])
        if key=='water':
            g.ripples()
        if key=='float':
            g.glazing()
        if key in ('basalt','rose'):
            g.granite(key=='rose')
        if key in ('setts','tilefloor'):
            g.feed(g.bs,'Coat Weight',.49)
            g.feed(g.bs,'Coat Roughness',.18)
        if key in HARD:
            metal,rough=HARD[key]
            g.feed(g.bs,'Metallic',metal)
            g.feed(g.bs,'Roughness',rough)
    for mode in SKIES:
        daylight(scene,mode)
        scene.world.node_tree.nodes.get('Environment Texture').image.use_fake_user=True
    daylight(scene,'cloud')
    scene['textures']='Poly Haven CC0 • https://polyhaven.com/license'
    scene.cycles.max_bounces=6
    scene.cycles.transparent_max_bounces=12
    scene.cycles.samples=32
    scene.cycles.sample_clamp_indirect=4
    scene.render.resolution_x=1920
    scene.render.resolution_y=1200
    scene.camera.data.clip_start=.07
    bpy.ops.file.pack_all()
