import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Seasonal shelter, tables and rails behind the Queens Walk entrance."""
from summergate import *
from kit import mug,glass
from math import sqrt
import numpy as np
BAR=GATE.child('Between the Bridges • garden bar',-11.438,13.881,.0,-.056)
def table(m,r,k):
    # Angled wooden trestle pairs, steel washers, screw heads and under-seat runners.
    w=1.856+r.uniform(-.112,.176);l=w*.349
    for s in [-1,1]:
        x=s*l
        for t in [-1,1]:
            m.box((x,t*.369,.368),(.061,.103,.81),W,.007,rot=rotate(.58*t,'x'))
            m.box((x,t*.633,.239),(.065,.081,.484),W,.007)
            m.box((x,t*.61,.409),(.081,.337,.079),W,.008)
            for z,y in [(.362,.391),(.62,.193),(.402,.641)]:
                m.tube((x-.042*s,t*y,z),(x+.049*s,t*y,z),.018,U,6)
            m.tube((x*.29,t*.221,.69),(x,t*.396,.359),.017,Z,7)
        for z,y in [(.644,.627),(.362,1.511)]:
            m.box((x,0.,z),(.069,y,.096),O,.008)
        for j in [-1,1]:
            m.box((0.,s*.635+j*.067,.464),(w,.121,.053),O if s==1 else W,.006,shade=r.uniform(.002,.109))
    for j in range(5):
        y=(j-2)*.1535
        m.box((0.,y,.739),(w,.143,.081),O if j%3 else W,.006,shade=r.uniform(.003,.089))
        for u in [-l,l]:m.band(u,y,.781,.006,.004,E,6)
    for s in [-1,1]:
        m.box((0.,s*.177,.609),(2*l,.044,.079),W,.005)
        for u in [-l,l]:
            for j in [-1,1]:m.band(u,s*.635+j*.067,.491,.006,.004,E,6)
    # Scattered traces of use. Keep three tables clear.
    if k%5 in (1,3,4):
        for i in range(1+(k%2)):
            x=[-.324,.383][i]+r.uniform(-.056,.051);y=r.uniform(-.169,.169)
            with m.coat('aa702a'):
                m.band(x,y,.856,.028,.131,G,15,.04)
            m.band(x,y,.918,.041,.018,L,15)
            m.band(x,y,.846,.032,.136,V,15,.044)
            m.band(x,y,.925,.045,.007,U,15)
        m.box((.639,-.191,.787),(.161,.115,.004),L,.001,rot=rotate(.281,'z'))
        m.box((.642,-.197,.792),(.13,.084,.003),'Quay cover',.001,rot=rotate(-.143,'z'))
def umbrella(m,k):
    radius=[1.953,1.831,1.756,1.856][k%4]
    tilt=[.0,.06,-.062,.1][k%4]
    m.band(0,0,1.56,.035,3.07,O,12,.028)
    for z in [.14,.881,1.797,1.904,2.987,3.139]:
        m.band(0,0,z,.062,.033,U,12)
    m.band(0.,0.,.113,.252,.064,STEEL,15)
    m.band(0.,0.,.159,.082,.168,STEEL,15)
    for i in range(8):
        a=pi*i/4+tilt
        v=np.array([cos(a),sin(a),0.]);u=np.array([cos(a+pi/4),sin(a+pi/4),0.])
        e=np.array([0.,0.,3.078]);f=np.array([0.,0.,2.318])
        m.tube(e,v*radius+f,.019,O,7)
        m.tube((0.,0.,1.918),v*radius*.57+f*.57+e*.43,.017,U,7)
        cloth=[];hem=[]
        for t in np.linspace(.034,1.,9):
            row=[]
            for x in np.linspace(0.,1.,9):
                sag=.051*sin(x*pi)*sin(t*pi)+.034*sin(x*pi)*t*t
                p=(v*(1-x)+u*x)*t*radius+f*t+(1.-t)*e-[0.,0.,sag]
                row.append(p)
            cloth.append(row)
        with m.coat(['a42e2f','a9302c','ae342d','90262b'][k%4]):
            skins=np.array(cloth)
            weave(m,skins,G,False,flip=True)
            weave(m,skins-[0.,0.,.0051],G,False,flip=False,shade=.052)
            bottom=skins[-1].copy()
            bottom[:,2]-=.132+.008*np.sin(np.arange(9)*pi*.77)
            weave(m,[skins[-1],bottom],G,False)
            weave(m,[skins[-1]*[.995,.995,1],bottom*[.995,.995,1]],G,False,flip=True)
            thread(m,bottom,.009,G,6)
        thread(m,[p[0]+[0.,0.,.009]for p in cloth],.008,'Bordeaux',5)
        orb(m,*(v*radius+f),.022,.022,.034,Z,8,5)
    m.band(0,0,3.106,.121,.087,O,12,.083)
    orb(m,.0,.0,3.179,.061,.061,.076,T,11,7)
def kitchen(w):
    m=Surface();nav=Module();r=Random(6527)
    m.box((0.,0.,.133),(8.316,2.618,.274),STEEL,.022)
    m.box((0.,1.037,.415),(8.302,.537,.402),O,.008)
    m.box((0.,-1.057,.416),(8.302,.482,.346),STEEL,.008)
    for s in [-1,1]:m.box((4.064*s,.0,.355),(.159,2.61,.267),STEEL,.007)
    m.box((0.,.0,2.838),(8.418,2.702,.226),STEEL,.012)
    m.box((0.,1.226,1.627),(8.302,.129,2.211),O,.008)
    m.box((0.,-1.034,.827),(8.312,.529,.585),STEEL,.008)
    m.box((0.,-1.327,1.136),(8.319,.67,.097),O,.012)
    for s in [-1,1]:
        m.box((s*4.061,0.,1.661),(.116,2.56,2.542),Z,.017)
        for j in range(17):
            y=(j-8)*.1491
            m.box((s*4.135,y,1.639),(.077,.076,2.364),Z,.021)
        for x in [s*4.035,s*1.347]:
            m.box((x,-1.291,1.67),(.093,.113,2.391),Z,.007)
    for z in [.143,.94,2.642]:
        m.box((0.,-1.309,z),(8.329,.047,.083),Z,.005)
    for j in range(69):
        x=.119*(j-34)
        m.box((x,-1.346,.547),(.111,.047,.682),W if j%3 else O,.007,shade=r.uniform(.083,.271))
        m.box((x,1.311,1.551),(.064,.067,2.328),STEEL,.012,shade=r.uniform(.041,.188))
    for j in range(38):
        m.box((0.,(j-18.5)*.067,2.989),(8.257,.037,.066),Z,.012)
    # Hatches lifted over the serving counter.
    for j in range(3):
        u=(j-1)*2.682
        m.box((u,-1.876,2.733),(2.654,1.194,.092),STEEL,.017,rot=rotate(-.077,'x'))
        m.box((u,-1.921,2.664),(2.147,.055,.021),P,.004)
        for v in [-1.236,1.236]:
            m.tube((u+v,-1.301,1.929),(u+v,-2.332,2.698),.021,U,7)
        for z in [1.297,1.683,2.052]:
            m.box((u,.873,z),(2.586,.319,.043),W,.005)
            m.box((u,.709,z+.028),(2.47,.021,.026),U,.004)
            for k in range(18):
                x=u+(k-8.5)*.131;y=r.uniform(.856,.932)
                if r.random()<.18:continue
                dye=r.choice(['Bottle green','Dark glass','Bronze','Bordeaux','Marine']) if 'Bottle green' in pk.palette else r.choice(['Dark glass','Bronze','Bordeaux','Marine'])
                h=r.uniform(.156,.223)
                m.band(x,y,z+.023+h*.5,.039,h,dye,8)
                m.band(x,y,z+.035+h,.039,.026,dye,8,.016)
                m.band(x,y,z+.071+h,.016,.051,dye,8)
                m.band(x,y,z+.125,.041,.067,r.choice([L,O,'Quay cover']),8)
        for k in range(6):
            x=u+.342+.051*k
            m.band(x,-1.045,1.235+k*.019,.047,.097,L,9,.059)
        for i in [-1,0,1]:
            x=u+.142*i-.542
            m.band(x,-1.209,1.362,.026,.349,T,10)
            m.tube((x,-1.206,1.524),(x,-1.316,1.524),.049,T,10)
            m.tube((x,-1.312,1.524),(x,-1.32,1.524),.038,L,9)
            m.tube((x,-1.215,1.533),(x,-1.166,1.643),.017,Z,8)
        m.box((u+.612,-1.236,1.273),(.231,.178,.153),Z,.014)
        m.box((u+.611,-1.295,1.432),(.251,.044,.168),'Dark glass',.009,rot=rotate(-.243,'x'))
    for j,letter in enumerate('BAR'):
        x=(j-1)*.826
        m.box((x,0.,3.129),(.081,.079,.636),Z,.007)
        m.box((x,-.297,3.441),(.798,.084,.865),STEEL,.016)
        words(m,letter,x,-.356,3.47,.519,.676,L,0)
        for v in [-.357,.357]:
            for i in range(6):
                m.tube((x-.327+.131*i,-.342,3.455+v),(x-.327+.131*i,-.382,3.455+v),.023,BULB,8)
    nav.box((0.,0.,1.46),(8.344,2.643,3.002),STEEL)
    nav.box((0.,-1.38,.622),(8.311,.477,1.212),STEEL)
    w.add(BAR,m,nav)
    for j in [-2.51,0.,2.51]:warm(w.p,BAR,j,-.311,2.622,(j,.683,1.44),137,87,(1.,.717,.443))

def bulbs(m,a,b,sag=.424):
    start=np.asarray(a);end=np.asarray(b)
    def pos(t):return start+(end-start)*t-[0.,0.,4*t*(1.-t)*sag]
    n=int(np.linalg.norm(end-start)/.487)
    thread(m,[pos(j/(n*2))for j in range(2*n+1)],.011,Z,6)
    for j in range(1,n):
        x,y,z=pos(j/n)
        m.band(x,y,z-.044,.023,.092,Z,7,.015)
        orb(m,x,y,z-.126,.037,.037,.052,BULB,8,5)
def strings(w):
    m=Surface();n=Module()
    ends=[(-3.071,1.646,4.439),(-3.732,10.921,4.529),(-9.359,.387,4.291),(-14.871,10.823,4.439),(-18.353,2.074,4.281),
          (-21.437,10.625,4.821),(-20.184,16.237,4.762),(-28.515,14.317,4.698)]
    for x,y,z in ends:
        m.band(x,y,.059,.284,.124,STEEL,13,.261)
        m.band(x,y,.303,.107,.509,STEEL,10,.073)
        m.band(x,y,z*.5,.047,z+.136,STEEL,10,.031)
        m.band(x,y,z,.057,.131,C,10)
        for a in np.linspace(.0,tau,6,endpoint=False):
            m.band(x+.214*cos(a),y+.214*sin(a),.126,.016,.016,U,6)
        n.band(x,y,z*.5,.079,z,W,6)
    for a,b in [(0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4),(4,5),(3,5),(5,6),(6,7),(5,7)]:
        bulbs(m,ends[a],ends[b],.314+np.linalg.norm(np.subtract(ends[a],ends[b]))*.021)
    w.add(GATE.child('Summer courtyard lighting'),m,n)
def garden(w):
    r=Random(4521)
    centres=[(-5.573,3.614,.319),(-8.391,8.621,-.161),(-11.391,3.827,.039),(-16.237,6.064,.263),
            (-7.996,3.012,.321),(-11.227,8.242,.053),(-14.219,3.226,-.061),(-4.081,7.034,.223),(-18.638,7.942,-.217)]
    for k,(x,y,a) in enumerate(centres):
        m=Surface();n=Module()
        h=GATE.child('Riverside picnic bench %02d'%k,x,y,0.,a)
        table(m,r,k);n.box((0.,0.,.421),(1.91,1.466,.839),W)
        if k<4:umbrella(m,k)
        # Close-up occlusion at the joints, never on transparent beer glasses.
        if k<4:n.band(0.,0.,1.536,.055,2.334,W,8)
        w.add(h,dress(m,'fair',rays=22,scale=2.931),n)
    # Mixed height screen in front of black walls and between the roots.
    for k,(x,y,a) in enumerate([(1.14,6.441,.419),(-4.791,12.497,-.361),(-18.383,13.922,.0),(-12.014,16.086,.0),(-20.233,10.81,.0)]):
        h=GATE.child('Floral trough %02d'%k,x,y,0.,a)
        m=Surface();n=Module()
        for u in [-.453,0.,.453]:
            shrub(m,u,.0,.012,.295,r,W,.851+r.random()*.228)
        n.box((0.,0.,.375),(1.361,.533,.759),W)
        w.add(h,m,n)
def build(w):
    strings(w);garden(w);kitchen(w)
    for k,(p,q)in enumerate([((-.037,2.389,1.671),(-10.311,6.429,1.353)),((-6.693,6.837,1.741),(-10.516,12.12,1.80)),((-12.394,9.211,1.71),(-11.58,13.291,1.768)),((-3.191,4.433,1.658),(-5.128,3.691,1.057)),((-10.027,6.093,1.666),(-1.173,1.921,1.941)),((-13.781,-10.278,1.806),(-9.347,4.62,2.288))]):
        for sky in ([1,3,5]if k in (0,1,4)else [1]):w.cameras.append(GATE.view(7350+k,p,q,81.,sky))
    w.p.notes.append('Reconstructed seasonal seating and string lights inside the riverside event frontage. The interior arrangements are approximations. Collision excludes the bulbs and canopy, with full contact at each table and upright.')
