import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The slender summer programme pillar and the two staffed trailers.
Independent from the vehicle or pedestrian generators."""
from showman import *
from attendants import scanned
from moving import MotionPack
def bill(m,c):
    with basis(m,7.914,-1.627,.011,.151),basis(c,7.914,-1.627,.011,.151):
        c.box((.0,.0,1.433),(.778,.778,2.856),D)
        for z,w,h,k in [(.067,.954,.141,D),(.147,.858,.035,Q),(1.596,.715,2.888,D),(3.027,.83,.079,S),(3.081,.864,.029,D)]:
            m.box((.0,.0,z),(w,w,h),k,.012)
        for i in range(4):
            with basis(m,0.,0.,0.,i*pi/2):
                col=['c93e1c','e65222','cc3424','d54929'][i]
                vertical(m,.0,-.36,1.579,.716,.027,2.792,col)
                for s in [-1,1]:
                    m.box((.358*s,-.363,1.571),(.021,.047,2.794),A,.005)
                    for k in range(6):
                        bolt(m,.358*s,-.379,.251+.527*k,.007)
                sign(m,'SOUTHBANK',0.,-.377,2.821,.588,.092,'fdf4de',0)
                sign(m,'CENTRE',-.089,-.377,2.717,.406,.083,'fdf4de',0)
                for k in range(14):
                    x=.092*sin(.764*k+1.1*i)
                    with basis(m,x,-.378,2.514-.082*k,-.354,'y'):
                        vertical(m,0.,.0,0.,.437-.156*cos(k*.56),.006,.037,
                            'ffca44'if k%5 else 'fa8f56',.0)
                sign(m,'SUMMER',.0,-.38,1.131,.587,.163,'ffedbb',0)
                sign(m,['LIVE','MUSIC','ART','FEAST'][i],0.,-.38,.946,.58,.14,'ffedbb',0)
                for j in range(8):vertical(m,-.26+j*.073,-.379,.542,.038,.012,.29+.207*cos(.873*j),'f5ab3a')
                m.box((.0,-.394,2.974),(.613,.026,.021),OPAL,.003)
def grate(m,x,y,w,d,r):
    with basis(m,x,y,.0):
        # Flush fine golden aggregate, steel pins and split cast corners. No
        # grate through the tree flare. The adjacent herb layer stays untouched.
        for axis in [0.,pi]:
            with basis(m,.0,.0,.0,axis):
                m.box((.0,-d,.014),(2*w,.031,.024),S,.005)
                m.box((-w,.0,.014),(.031,2*d,.024),S,.005)
                for q in [-.68,.68]:
                    m.band(w*q,-d,.027,.011,.007,Q,6)
                    m.band(-w,d*q,.027,.011,.007,Q,6)
        for i in range(488):
            u=r.uniform(-w+.018,w-.018);v=r.uniform(-d+.018,d-.018)
            if u*u+v*v<.221:continue
            with m.coat(r.choice(['776758','92816e','897868','8a775e','695949'])):
                radius=r.uniform(.004,.023)
                m.band(u,v,.017+radius*.21,radius,.011,T,5,radius*.63)
def build(w):
    r=Random(878)
    m=Surface();c=Module()
    bill(m,c);grate(m,2.374,-3.281,.843,.812,r);grate(m,19.402,.41,.691,.671,r)
    w.add(MINT,m,c)
    team=MotionPack('Hatches',SITES)
    for j,(cart,idx,ph,x,y,d)in enumerate([(POPS,766,11,.173,-.157,.117),(COCKTAILS,763,15,.141,-.27,-.168)]):
        g,pt=scanned(idx,ph)
        tag=cart.name+' • serving'
        team.titles[g]=tag;team.protos[tag]=([g],pt);team.meshes[g]=pk.all_meshes[g]
        team.place(tag,cart.child(tag,x,y,.493,d-pi/2),652+j,62)
    team.notes.append('Only two stallholders. Moving hands, shifting posture and customer response as for the other street stalls.')
    team.write()
    for i,(eye,aim,f)in enumerate([((9.965,-5.163,1.674),(6.237,.212,1.759),74),((3.491,-5.743,1.672),(16.119,-4.033,1.734),74),((29.767,-4.316,1.67),(14.441,-2.432,1.854),76),((14.167,-10.046,1.647),(11.811,-.641,1.811),84),((15.245,-21.417,7.469),(14.468,-.227,1.381),73)]):
        for sky in [1,3]if i==1 else [1]:w.cameras.append(MINT.view(8030+i,eye,aim,f,sky))
