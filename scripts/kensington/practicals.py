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
        if o.name=='Queensway • street lamp':
            local(o,.229,0,6.183,.17,117,.61,day=0)
        elif o.name=='Bayswater • entrance':
            for x in (-4.363,0,4.363):
                local(o,x,-3.421,3.987,0,157,1.31,day=.63)
        elif o.name=='Queensway • street entrance':
            x=-2.68 if o.rotation_euler.z>1 else 11.697
            local(o,x,-2.56,3.884,.11,272,2.3,day=.5)
        elif o.name=='Serpentine • masonry':
            for x in (-52,-28,0,28,52):
                for side in (-1,1):
                    local(o,x,8.584*side,9.03-.28*(x/53)**2,5.24,121,.58,day=0)
        elif o.name=='Albert • terrace and seated figure':
            for s in (-1,1):
                for q in (-1,1):
                    mat=o.matrix_world
                    area('Albert • uplight',mat@Vector((s*10.29,q*10.29,6.6)),
                         mat@Vector((s*5.12,q*5.12,22)),1.157,829,(1,.754,.442),.02)
            local(o,0,-2.6,23.46,11.74,769,3.1,day=.114)
        elif o.name=='SK Rail • Public stairs':
            for y in (0,8.1):
                for j in range(3):
                    local(o,5.64+3.49*j,y,9.74-j*1.01,4,135,1.37,(1,.88,.76),1)
        elif o.name=='SK Rail • Ticket hall':
            for x in (16.2,21.64,26.11,30.01):
                for y in (-16.46,-10.86,-5,1.63,8.2):
                    local(o,x,y,6.25,3.52,112,2.08,(1,.91,.79),1)
        elif o.name=='SK Rail • District and Circle':
            for i in range(11):
                local(o,39+i*7.52,0,3.38,0,218,3.84,(1,.91,.81),.25)
        elif o.name=='SK Rail • Escalators':
            for i in range(11):
                x=33.2+i*3.24
                h=3.49-(x-31.91)*20.92/35.5
                local(o,x,-16.65,h+2.76,h,74,1.48,(1,.904,.787),1)
        elif o.name=='SK Rail • Lower concourse':
            for y in (-19.84,-16.65,-14.18):
                local(o,71.23,y,-14.868,-17,83,1.65,(1,.92,.81),1)
        elif o.name.startswith('SK Rail • Piccadilly'):
            for j in range(20):
                y=-23.64 if o.name.endswith('3') else -10.35
                local(o,37.45+5.13*j,y,-13.953,-17,154,2.34,(1,.955,.904),1)
        elif o.name.startswith('Arcade • iron'):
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
