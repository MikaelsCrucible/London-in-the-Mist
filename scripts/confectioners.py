"""A retail display with curved balustrades, pendants and picking tables.
Based on observations of the Swiss Court shop. No licensed character assets.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wardour import *
from craft import glass,TRI
from equipment import sphere
Y='Sunflower gloss';R0='Fire engine red';IRON='Black bronze';S='Nickel';IV='Ivory lacquer'
PALETTE=[R0,'Azure candy','Green candy',Y,'Roast','TPT orange']
def curve(m,a,b,r,z0,z1,mat,yoff=.0,count=32):
    arc=np.linspace(a,b,count+1)
    for p,q in zip(arc,arc[1:]):
        m.poly([(r*sin(v),-r*cos(v)+yoff,z)for v,z in ((p,z0),(q,z0),(q,z1),(p,z1))],TRI,mat)
def stair_well(m,x0,y0):
    with basis(m,x0,y0,.0,-.287):
        # Interpret the raised rail at the cut-out. The stair below is outside
        # the walkable public area. There is no invisible player route here.
        arc=np.linspace(-.649,4.028,31);r=2.913
        curve(m,arc[0],arc[-1],r,.21,1.026,'Plate • shop')
        curve(m,arc[0],arc[-1],r+.019,.031,.21,R0)
        for a,b in zip(arc,arc[1:]):
            for z0,w,mat in ((1.046,.027,S),(.179,.014,S),(.056,.011,IRON)):
                m.tube((r*sin(a),-r*cos(a),z0),(r*sin(b),-r*cos(b),z0),w,mat,8)
        for a in arc[::2]:
            x,y=r*sin(a),-r*cos(a)
            m.band(x,y,.596,.012,.908,S,8)
            for z0 in (.26,.394,.943):
                m.tube((x-.033*sin(a),y+.033*cos(a),z0),(x+.033*sin(a),y-.033*cos(a),z0),.026,S,8)
        curve(m,-1.682,3.348,3.267,3.362,4.614,Y)
        curve(m,-1.682,3.348,3.284,4.437,4.732,IRON)
        for k in range(4):
            a=.5*pi*k
            x,y=.697*cos(a),.697*sin(a)
            m.band(x,y,2.997,.017,3.343,S,7)
            for j in range(4):
                with basis(m,x,y,1.321+.724*j+.129*(k%2),.436*cos(k+j*.812)):
                    disc(m,0.,.0,.0,.32,PALETTE[(k+j)%6],.092,27)
                    m.arc(.0,-.009,.0,.286,.286,.0,2*pi,.013,'White tube',21,7)
                    type0(m,'m',0.,-.023,0.,.283,.247,'White tube',1,0,.014)
        for x0 in (-1.964,1.671):
            for k in (-1,1):m.band(x0+k*.237,-.91,3.788,.008,1.877,S,7)
            disc(m,x0,-.919,2.716,.628,Y,.118,32)
            m.arc(x0,-.922,2.716,.614,.614,0.,pi*2,.024,'Old gilt',32,6)
            type0(m,'PRINT YOUR',x0,-.936,2.938,.809,.117,'Roast',0,19,.009)
            type0(m,'MESSAGE',x0,-.936,2.757,.716,.139,'Roast',0,19,.009)
            type0(m,"m&m's",x0,-.936,2.517,.774,.187,'Roast',1,6,.009)
def trolley(m,x,y,a,w,seed):
    with basis(m,x,y,.0,a):
        m.box((.0,.0,.227),(w,.951,.437),R0,.026)
        for i in range(4):
            z0=.423+i*.346
            m.box((.0,.0,z0),(w+.034,.914,.061),IV,.009)
            m.box((.0,-.451,z0+.03),(w+.063,.047,.119),R0,.009)
            for k in (-1,1):
                m.box((k*(w*.5-.043),-.021,z0+.142),(.078,.932,.281),Y,.008)
                m.box((k*w*.252,-.478,z0+.03),(.171,.012,.063),IV,.003)
            for k in range(2):
                for j in range(11):
                    x0=(j-5)*w/12.4
                    mat=PALETTE[(seed+i+int(j/4))%6]
                    z=z0+.176+.018*cos(i+j*3.)
                    m.box((x0,-.324+.321*k,z),(w*.074,.169,.254),mat,.021,rotate(-.143,'x'))
                    if not k:
                        m.box((x0,-.401,z+.011),(w*.045,.021,.064),'Vellum',.003)
                        m.box((x0,-.401,z+.12),(w*.071,.024,.018),mat)
        for s in (-1,1):
            m.band(s*w*.39,.0,1.783,.021,.731,IRON,8)
        m.box((.0,.0,2.056),(w,.321,.387),R0,.016)
        m.box((.0,-.177,2.056),(w-.094,.032,.322),Y,.008)
        type0(m,'PICK & MIX' if seed%2 else 'CHOCOLATE',0.,-.206,2.057,w*.746,.182,'Roast',0,11,.012)
def store(m):
    stair_well(m,18.229,5.142)
    for k,(x0,y0,a,w) in enumerate([(3.219,2.143,.414,2.64),(8.084,3.451,-.548,2.387),(11.26,8.133,.014,3.244),
                   (19.629,11.287,.216,2.217),(6.133,11.127,-.324,2.738),(22.537,2.471,-1.197,1.687)]):
        trolley(m,x0,y0,a,w,k)
    for i in range(11):
        for y in (1.884,6.74,11.895):
            x0=1.618+2.141*i
            with basis(m,x0,y,4.178,.387*i):
                m.band(0.,0.,.24,.012,.492,IRON,7)
                with basis(m,z=-.014,ang=.36,axis='x'):
                    m.band(0.,0.,.0,.076,.177,IRON,12)
                    m.band(0.,0.,-.093,.063,.021,'White tube',11)
    for k in (2.91,8.17,13.431,16.367,21.914):
        m.box((k,7.873,4.451),(.087,14.383,.151),IRON,.011)
    for k in range(3):
        with basis(m,4.956+6.172*k,13.653,3.158,.19):
            m.box((0.,0.,.0),(3.121,.199,.77),Y,.023)
            m.box((0.,-.119,.0),(2.977,.069,.596),R0,.017)
            type0(m,('LONDON','CHOCOLATE','PICK & MIX')[k],0.,-.168,.0,2.611,.376,'White tube',0,8,.014)
