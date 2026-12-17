import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""River elevation. Removable panels with a deep stone soffit and a lighter
upper terrace. The shallow bow follows the inherited roof rather than altering
the footprint. Flags and print on the glass are newly drawn graphics."""
from riverhall import *
from math import hypot
FAR=-2.476
def face(x):
    return FAR-.816*(1.-((x-W*.5)/(W*.5))**2)
def blade(m,a,b,y,depth,z,height,mat,bevel=0,shade=0):
    t=face(b)-face(a);ang=atan2(t,b-a)
    m.box(((a+b)*.5,y+(face(a)+face(b))*.5,z),(hypot(t,b-a)+.002,depth,height),mat,bevel,rotate(ang,'z'),shade=shade)
def magazine(m,a,b,i):
    # A section through each double-glazed bay, at real metre scale. The
    # outer wall is transparent, with dark reveals and projection fins.
    x=(a+b)/2;shift=face(b)-face(a)
    with basis(m,x,(face(a)+face(b))*.5,0.,atan2(shift,b-a)):
        width=hypot(shift,b-a)
        # Transoms, drained sill and twin rubber seals.
        for z,h in [(5.187,.731),(6.821,2.314),(10.95,5.622)]:
            pane(m,0,0,z,width-.057,h,UP)
        for k,z in enumerate([4.791,5.603,8.05,13.794]):
            m.box((0.,-.019,z),(width,.194,.095 if k==2 else .061),A,.007)
            m.box((0.,-.052,z-.047),(width,.11,.019),D,.002)
            m.box((0.,-.129,z+.046),(width,.041,.018),Q,.005)
        for dx in [-.261*width,.261*width]:
            m.box((dx,.032,9.685),(.033,.058,8.173),S,.004)
        m.box((0.,.118,14.021),(width,.108,.449),D,.009)
        for j in range(6):
            m.box((0.,-.027,13.856+.071*j),(width-.079,.131,.026),S,.003,rotate(.327,'x'))
        m.box((0.,.039,4.855),(width-.062,.034,.035),'Light grey')
        m.box((0.,.056,4.927),(width-.062,.073,.032),D)
        for s in [-1,1]:
            f=s*(width/2-.057)
            m.box((f,.0,9.452),(.011,.158,9.40),D)
            m.box((f+s*.012,-.101,9.453),(.011,.039,9.39),Q,.003)
    # Wide cill. Horizontal lines have separate shadow, drip and cap courses.
    for d,w,z,h,k,bev,shade in [(1.97,4.041,4.212,.828,P,.015,.011),(.004,.098,4.59,.19,L,.01,.061),(-.04,.163,3.858,.085,L,.006,.022),(.008,.077,3.929,.018,A,.004,.038),(.013,.184,4.744,.098,A,.008,.009),(.066,.049,4.65,.029,D,.004,.034),(.031,.091,14.382,.214,L,.009,.018),(2.394,4.895,15.16,1.461,P,.021,.03),(-.044,.114,15.835,.167,L,.008,.019),(.003,.144,15.968,.102,A,.011,.025)]:
        blade(m,a,b,d,w,z,h,k,bev,shade+(i*437%15)*.0019)
    # Wrap the recess at the open upper storey, behind the stone parapet.
    blade(m,a,b,2.954,6.441,17.562,.367,L,.022,.019)
    blade(m,a,b,-.198,.207,17.479,.539,P,.014)
    blade(m,a,b,-.218,.273,17.795,.093,Q,.009)
    blade(m,a,b,-.19,.137,17.333,.099,L,.012)
    blade(m,a,b,.399,.067,17.38,.083,'Light grey',.009)
    if i%2==0:
        recess(m,(a+b)*.5,face((a+b)*.5)+.97,17.381,.094)
    # A secondary rhythm of interior louvres behind the clear lower band.
    if i<5 or i>=25:
        for z,h in [(6.818,2.312),(10.946,5.613)]:
            m.box(((a+b)*.5,1.438,z),(b-a-.013,.063,h),'Window',.003,shade=.112)
            for k in range(9):
                m.box((a+(k+.5)*(b-a)/9.,1.372,z),(.052,.129,h),'Cladding',.005,rotate(.136 if i>20 else -.082,'z'))
    else:
        # No completely black upper storeys. Suspended acoustic ribs and
        # actual warm pendants remain separated from the street glass.
        if i%2==0:
            x=(a+b)*.5
            for y in [-.18,1.007]:
                m.tube((x,y,11.704),(x,y,14.281),.014,D,6)
                m.band(x,y,11.711,.139,.234,'Tarnished copper',12,.094)
                m.band(x,y,11.577,.11,.021,'Interior light',12)
        for k in [-.969,-.474,.0,.474,.969]:
            m.box(((a+b)*.5+k,.64,13.876),(.116,4.048,.095),'Teak',.011)
        m.box(((a+b)*.5,1.467,10.236),(b-a+.004,.255,1.184),'Cladding',.024,shade=.193)
        m.box(((a+b)*.5,1.322,10.721),(b-a+.012,.189,.091),'Teak',.011)
        m.box(((a+b)*.5,1.331,9.717),(b-a+.012,.198,.059),'Dull lead',.006)
def terrace(m):
    for x in np.linspace(7.588,W-7.588,11):
        y=face(x)
        m.band(x,y+.656,16.604,.114,1.602,L,18)
        m.band(x,y+.656,17.339,.151,.122,L,16)
        m.band(x,y+.656,16.008,.146,.093,A,16)
    for t in [-1,1]:
        x=W*.5+t*34.186
        m.box((x,-.082,16.26),(5.888,3.771,2.692),'Window',.014)
        for j in range(-6,7):
            m.box((x+j*.442,-1.981,16.642),(.074,.108,1.677),L,.005)
    for i in range(21):
        x=8.474+i*2.93
        m.box((x,.959,16.512),(2.893,.191,2.006),'Window',.004)
        m.box((x-1.422,.793,16.62),(.083,.138,1.923),S,.006)
        m.box((x,.821,16.848),(2.951,.083,.044),A,.005)
def ends(m):
    for t in [-1,1]:
        x=W*.5+t*W*.5
        # Close the section at the exposed west and east ends.
        m.box((x,-.479,9.356),(1.191,4.377,11.441),P,.019)
        m.box((x-.163*t,-2.618,9.273),(.817,.248,11.449),L,.013)
        for z in np.linspace(4.16,14.968,14):
            m.box((x+.6*t,-.5,z),(.008,4.227,.012),A)
        m.box((x,-.712,15.109),(1.282,4.31,1.573),P,.016)
        m.box((x,-.588,17.494),(1.205,4.766,.564),P,.013)
def flags(m):
    # Tapered poles, halyards, toggles and sewn cloth. A quiet summer breeze.
    swatches=['993342','35666f','dd9c1b','275a77','d56847','d4d2c7','166153','854356','c5983f','333c59','ba4149','258182']
    for i in range(11):
        x=4.84+i*6.445;y=face(x)+.673;z=17.886
        m.band(x,y,z+.136,.166,.326,A,13,.134)
        m.band(x,y,z+2.307,.053,4.833,L,12,.026)
        orb(m,x,y,z+4.769,.053,.053,.059,Q,10,6)
        m.tube((x+.082,y,z+.206),(x+.046,y,z+4.684),.007,A,5)
        a=2.554+.209*sin(i*1.31)
        with basis(m,x,y,z+4.453,a):
            def wave(u,v):
                return (.041+u*2.178,.21*u*sin(7.731*u+v*.773+i*1.441)+.089*sin(12.9*u+v*1.21+i)*u,
                        -v*1.31-.477*u+.061*u*sin(v*3.266+u*10.3+i*.875))
            for row in range(4):
                for col in range(9):
                    p=[wave((col+j)/9,(row+k)/4)for j,k in [(0,0),(1,0),(1,1),(0,1)]]
                    ix=np.array([[0,1,2],[0,2,3]],'i')
                    chip=swatches[(i+2)%len(swatches)]if col>=5 and (row==1 or (i%3==1 and row==2)) else swatches[i]
                    with m.coat(chip):
                        m.poly(p,ix,T)
                        m.poly(p,ix[:,::-1],T)
            m.tube(wave(0.,0.),wave(0.,1.),.016,L,7)
def build(w):
    for group in range(3):
        m=Surface()
        for i in range(group*10,(group+1)*10):
            a=i*BAY;b=a+BAY
            magazine(m,a,b,i)
            if not i:continue
            m.box((a,face(a)-.004,9.498),(.089,.291,9.693),L,.008)
            m.box((a,face(a)-.152,9.481),(.039,.046,9.601),Q,.006)
            for z in [4.387,14.974,17.513]:
                m.box((a,face(a)-(.309 if z>16 else .059),z),(.011,.019,1.298 if z==14.974 else .487),A)
        w.add(RF,m)
    m=Surface();terrace(m);ends(m);flags(m);w.add(RF,m)
    for j,(eye,at,angle) in enumerate([((33.61,-54.,1.21),(38.682,1.112,5.366),78),((-4.,-17.,1.619),(26.,-1.78,6.783),82),((80.11,-21.671,5.234),(43.,-.147,7.549),74),((42.765,-13.293,1.719),(38.634,-1.5,7.843),79),((52.217,-48.079,11.531),(30.2,4.221,11.098),73),((70.,-35.,18.343),(41.,2.367,14.516),81)]):
        for sky in ([1,3,5] if j==0 else [1]):
            w.cameras.append(RF.view(7800+j,eye,at,angle,sky))
