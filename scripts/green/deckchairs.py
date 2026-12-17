import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Deck hardware in metres in the moving frame of the London Eye sightseeing boat."""
from ornament import *
from kit import words
RAIL='Nickel';HOT='Tangerine';BEAM='Steel';SEAL='Rubber';TRIM='Quayside blue'
PAINT='Hydrofoil';EDGE='Dull lead'
Z=4.198

def oldrows():
    for s in [-1,1]:
        for k in range(16):
            for j,y in enumerate([.842,1.356,1.867,2.379,2.89,3.402]):
                if k<4 and y>1.609 or k>13 and y<2.525 or (s==1 and 4<=k<=8 and y>2.291):continue
                yield k,j,(-10.794+.926*k,s*y,Z)
def supports(m,x,y):
    m.box((x-.024,y,Z+.017),(.316,.077,.031),EDGE,.009)
    m.tube((x-.105,y,Z+.028),(x+.038,y,Z+.368),.031,BEAM,9,.021)
    m.tube((x+.101,y,Z+.013),(x+.004,y,Z+.274),.023,BEAM,8)
    for t in [-.124,.119]:m.band(x+t-.024,y,Z+.034,.013,.011,RAIL,6)
def seats(m):
    count=0;groups={}
    for i,j,(x,y,z) in oldrows():
        # Clear three short windows at the rail for passengers looking out.
        if (y<0 and i in [5,6,10,11] and j>3) or (y>0 and i in [11,12] and j>3): continue
        count+=1
        high=i%4==0
        tone='Red moquette' if high else 'Navy moquette'
        groups.setdefault((i,y>0),[]).append(y)
        # A continuous swept seat and back with a rounded top rail, rolled
        # front lip, bilateral shell and a subtle open drain gap at the base.
        path=[(.223,.395,.174),(.24,.421,.205),(.196,.446,.222),(.073,.44,.226),(-.069,.427,.222),(-.155,.441,.22),(-.179,.482,.213),(-.207,.599,.211),(-.216,.723,.212),(-.253,.851,.209),(-.267,.904,.182),(-.273,.913,.148)]
        rows=[]
        for u,t,b in path:
            row=[]
            for f in [-1.,-.891,-.57,0.,.57,.891,1.]:
                bend=f*f
                row.append([x+u+bend*(.002 if t<.452 else .031),y+f*b,z+t+.026*bend*(t<.583)-.023*bend*(t>.879)])
            rows.append(row)
        inner=np.array(rows)
        outer=inner.copy();outer[:6,:,2]-=.023;outer[6:,:,0]-=.027;outer[5,:,0]-=.013;outer[6,:,2]-=.014
        # v points across the seat, and u from the sloping front to the back.
        weave(m,inner,tone,False,shade=.02*(1+sin(43*x+116*y)))
        weave(m,outer,tone,False,flip=True,shade=.122)
        for side in [0,-1]:weave(m,[inner[:,side],outer[:,side]],tone,False,flip=side==0,shade=.053)
        for u in [0,-1]:weave(m,[inner[u],outer[u]],tone,False,flip=u!=0)
        # Brushed steel back handle, rolled joints and paired drainage grooves.
        yb=y-.14;yt=y+.14
        thread(m,[(x-.275,yb,z+.735),(x-.321,yb,z+.735),(x-.335,yb+.019,z+.735),(x-.335,yt-.019,z+.735),(x-.321,yt,z+.735),(x-.275,yt,z+.735)],.012,RAIL,6)
        for s in [-1,1]:
            v=y+s*.091
            m.box((x-.001,v,z+.442),(.147,.012,.006),TRIM if not high else 'Bordeaux',.002)
            m.tube((x-.279,y+.164*s,z+.712),(x-.246,y+.164*s,z+.712),.014,EDGE,6)
        m.box((x-.163,y,z+.378),(.093,.358,.061),BEAM,.009)
    for (i,side),q in groups.items():
        x=-10.794+.926*i
        m.tube((x+.017,min(q)-.165,Z+.351),(x+.017,max(q)+.165,Z+.351),.037,EDGE,10)
        m.tube((x-.164,min(q)-.154,Z+.362),(x-.164,max(q)+.154,Z+.362),.028,BEAM,8)
        for y in (q[0],q[-1]) if len(q)>1 else q:supports(m,x,y)
        for y,b in [(min(q),-1),(max(q),1)]:
            u=y+b*.228
            thread(m,[(x-.162,u,Z+.361),(x-.225,u,Z+.589),(x-.211,u,Z+.644),(x-.179,u,Z+.662),(x+.156,u,Z+.662),(x+.176,u,Z+.633),(x+.037,u,Z+.358)],.0156,RAIL,7)
            m.box((x-.004,u,Z+.671),(.319,.039,.036),SEAL,.011)
    print(count,'folded passenger shells')
def walking(m):
    # Drainable nonslip strips set flush with the 420.20 cm moving contact surface.
    # The aisle and stern deck are left completely open to the player.
    for y in [-.489,.489]:
        m.box((-3.783,y,Z+.008),(15.511,.037,.009),'Signal',.003,shade=.141)
        for j in range(5):
            m.box((-3.673,y*(.18+.151*j),Z+.007),(15.288,.009,.008),'Steel tubes',.002,shade=.209)
    for x in [-13.81,-11.539,-7.152,-1.457,3.488]:
        w=7.68 if x<-11.45 else .871
        m.box((x,0.,Z+.007),(.033,w,.012),'Quay cover',.002)
        for k in [-.456,.456]:m.band(x,w*k,Z+.016,.011,.008,EDGE,7)
    for x in [-13.18,-12.07]:
        for s in [1,-1]:
            y=3.721*s
            m.box((x,y,Z+.009),(.921,.177,.019),SEAL,.006)
            for j in range(23):m.box((x+.037*(j-11),y,Z+.019),(.024,.159,.014),BEAM,.004,shade=.193)
    for x in [-13.424,-10.213,-4.881,.163,3.46]:
        for s in [-1,1]:
            y=s*3.964
            m.box((x,y,Z+.462),(.085,.069,.956),PAINT,.008,shade=.08)
            for z in [.182,.813]:m.tube((x,y,Z+z),(x,y-s*.046,Z+z),.014,RAIL,7)
    # Paired polished top rails are continuous at both stern corners.
    for s in [-1,1]:
        for z in [4.46,4.772,5.053]:
            m.tube((-14.034,s*3.951,z),(-8.762,s*3.951,z),.015,RAIL,7)
        m.tube((-14.036,s*3.95,5.31),(6.197,s*3.95,5.31),.03,RAIL,11)
        for x in [-13.779,-12.66,-11.32,-10.173,-9.046]:
            m.tube((x,s*3.951,4.199),(x,s*3.951,5.307),.024,RAIL,9)
