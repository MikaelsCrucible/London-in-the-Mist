"""Extend the original facade language to the playable outer districts.
Eight architectural families on the common 3.52 m bay. Four-by-four ISM
units retain every piece of joinery of a single bay, including the glass.
"""
import sys,functools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from joinery import *
from workshop import lamp,fan
from lettering import prism_xz
import shapely as sh

W,H=3.52,3.68
# Wall, local stone / metal trim, structural window style, X/Y sizes, centre.
KIT=[
('Portland','Dressed',0,.931,.917,1.854),     # ashlar
('Stock','Stone sash',1,.879,.945,1.855),     # London stock
('Brick red','Lime',4,.927,.911,1.82),        # Edwardian
('Limestone grey','Dressed',0,.846,.92,1.833),# pale stucco
('Slate','Steel',3,1.884,1.239,1.879),        # concrete pier & aluminium
('Lambeth stock','Stone',4,.999,.887,1.821),  # warehouse
('Inky','Nickel',2,2.08,1.368,1.842),         # curtain wall
('Rustication','Stone',3,1.71,1.133,1.874)]   # dressed office
def opening(m,k,x,z,w,h,depth=.199):
    wall=KIT[k][0]
    # Returns at the sides separate windows into actual masonry openings.
    left=x-w*.5;right=x+w*.5;low=z-h*.5;high=z+h*.5
    y=(.044-depth)*.5;dy=.044+depth
    m.rail(-W*.5,left,y,H*.5,dy,H,wall)
    m.rail(right,W*.5,y,H*.5,dy,H,wall)
    m.rail(left,right,y,low*.5,dy,low,wall)
    m.rail(left,right,y,(high+H)*.5,dy,H-high,wall)
    # A thin inner lining on each side lends depth at a grazing angle.
    for s in (-1,1):
        m.box((x+s*(w*.5-.018),-.103,z),(.045,.237,h+.066),'Reveals'if k!=6 else 'Rail',.005,shade=.46)
    m.box((x,-.098,high-.017),(w,.223,.043),'Reveals',.005,shade=.59)

def archivolt(m,x,y,z,rx,ry,material):
    # Low segmental arch infill. Stone is cut radially round the window,
    # following the inherited ten-piece hood mould.
    run=[(x+cos(a)*rx,z+sin(a)*ry)for a in np.linspace(0.,pi,19)]
    prism_xz(m,sh.Polygon(run),y,.233,material)
    m.arc(x,y-.012,z,rx*.907,ry*.863,0,pi,.017,'Reveals',19)
    m.box((x,y-.013,z),(rx*2+.061,.072,.056),'Stone sash',.007)
    m.tube((x,y-.022,z+ry*.382),(x,y-.058,z+ry*.382),.074,'Reveals',16,.058)
    for i in range(8):
        dx,dz=.046*cos(i*pi*.25),.046*sin(i*pi*.25)
        m.tube((x+dx,y-.05,z+ry*.382+dz),(x+dx,y-.064,z+ry*.382+dz),.019,'Stone sash',7,.009)

