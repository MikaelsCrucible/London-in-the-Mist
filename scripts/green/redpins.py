import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Weather seals on the exposed lattice connections and stringers.
Use the waterloo-side detail grid (the surviving rail_deck in hungerford.py).
Alignment is checked in J space. There is no floating plate on a free span."""
from ironbridge import *
from riverhall import S as SILVER
T='Dressed'
def rosehead(m,x,y,z,a,r,seed):
    # Facing -Y. Outer fillet, galvanised washer and oxide-red cover.
    with basis(m,x,y,z,a):
        for v,d,rad,rad2,k in [(.064,.091,1.167,1.087,F),(-.027,.029,1.06,.988,R)]:
            m.tube((0.,v,0.),(0.,v-d,0.),r*rad,k,13,r*rad2)
        with m.coat(['862621','912726','a53424','92332a','a82e28'][seed%5]):
            m.tube((.0,-.051,.0),(.0,-.08,.0),r,T,17,r*.926)
        with m.coat('913632'):m.tube((.0,-.078,.0),(.0,-.087,.0),r*.303,T,6,r*.231)
        for i in range(4):
            u=(.5+i)*pi*.5
            m.tube((cos(u)*1.017*r,-.051,sin(u)*r*1.017),(cos(u)*1.017*r,-.067,sin(u)*r*1.017),.009,SILVER,5)
def build(w):
    cnt=0
    for a,b,n in RANGE:
        for side in [0,1]:
            m=Surface()
            y=[LEFT,RIGHT][side];sg=1 if side else -1
            for j,x in enumerate(np.linspace(a,b,n+1)[:-1]):
                if x<207.:continue
                if not within(J,[(x-1,y+sg*.55),(x+1,y+sg*.55)]):continue
                for i,z in enumerate([9.644,14.944]):
                    rosehead(m,x,y+sg*.278,z,pi if side else .0,.105 if not i else .118,j+2*i+side);cnt+=1
                if j%3==0:
                    rosehead(m,x,y+sg*.417,12.43,pi if side else .0,.131,j//3+side);cnt+=1
                else:
                    rosehead(m,x,y+sg*.265,12.524,pi if side else .0,.074,j+side);cnt+=1
                # Edge trim returns over the gusset at each crossed pair.
                xx=x+.5*(b-a)/n
                if x>293.:
                    m.tube((xx,y+sg*.115,12.283),(xx,y+sg*.313,12.283),.122,F,12,.086)
                    m.tube((xx,y+sg*.312,12.283),(xx,y+sg*.322,12.283),.083,S,9,.06)
            w.add(J,m)
    w.p.notes.append('South and central ironwork. %d small oxide-red pin ends and steel washers above the river walkway.'%cnt)
    for i,(eye,aim,f) in enumerate([((321.316,-3.518,13.331),(316.164,9.116,11.874),72),((305.132,.113,13.531),(330.74,7.413,11.714),77),((334.994,4.422,6.78),(333.682,8.601,11.48),73),((297.98,46.685,13.49),(291.273,36.599,12.57),73)]):
        w.cameras.append(J.view(8100+i,eye,aim,f))
