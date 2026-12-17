import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Public sculpture instead of two survey footprints extruded as housing."""
from kit import *
from scout import frame
from trim import monuments,rc
import instances
def plinth(p):
    h=Facing('West end · cut granite inscription',[100.730,-325.264,8.644],-.091)
    m=Module()
    for sign in [-1,1]:
        with basis(m,0,0,0,pi*sign/2):
            # curved end turning the sharp arris on the inherited stack
            for z,d,w,t,col in [(.526,1.826,4.49,.125,'Scott granite'),(1.386,1.636,4.657,1.574,'Granite'),(2.288,1.704,4.75,.122,'Scott granite')]:
                for k in range(-10,11):
                    a=(k/10)*.876
                    x=sin(a)*w*.647
                    with basis(m,x,-d-.15*(cos(a)-.624),z,.15*np.tan(a)/(w*.647)):
                        m.box((0,.048,0),(.092*w*.647*cos(a)+.004,.102,t),col,.003,shade=.01+.006*sin(k*.25))
            if sign<0:
                for line,z,w,f in [('THE SOUTH BANK LION',1.555,1.672,.116),('1837',1.316,.328,.087)]:
                    words(m,line,0,-1.705,z,w,f,'Black bronze',2)
    rim(m,-.371,-2.443,1.41,1.812,.826,.014,.015,'Star bronzes')
    for x in [-1.188,.446]:
        for z in [1.089,1.731]:
            sphere(m,x,-2.448,z,.02,.012,.02,'Star bronzes')
    h.add(p,m,'Blocks')
    return h
from loft import Surface,weave,thread,loop
DARK='Tarred iron'
FOLD='Black bronze'
def mantle(m,a,b,taper,length,wrinkles,r,mat=FOLD,phase=0):
    u,v=a;ring=[];n=24
    for j in range(17):
        s=j/16.
        w=np.interp(s,*taper);row=[]
        for k in range(n):
            t=k*tau/n
            wiggle=.004*cos(s*8*pi+phase-3*t)+wrinkles*.014*sin(t*7+s+phase)*(.64+.36*s)
            x=u+b[0]*s+(w+wiggle)*cos(t)+.017*sin(phase+s*4)
            y=v+b[1]*s+(w*.56+wiggle)*sin(t)-.012*cos(s*5+phase)
            z=-length*s+.02*sin(4*t+phase)*s*s
            row.append((x,y,z))
        ring.append(row)
    weave(m,ring,mat,flip=True)
    for i in [0,-1]:
        cap=ring[i]
        m.poly(cap+[tuple(np.array(cap).mean(0))],np.array([[n,k,(k+1)%n]if i==0 else[n,(k+1)%n,k]for k in range(n)],'i'),DARK)
def clothing(m,i,r):
    length=r.uniform(1.86,2.32);tilt=r.uniform(-.08,.08)
    cloth=i%5;fitted=cloth in (1,2)
    mat='Bronze' if i in (1,6,11,16) else FOLD
    with basis(m,0,-.095,5.457+(.016 if i%2 else -.035),r.uniform(-.085,.085),'y'):
        if cloth==3:
            length=1.37
        elif fitted:
            for s in [-1,1]:
                with basis(m,s*.112,0,-.875):
                    mantle(m,(0,-.051),(tilt+s*.008,-.05),([0,.38,.5,.55,.69,1],[.118,.112,.108,.091,.105,.099]),length-.875,1.,r,mat,i+s)
        else:
            with basis(m,0,0,-.399):
                mantle(m,(0,-.05),(tilt,.01),([0,.22,.33,1],[.17,.177,.222,.26]),length-.399,1.86,r,mat,i)
        mantle(m,(0,-.076),(tilt*.5,-.022),([0,.08,.16,.29,.56,.62,.78,1],[.103,.259,.264,.239,.193,.192,.237,.243]),1.046+(i%3)*.091,1.13,r,mat,i)
        # Empty sleeves, overlapping lapels, belts, pockets and button rows
        for s in [-1,1]:
            with basis(m,s*.218,-.028,-.085):
                mantle(m,(0,-.081),(s*.062+tilt*.5,-.075),([0,.11,.41,.47,.5,.55,.6,.88,.94,1],[.039,.102,.094,.081,.094,.08,.092,.077,.083,.074]),.869+r.uniform(-.04,.094),.75,r,mat,i*s)
            thread(m,[(s*.084,-.153,.031),(s*.156,-.192,-.164),(s*.09,-.215,-.184),(s*.121,-.22,-.223),(.017+s*.006,-.219,-.448)],.027,FOLD,7)
            if cloth!=3:
                m.box((s*.123,-.203,-.405),(.151,.051,.166),mat,.024,rotate(s*.091,'y'))
                m.box((s*.123,-.239,-.349),(.159,.03,.041),FOLD,.012,rotate(s*.091,'y'))
            for j in range(4 if cloth==1 else 2):
                sphere(m,s*.039,-.223,-.489-j*.114,.017,.014,.02,'Star bronzes',7,4)
        if i%2==0:
            with basis(m,.003,-.082,-.723,scale=(1,.708,1)):
                m.band(0,0,0,.221,.072,FOLD,22)
            m.box((.019,-.246,-.725),(.099,.025,.077),mat,.009)
        if cloth==3:
            thread(m,[(.134,-.194,-.089),(-.03,-.288,-.574),(-.157,-.329,-.825)],.023,DARK,6)
            m.box((-.102,-.309,-.886),(.307,.127,.241),mat,.042,rotate(.154,'y'))
            m.box((-.101,-.377,-.836),(.287,.03,.076),FOLD,.021,rotate(.154,'y'))
        if i%4!=2:
            with basis(m,0,-.136,.064,(-.37 if i%2 else .5),'x'):
                m.band(0,0,.089,.141,.164,mat,19,.135)
                sphere(m,0,0,.167,.137,.142,.04,mat,15,6)
                m.band(0,-.023,.024,.177,.039,FOLD,21,.15)
                if cloth==1:
                    m.band(0,-.086,.052,.161,.039,mat,19,.149)
        else:
            loop(m,0,-.162,.021,.116,.069,.026,mat)
def poppies(m,x,y,th,r):
    with basis(m,x,y,.083+.112*abs(th),th,'x'):
        loop(m,0,0,0,.222,.222,.064,PEAT,24,8)
        for j in range(33):
            a=tau*j/33;d=r.uniform(.165,.274)
            u=d*cos(a);v=d*sin(a)
            sphere(m,u,-.057,v,.051,.03,.051,'Poppy',6,4)
            sphere(m,u,-.082,v,.018,.009,.017,JET,5,3)
        m.box((0,-.109,-.20),(.104,.006,.076),IV)
def bronze(p):
    h=frame(4957)
    m=Surface();r=Random(417)
    m.box((0,.902,-.188),(5.08,1.917,.544),'Scott granite',.018)
    m.box((0,.902,3.178),(4.942,1.779,6.31),DARK,.011)
    # individually chamfered seams replicate casting courses
    heights=[.078,1.454,2.185,2.884,6.329]
    for f in [0,1,2,3]:
        a=f*pi/2;depth=.902 if f%2==0 else 2.487;w=4.976 if f%2==0 else 1.804
        with basis(m,depth*sin(a),.902-depth*cos(a),0,a):
            for j,(bottom,top)in enumerate(zip(heights,heights[1:])):
                parts=[1,1,3,1][j] if f%2==0 else 1
                for u in range(parts):m.box(((u+.5-parts*.5)*w/parts,.019,(top+bottom)*.5),(w/parts-.004,.045,top-bottom-.004),DARK,.005,shade=r.uniform(.012,.081))
            if f%2==0:
                words(m,'THE WOMEN OF WORLD WAR II',0,-.011,1.841,4.287,.24,'Star bronzes',0)
            else:
                lines=(['UNVEILED BY','HER MAJESTY THE QUEEN','JULY 9 2005'] if f==1 else ['THIS MEMORIAL WAS RAISED TO','COMMEMORATE THE VITAL WORK DONE BY','NEARLY SEVEN MILLION WOMEN IN','WORLD WAR II'])
                for j,s in enumerate(lines):words(m,s,0,-.011,1.98-.105*j,min(1.36,len(s)*.043),.067,'Star bronzes',1)
            total=[7,2,7,1][f]
            for i in range(total):
                x=(i-(total-1)/2)*.685
                with basis(m,x,0,0,r.uniform(-.335,.335) if f%2==0 else .099):clothing(m,[0,7,9,16][f]+i,r)
            for j in range(8 if f%2==0 else 2):
                poppies(m,(j-(3.5 if f%2==0 else .5))*.614,-.355,1.522 if r.random()>.38 else .409,r)
    h.add(p,m,'Blocks')
    return h
def run():
    p=Package('Memorials',['https://memorials.iwm.org.uk/memorial/51288','https://historicengland.org.uk/listing/the-list/list-entry/1068742','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5036093%2C-0.1259756&heading=266','Whitehall Street View May 2026. Original freehand relief, 17 sets.'])
    g=bronze(p);h=plinth(p)
    p.notes=['Two erroneous house volumes and their proxy triangles removed. Original sculpted lion and invisible ground support retained.']
    csv_view([g.view(3470,(2.5,-9.371,1.65),(0,.1,3.02)),g.view(3471,(-5.64,-6.431,2.11),(-.5,0,3.68)),h.view(3472,(-8.99,-4.,1.617),(0,0,2.744)),h.view(3473,(.163,-9.771,1.614),(0,0,3.32))],'MemorialView')
    p.save();cut,gone=monuments()
    rc.attach(LAYER/'Memorials.json',cut)
    instances.attach('Memorials',gone)
if __name__=='__main__':run()
