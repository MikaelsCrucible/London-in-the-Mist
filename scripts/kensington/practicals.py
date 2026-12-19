"""Local practical lighting, registered with the tile that owns the fitting."""
from math import floor
import bpy
from mathutils import Vector


def area(name,pos,aim,size,power,warm=(1,.764,.512),day=.03):
    data=bpy.data.lights.new(name,'AREA')
    data.color=warm
    data.shape='DISK'
    data.size=size
    data['dusk']=power
    data['day']=power*day
    data.energy=power*day
    obj=bpy.data.objects.new(name,data)
    obj.location=pos
    obj.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    key='SK_%d_%d' % (floor(pos[0]/128),floor(pos[1]/128))
    bpy.data.collections[key].objects.link(obj)


def local(model,x,y,z,h,power,size,warm=(1,.746,.54),day=.09):
    mat=model.matrix_world
    area(model.name+' • downlight',mat@Vector((x,y,z)),mat@Vector((x,y,h)),size,power,warm,day)


def fittings(scene):
    bpy.context.view_layer.update()
    for o in list(scene.objects):
        if o.name.startswith('Arcade • iron'):
            for i in range(1,11):
                local(o,0,37.12*i/11,3.84,0,93,.53,(1,.78,.49),.61)
        elif o.name.startswith(('Thurloe • station','Pelham • station')):
            for x in (-4.68,-1.56,1.56,4.68):
                local(o,x,-1.06,1.87,0,32,.31,(1,.71,.49),.58)
            local(o,0,-1.6,5.3,0,249,2.6,(1,.89,.74),.31)
        elif o.name.startswith('Thurloe • steel column'):
            local(o,0,0,5.3,0,339,.68,day=0)
        elif o.name.startswith('Exhibition • light mast'):
            local(o,0,0,12.19,0,1050,.81,(1,.836,.674),0)
        elif o.name=='Imperial • Portal':
            for x in (-6.9,0,6.9):
                local(o,x,-.41,6.22,.87,262,2.44,(1,.87,.72),.25)
                local(o,x,5,6.13,.97,396,3.2,(1,.78,.57),.52)
        elif o.name=='Imperial • Glass atrium':
            for x in (13,20,27,34,41):
                local(o,x,9,12.34,1,972,4.36,(1,.78,.64),.6)
        elif o.name.startswith('Queen’s Tower • joinery'):
            for x in (-5.98,5.98):
                local(o,x,-7.65,4.79,0,48,.36)
        elif o.name=='Abdus Salam • glass fins':
            local(o,0,-1.29,2.98,0,120,1.93)
        elif o.name=='Sherfield • north side of lawn':
            for x in (-36,-25,-16,-3,8,19,26,35,43):
                local(o,x,-2.71,2.55,0,51,1.25)
