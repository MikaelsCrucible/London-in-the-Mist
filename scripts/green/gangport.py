import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Frames, outer coaming, safety gate and portable hardware. The aperture sits
at the in-game landing plate. Reconstructed to meet that plate and freeboard."""
from deckchairs import *

def padeye(m,x,y,z,s=1):
    m.box((x,y,z),(.059,.112,.068),RAIL,.008)
    m.tube((x,y,z),(x,y+.162*s,z),.014,BEAM,8)
    m.tube((x-.043,y+.16*s,z),(x+.043,y+.16*s,z),.015,RAIL,9)
def slide(j):
    m=Surface()
    x=(8.192,8.959)[j]
    m.box((x,-2.559,2.57),(.754,.125,2.104),EDGE,.013)
    m.box((x,-2.627,2.565),(.698,.038,1.987),'Cill white',.008)
    m.box((x,-2.651,2.826),(.575,.021,1.194),SEAL,.011)
    m.box((x,-2.678,2.826),(.521,.042,1.133),'Pilot screen',.008)
    m.box((x,-2.668,2.829),(.514,.004,1.114),'Quayside blue')
    m.box((x,-2.651,1.793),(.607,.017,.337),'Nickel',.004)
    t=x+.269*(1-2*j)
    thread(m,[(t,-2.678,2.401),(t,-2.766,2.401),(t,-2.766,2.845),(t,-2.678,2.845)],.015,RAIL,9)
    m.box((x,-2.708,2.723),(.517,.011,.044),'Signal')
    return m

def entrance(m):
    # Sloped bow screen has a cut-out on the starboard side. Rebuild a flat
    # porch below and keep the 1.34 m gangway clear for a 2.10 m high opening.
    for x in [7.624,9.518]:
        m.box((x,-3.677,2.546),(.126,.151,2.246),PAINT,.016)
        m.box((x,-3.762,2.556),(.089,.042,2.089),EDGE,.008)
        m.box((x,-3.747,1.961),(.144,.048,.931),SEAL,.006)
        for j in range(4):
            m.tube((x,-3.789,1.675+.511*j),(x,-3.819,1.675+.511*j),.018,RAIL,7)
        for h in (1.916,2.48):padeye(m,x,-3.731,h,-1)
        thread(m,[(x,-3.899,1.867),(x,-3.899,2.456),(x,-3.869,2.527),(x,-3.74,2.527)],.023,RAIL,10)
        m.box((x,-3.674,1.511),(.208,.306,.108),PAINT,.015)
    m.box((8.57,-3.197,1.477),(1.833,1.293,.103),'Walkway',.012)
    m.box((8.57,-3.766,1.533),(1.823,.053,.015),'Signal',.004)
    for j in range(11):
        m.box((8.57,-3.652+.094*j,1.536),(1.727,.033,.014),SEAL,.003,shade=.102)
    m.box((8.57,-3.179,3.819),(2.096,1.441,.157),PAINT,.027)
    m.box((8.57,-3.814,3.669),(2.084,.202,.254),TRIM,.019)
    m.box((8.57,-3.897,3.899),(2.173,.045,.057),RAIL,.006)
    words(m,'UPPER DECK',8.57,-3.923,3.661,1.473,.125,'Ivory',0)
    for x in [7.669,9.478]:
        m.box((x,-3.913,3.668),(.116,.021,.051),'Deck light',.005)
    m.box((8.57,-3.298,3.687),(.884,.18,.096),'Quay cover',.009)
    m.box((8.57,-3.298,3.633),(.789,.117,.036),'Deck light',.009)
    # An open vestibule with a return stair to port. Doors synchronise with
    # the gangway. At berth the sightline passes through to the inner stair.
    for x in [7.415,9.73]:
        m.box((x,-2.452,2.517),(.794,.13,2.177),PAINT,.014)
        m.box((x,-2.694,2.603),(.123,.105,2.199),EDGE,.015)
        for t in range(5):
            m.box((x,-2.776,1.778+.191*t),(.129,.016,.05),SEAL,.004)
    m.box((8.576,-2.492,3.678),(2.984,.238,.195),EDGE,.019)
    m.box((8.576,-1.871,1.467),(1.882,1.535,.113),'Walkway',.015)
    m.box((8.552,-.927,2.291),(2.076,.108,1.771),TRIM,.008)
    for t in range(5):
        m.box((9.27-t*.367,-1.749,1.529+.118*t),(.374,1.328,.125),EDGE,.004)
        m.box((9.43-t*.367,-1.749,1.597+.118*t),(.041,1.246,.013),'Signal',.002)
    m.tube((7.636,-1.162,2.935),(9.417,-1.162,2.314),.038,RAIL,11)
    for x in [7.681,8.445,9.27]:
        m.tube((x,-.98,2.963-(x-7.614)*.349),(x,-1.187,2.942-(x-7.63)*.349),.022,RAIL,7)
    m.box((8.575,-1.044,2.862),(1.171,.074,.21),PAINT,.011)
    words(m,'UPSTAIRS',8.575,-1.092,2.862,.954,.125,TRIM,0)
    m.box((8.483,-2.279,3.425),(.839,.081,.046),'Deck light',.004)
    # Portlight and small angled fairing, above the swept deck planks.
    for x,dx in [(7.624,-1),(9.518,1)]:
        m.box((x,-3.113,3.55),(.106,1.228,.154),PAINT,.011)
        for z in [1.63,1.921,2.882]:
            m.tube((x,-3.69,z),(x,-2.524,z),.018,RAIL,8)
        m.tube((x,-2.571,1.522),(x,-2.571,3.748),.036,RAIL,8)
    # Finish the wedge sliced from the outer starboard windshield.
    m.tube((7.567,-4.066,3.89),(7.568,-3.654,3.656),.049,PAINT,9)
    m.tube((9.581,-3.66,2.656),(9.58,-3.727,3.723),.037,BEAM,9)

def lifeboxes(m):
    # Visible orange flotation jackets in a ventilated cage on the side of
    # the access hood. A brushed rim surrounds the slatted aluminium.
    for s in [1,-1]:
        x=-6.404;y=4.184*s;z=4.713
        with basis(m,x,y,z,pi if s>0 else 0.):
            m.box((0.,0.,0.),(2.631,.121,1.112),TRIM,.031)
            for j in range(7):
                t=(j-3)*.356
                for u in range(4):
                    t0=-.346+.229*u
                    with m.coat('cd5d23' if (u+j)%4 else 'e36826'):
                        m.box((t,-.127,t0),(.331,.109,.196),'Dressed',.038)
                    m.box((t+.074,-.187,t0),(.022,.014,.185),SEAL,.003)
                    m.box((t-.062,-.188,t0+.046),(.078,.012,.028),'Ivory',.003)
            for j in range(8):
                t=(j-3.5)*.357
                m.box((t,-.186,0),(.038,.084,1.07),RAIL,.003)
                if j%3==0:
                    for z0 in [-.347,.347]:
                        m.tube((t,-.216,z0),(t,-.25,z0),.011,BEAM,6)
            for j in [-.541,-.254,.0,.254,.541]:
                m.tube((-1.297,-.217,j),(1.297,-.217,j),.015 if abs(j)<.4 else .029,RAIL,8)
            m.box((0,-.243,.413),(.953,.042,.195),TRIM,.013)
            words(m,'LIFEJACKETS',0,-.27,.418,.859,.106,'Ivory',0)
            m.box((0,-.107,.551),(2.71,.342,.063),PAINT,.013)
            m.box((0,-.107,-.559),(2.71,.314,.071),EDGE,.013)

def stern(m):
    # Ribs, mouldings and lettering at the stern-facing inside of the solid bulwark.
    for s in [1,-1]:
        m.box((-11.635,s*3.926,4.553),(5.024,.029,.696),'Quay cover',.016,shade=.109)
        m.box((-11.635,s*3.887,4.305),(5.024,.079,.133),EDGE,.013,shade=.167)
        m.box((-11.635,s*3.882,5.108),(5.024,.052,.076),TRIM,.006)
        for x in [-13.765,-12.511,-11.278,-10.043,-9.143]:
            m.box((x,s*3.871,4.658),(.068,.091,.861),PAINT,.01)
            for z in [4.326,4.654,4.974]:
                m.tube((x,s*3.824,z),(x,s*3.801,z),.017,RAIL,7)
        # Service cabinet under the float tubes and real upper-deck safety notices.
        x=-10.267 if s==1 else -10.982
        with basis(m,x,s*3.748,4.746,0. if s==1 else pi):
            m.box((0.,0.,0.),(.861,.151,.519),PAINT,.019)
            m.box((0.,-.085,0.),(.769,.016,.428),TRIM,.006)
            words(m,'PLEASE HOLD',0.,-.101,.076,.669,.081,'Ivory',0)
            words(m,'THE HANDRAIL',0.,-.101,-.072,.654,.084,'Ivory',0)
            for b in [-.334,.334]:m.tube((b,-.073,.153),(b,-.101,.153),.011,RAIL,7)
    m.box((-13.883,0.,4.634),(.108,7.763,.816),PAINT,.026,shade=.043)
    with basis(m,-13.752,0.,4.749,pi*.5):
        m.box((0.,.035,.0),(2.481,.091,.507),'Quayside blue',.019)
        words(m,'RIVER CRUISES',0.,-.014,.073,2.083,.192,'Ivory',0)
        words(m,'L O N D O N',0.,-.015,-.123,.914,.079,'Signal',0)
        for x in [-2.221,2.221]:
            loop(m,x,-.061,0.,.316,.316,.075,HOT,28,8)
            for i in range(4):
                a=pi*.25+i*pi*.5
                pt=np.array([x+.316*cos(a),-.061,.316*sin(a)])
                v=np.array([-sin(a),0.,cos(a)])
                m.tube(pt-v*.059,pt+v*.059,.079,'Ivory',9)
def fittings():
    m=Surface();seats(m);walking(m);entrance(m);lifeboxes(m);stern(m);return m
