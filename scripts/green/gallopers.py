import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Golden Carousel, Queen's Walk. Original sculpture and fairground ornament.
The ride is shown parked. The interactive wheel is a separate system."""
from carving import galloper
from fairwork import *
from finish import dress
def top(m):
    r=Random(728)
    # 24 slightly concave canvas gores with piped ridges and scalloped drop.
    n=24
    for i in range(n):
        a=i*tau/n
        rings=[]
        for radius,z in [(.047,5.546),(1.041,5.023),(2.197,4.558),(3.314,4.222),(3.951,4.094),(4.081,4.013)]:
            rings.append([(radius*cos(a+v*tau/n),radius*sin(a+v*tau/n),z-.066*sin(v*pi)*radius*.243)for v in np.linspace(0,1,7)])
        with m.coat('852824'if i%2 else 'ddbc87'):
            weave(m,rings,WHITE,False,True)
            weave(m,rings,WHITE,False,False)
        thread(m,[q[0]for q in rings],.021,GOLD,7)
        zed=rings[-1]
        brim=[(x,y,z-.156-.166*sin(k*pi/6))for k,(x,y,z)in enumerate(zed)]
        weave(m,[brim,zed],'Cayenne',False)
        thread(m,brim,.027,GOLD,8)
        for x,y,z in brim[1::2]:sphere(m,x*1.004,y*1.004,z+.086,.042,.042,.042,'Lamp globe',7,5)
        if i%2==0:m.tube((0,0,4.266),(4.036*cos(a),4.036*sin(a),3.535),.039,BRASS,8)
    frieze(m)
    lathe(m,0,0,[(.343,5.443),(.122,5.592),(.141,5.621),(.065,5.872),(.095,5.904),(.06,6.226)],GOLD,24)
    m.band(0,0,6.433,.021,.582,BRASS,9)
    sphere(m,0,0,6.743,.065,.065,.089,GOLD)
    weave(m,[[(t,.105*sin(t*8),z-.143*t+.071*sin(t*6))for t in np.linspace(.001,.816,13)]for z in [6.335,6.656]],'Red cloth',False)
def build():
    p=Package('Gallopers',['https://mylondonwalks.com/walks/south-bank-walk/','https://southbank.london/see-and-do/jubilee-gardens','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5048116%2C-0.1188685&heading=108'])
    h=frame(1660).child('Golden Carousel',-7.436,-8.932)
    m=Surface();clip=Module();top(m)
    deck(m)
    m.band(0,0,1.975,1.013,2.982,TEAK,24)
    m.band(0,0,3.96,.164,2.08,BRASS,16)
    centre(m)
    # Concentric trusses receive the radial stays and each galloper's spindle.
    for r,z,th in [(3.708,3.199,.096),(3.226,3.25,.068),(2.076,3.384,.067),(1.107,3.925,.112)]:
        lathe(m,0,0,[(r-th,z-th*.4),(r-th,z-th),(r+th,z-th),(r+th,z+th),(r-th,z+th),(r-th,z-th*.4)],TEAK,96)
        for dz in (-th*.72,th*.73):
            thread(m,[((r+th)*cos(a),(r+th)*sin(a),z+dz)for a in np.arange(96)*tau/96],.014,GOLD,6,True)
    for k in range(24):
        with basis(m,0,0,0,k*tau/24):
            thread(m,[(0,-1.068,3.941),(0,-2.074,3.391),(0,-3.22,3.252),(0,-3.703,3.191),(0,-4.03,3.182)],.045,BRASS,8)
            if k%2==1:
                sphere(m,0,-3.711,3.084,.039,.039,.038,'Lamp globe',9,7)
    for row,radius in [(12,3.227),(8,2.073)]:
        for k in range(row):
            with basis(m,0,0,0,(k+.196*(row==8))*tau/row):
                z=.57+.143*(1+sin(k*1.92+row))
                with basis(m,0,-radius,z,0,scale=(1.,1.,1.)):
                    galloper(m,(k+(3 if row==8 else 0))%6)
                cap=3.25 if row==12 else 3.385
                spindle(m,-radius,cap,z)
    clip.band(0,0,1.128,3.97,2.384,JET,48)
    for z,r in [(.074,4.136),(.232,4.01)]:
        clip.band(0,0,z,r,.119,JET,48)
    h.add(p,dress(m,'fair',rays=36,scale=4.24),'Street',True)
    collision(p,clip,h.p,h.a,h.name)
    for k in range(4):
        a=(k+.287)*tau/4
        warm(p,h,2.531*cos(a),2.531*sin(a),3.356,(3.196*cos(a),3.196*sin(a),1.136),174,68)
    p.notes=['Static fairground scene near the 11225196041 location. Sculpted mounts, paintwork and proportions are an interpretation, not a scan. The decorative carousel is not a second ride.']
    csv_view([h.view(3740+i,a[:3],a[3:],80.)for i,a in enumerate([(12.179,-8.958,1.647,12.16,5.,1.614),(2.36,-8.961,1.653,-.182,.052,2.298),(1.133,-5.38,1.714,-.641,-3.035,1.825),(-2.4,-5.451,1.664,2.437,-1.489,2.864),(-6.511,-2.822,1.632,.611,1.881,1.72),(8.601,-5.683,2.104,-.812,.511,2.84)])],'JubileeFair')
    p.save()
if __name__=='__main__':build()