@functools.lru_cache
def bay(k,variant):
    wall,trim,style,sx,sz,z=KIT[k]
    m=Module();box=m.box
    # The face sits in front of the old skyline shell, which now acts as
    # distant massing behind an opaque casing. No tiled fake window remains.
    if k in (0,1,2,3,5):
        opening(m,k,0,z,1.797*sx,2.379*sz,.204)
    else:
        opening(m,k,0,z,1.621*sx,2.296*sz,.133)
    if k in(0,3):
        for j in range(8):
            y=(j+.5)*.435
            if y<.68 or y>3.113:
                box((0,-.202,y),(W-.002,.023,.012),'Reveals')
            else:
                for s in (-1,1):box((s*1.363,-.202,y),(.789,.023,.012),'Reveals')
            if j%2==0:
                for s in (-1,1):box((s*1.248,-.205,y+.21),(.014,.014,.413),'Reveals')
        for s in (-1,1):
            box((s*1.719,-.232,1.782),(.077,.103,3.508),trim,.008)
            box((s*.756,-.294,.546),(.171,.174,.284),trim,.014)
            box((s*.756,-.312,.426),(.197,.213,.074),'Reveals',.011)
    if k in (2,5):
        archivolt(m,0,-.237,z+1.198*sz,.922*sx,.437*sz,wall)
        for y in (.414,.521,2.844):
            box((0,-.218,y),(3.519,.063,.054),trim,.008)
        for s in (-1,1):
            for j in range(6):
                box((s*.881,-.256,.967+j*.342),(.169,.139,.218),trim,.009)
    if k==2:
        for s in (-1,1):box((s*1.661,-.231,1.799),(.177,.117,3.597),wall,.009)
    if k==1:
        # A soldier course over each opening, with cream string below.
        box((0,-.223,.485),(W,.064,.082),'Portland',.007)
        box((0,-.217,.391),(W,.043,.067),'Brick red',.005)
        for s in (-1,1):box((s*.734,-.23,.612),(.161,.153,.178),'Reveals',.009)
    if k==5:
        # Cast tie plates and the brick rebate of a converted stable.
        for s in (-1,1):
            m.tube((s*1.419,-.223,2.677),(s*1.419,-.278,2.677),.104,'Tarred iron',14)
            m.tube((s*1.419,-.277,2.677),(s*1.419,-.31,2.677),.041,'Bronze',6,smooth=False)
            box((s*1.703,-.233,H*.5),(.112,.173,H),wall,.008)
    if k in (4,6,7):
        for u in (-1.714,1.714):
            box((u,-.266,1.834),(.088,.333,3.668),trim,.009)
            box((u,-.443,1.838),(.037,.06,3.668),'Bronze'if k==4 else 'Rail',.006)
        box((0,-.172,.17),(W,.309,.287),'Rail' if k!=7 else trim,.008)
        box((0,-.196,.321),(W,.321,.045),trim,.006)
        box((0,-.207,3.543),(W,.336,.182),wall,.011)
        box((0,-.243,3.637),(W,.347,.04),trim,.004)
        if k==7:
            box((0,-.249,.286),(W,.271,.127),'Portland',.011)
            box((0,-.263,3.307),(W,.36,.154),'Stone sash',.009)
        if k==4:
            for j in [-1,1]:
                for l in range(5):box((j*.913,-.254,.165+l*.04),(1.297,.192,.014),'Steel',.003,rotate(.12,'x'))
    else:
        box((0,-.216,H-.092),(W,.079,.092),trim,.008)
        box((0,-.243,H-.037),(W,.147,.065),trim,.009)
        if k in (0,3,5):box((0,-.207,.041),(W,.068,.066),'Reveals',.008)
    return pk.union([m.block(),anchored(casement(style,variant),0,0,z,sx,1.,sz)])
@functools.lru_cache
def unitblock(k,n,h):
    pieces=[]
    pattern=[0,2,1,0,7,3,2,1,0,6,0,7,1,0,2,3,7,6,2,1,0,7,3,0]
    for j in range(h):
        for i in range(n):
            variant=pattern[(i+3*j+k*5+(n-1)*7+h)%len(pattern)]
            if h*n==1:variant=(0,1,2,7)[k%4]
            b=bay(k,variant)
            pieces.append(anchored(b,W*(i-(n-1)*.5),0,j*H,room=100+k*7+j*4+i))
    return pk.union(pieces)
@functools.lru_cache
def solid(k,ground=False):
    m=Module();wall,trim=KIT[k][:2]
    m.box((0,-.054,H*.5),(W,.182,H),wall)
    if not ground:
        m.box((0,-.177,H-.055),(W,.138,.101),trim,.009)
        if k not in(4,6,7):
            for y in (.261,.348):m.box((0,-.154,y),(W,.06,.053),'Reveals',.005)
    return m.block()
@functools.lru_cache
def lobby(k):
    m=Module();wall,trim=KIT[k][:2]
    # Deep backing around the doorway. Fittings are inserted separately.
    modern=k in(4,6,7)
    opening(m,k,0,1.575,2.684 if modern else 1.51,3.137,.201)
    m.box((0,-.119,.164),(W,.192,.44),'Slate' if modern else 'Tidal granite',.008)
    for s in (-1,1):
        if modern:
            for u in range(6):m.box((s*(1.385+u*.061),-.218,1.78),(.033,.207,3.549),trim,.008)
        else:
            x=s*1.179
            m.box((x,-.222,.282),(1.098,.112,.134),trim,.011)
            for j in range(7):
                m.box((x,-.168,.53+.386*j),(.782,.156,.361),wall,.014)
            m.box((s*.858,-.185,1.516),(.164,.251,2.992),trim,.009)
            if k in(0,3):
                m.band(s*.879,-.293,1.471,.092,2.261,trim,14)
                for z in (.303,2.633):m.band(s*.879,-.292,z,.137,.099,'Reveals',14)
        if s>0 and not modern:lamp(m,1.212,-.297,2.247,k%2)
    m.box((0,-.193,3.102 if not modern else 3.26),(W,.231,.163),trim,.012)
    m.box((0,-.249,3.201 if not modern else 3.393),(W,.348,.056),'Reveals',.007)
    m.box((0,-.221,H-.098),(W,.279,.144),trim,.011)
    m.box((0,-.238,H-.024),(W,.321,.045),'Roof lead',.008)
    return m.block()

def bake():
    for k in range(8):
        for n in (1,2,3,4):
            for h in (1,2,3,4):
                pk.binary(unitblock(k,n,h),'Proto',True,False)
        for b in (solid(k),solid(k,True),lobby(k)):pk.binary(b,'Proto',True,False)
        pk.log(k,'elevations',sum(q['triangles']for q in pk.all_meshes.values()))
