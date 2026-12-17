import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Steam-bent edges, bottom fixings and weathering. Work in local bench coordinates."""
from exterior import *
from finish import dress
IRON='Wrought'
def oak(m,r,y,z,material,rest=False):
    # Close the end-grain with a small taper instead of hard, mitred box corners.
    width,depth=(.023,.081) if rest else (.078,.032)
    radius=.0048 if rest else .0065
    tip=.9115
    rot=rotate(-.208,'x') if rest else np.eye(3)
    sag=r.uniform(.0004,.0031)*(.27 if rest else 1.)
    twist=r.uniform(-.006,.006)
    loops=[]
    for x,loss in [(-tip,.0038),(-tip+.0011,.0017),(-tip+.004,0.),(-.756,0.),(-.452,0.),(-.094,0.),(.29,0.),(.682,0.),(.841,0.),(tip-.004,0.),(tip-.0011,.0017),(tip,.0038)]:
        ring=[]
        for j in range(4):
            for a in np.linspace(j*pi/2,(j+1)*pi/2,4):
                u=(width/2-radius)*(1 if j in [0,3]else -1)+(radius-loss)*cos(a)
                v=(depth/2-radius)*(1 if j<2 else -1)+(radius-loss)*sin(a)
                ring.append(rot@[x,u,v+u*x*twist]-[0,0,sag*(1.-(x/tip)**2)]+[0,y,z])
        loops.append(ring)
    weave(m,loops,material,shade=r.uniform(.032,.212))
    fan=np.array([[0,i,i+1]for i in range(1,15)],'i')
    m.poly(loops[0],fan[:,::-1],material,.243)
    m.poly(loops[-1],fan,material,.244)
    for x in [-.833,.833]:
        if rest:
            p=np.array([x,y,z])
            delta=rot@np.array([0,-1,0])
            m.tube(p+delta*.0107,p+delta*.0122,.0095,IRON,12)
            m.tube(p+delta*.0121,p+delta*.0144,.0068,STEEL,11,.0059)
            m.box(p+delta*.01448,(.0075,.0005,.0012),JET,rot=rot@rotate(r.uniform(-1.,1.),'y'))
        else:
            m.band(x,y,z+.0153,.0098,.0026,IRON,12)
            m.band(x,y,z+.0171,.0066,.0028,STEEL,12,.0057)
            m.box((x,y,z+.01858),(.0075,.0011,.0004),JET,rot=rotate(r.uniform(-1.,1.),'z'))
    # Fine split at one end of a few of the boards. Follow the axis of the grain.
    if r.random()<.55:
        s=r.choice([-1,1])
        t=r.uniform(-.023,.023)
        u=r.uniform(.025,.074)
        pts=[]
        for a in [0,.32,.58,.8,1.]:
            w=t+r.uniform(-.001,.001)
            shift=.0014*(1.-a*.84)
            for seam in [w-shift,w+shift]:
                x=s*(.905-u*a)
                v=[x,-.01174,seam] if rest else [x,seam,.01634+seam*x*twist]
                pts.append(rot@v+[0,y,z-sag*(1-(x/tip)**2)])
        tri=np.array([[a,a+1,a+2]if a%2==0 else [a,a+2,a+1]for a in range(8)],'i')
        m.poly(pts,tri if s>0 else tri[:,::-1],JET)
def casting(m,r,cast,s):
    for side in (-1,1):
        x=side*.217
        # Shoe, paired holding-down bolts and the beaded lip of the foot.
        m.box((x,0,.009),(.126,.126 if cast else .113,.021),IRON,.006)
        for o in (-1,1):
            m.band(x+.015*side,o*.041,.041 if cast else .059,.011,.011,INK,10,.01)
            m.band(x+.015*side,o*.041,.048 if cast else .066,.0089,.011,IRON,6,.0086)
        if not cast:
            lathe(m,x,0,[(.047,.048),(.046,.067),(.042,.074),(.034,.079),(.031,.087)],IRON,14,(1.,.95),smooth=True)
            lathe(m,x,0,[(.046,.058),(.048,.063),(.045,.067)],INK,16)
        m.box((side*.181,0,.413),(.115,.075,.024),IRON,.007)
    if not cast:
        thread(m,[(-.224,s*.021,.086),(-.175,s*.024,.216),(-.153,s*.027,.324),(-.167,s*.027,.39),(-.216,s*.023,.594),(-.177,s*.022,.665),(-.121,s*.022,.672)],.0057,IRON,8)
        m.box((-.006,0,.653),(.275,.059,.023),IRON,.007)
        for a in [-.112,.096]:
            m.band(a,0,.692,.006,.006,INK,9)
        for k in range(5):
            m.tube((.216+k*.019,-s*.016,.549+.087*k),(.216+k*.019,s*.033,.549+.087*k),.012,IRON,9)
def finish(m,style):
    return dress(m,'bench',rays=48,scale=8.76,over={'Marine':2})
