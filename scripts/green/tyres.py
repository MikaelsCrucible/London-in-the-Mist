import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Reusable local wheels. Axle is Y, negative Y faces out."""
from exterior import *
def sleeve(m,x,y,z,section,col,n=24,smooth=True):
    # successive pairs give local offset toward the back of the wheel and radius
    a=np.arange(n)*tau/n
    weave(m,[[(x+r*cos(u),y+d,z+r*sin(u))for u in a]for d,r in section],col,flip=False,smooth=smooth)
def wheel(m,x,y,z,r=.343,white=True,dish=False,spokes=10):
    k=r/.343
    with basis(m,x,y,z,scale=(k,k,k)):
        tyre=[(.085,.217),(.118,.247),(.119,.295),(.104,.325),(.085,.341),(.062,.343),(-.062,.343),(-.085,.34),(-.106,.318),(-.115,.284),(-.117,.251),(-.11,.223),(-.085,.215),(.085,.217)]
        # Sector profile uses rubber, painted steel rim, recessed brake drum and chrome cover.
        sleeve(m,0,0,0,tyre,JET,32)
        for d in [-.048,0,.048]:
            sleeve(m,0,0,0,[(d-.007,.344),(d-.004,.345),(d+.007,.345)],'Gunmetal',32)
        for a in [.255,.264,.301]:
            sleeve(m,0,0,0,[(-.11,a-.004),(-.121,a),(-.11,a+.004)],'Gunmetal',32)
        metal=IV if white else STEEL
        sleeve(m,0,0,0,[(.111,.207),(.094,.221),(-.099,.228),(-.119,.229),(-.125,.217),(-.116,.209),(-.047,.196)],metal,32)
        m.tube((0,.112,0),(0,-.047,0),.205,INK,28)
        m.tube((0,-.042,0),(0,-.065,0),.18,'Gunmetal',24)
        if not dish:
            m.tube((0,-.047,0),(0,-.108,0),.191,metal,28,.167)
        for j in range(spokes):
            a=j*tau/spokes
            with basis(m,0,0,0,a,'y'):
                if dish:
                    m.box((.153,-.105,0),(.132,.027,.027),metal,.005,rot=rotate(.204,'z'))
                else:
                    m.tube((.162,-.094,0),(.162,-.111,0),.017,INK,9)
        sleeve(m,0,0,0,[(-.084,.111),(-.132,.103),(-.142,.097),(-.153,.068),(-.158,.012)],STEEL,20)
        m.tube((0,-.112,0),(0,-.159,0),.053,metal,14,.045)
        for j in range(5):
            a=tau*(j+.5)/5.
            m.tube((.086*cos(a),-.113,.086*sin(a)),(.086*cos(a),-.155,.086*sin(a)),.013,STEEL,6)
def arch(m,x,y,z,r,w,col,depth=.067,low=.23):
    # Rolled wheel-arch lip and inner well.
    a=np.linspace(-low,pi+low,30)
    for d in (0,1):
        surf=[[(x+rr*cos(u),y+off,z+rr*sin(u))for u in a]for off,rr in ([(depth,r),(.005,r),(-.023,r+.012),(-.021,r+w*.69),(.002,r+w)] if d==0 else [(.005,r+w),(depth,r+w)])]
        weave(m,surf,col,False,True)
