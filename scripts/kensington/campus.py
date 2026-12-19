"""The lawn, library and Sherfield elevations from the campus walking loop."""
from math import sin, cos, pi, tau
from random import Random

from forms import Model
from imperial import rod

COLORS = {
    'tint':'687984', 'mirror':'475567', 'toffee':'C2AE91', 'mullion':'999D9E',
    'sunblind':'A4A39A','riser':'A6C2BE','verdant':'648338','fresh':'9AA34F',
    'plane':'568035', 'moss':'526F29', 'lemon':'809B47','deep':'234723',
    'sage':'688051','crimson':'6A3940','fallen':'BE852F','dry':'9F6324',
    'rubber':'131516','postbox':'A43220','skyblue':'31608B','petal':'E5DB91'
}


def shopglass(m,w,z,rng):
    n=round(w/1.55)
    for i in range(n):
        x=(i+.5)*w/n-w/2
        m.panel(x,-.275,z/2-.23,w/n-.022,z+.4,rng.choice(['night','mirror','night']))
        m.box(x+w/(2*n),-.316,z/2-.39,.062,.127,z+.79,'gasket')
        if i%6==2:
            m.box(x,-.344,.84,.96,.067,.4,'ashlar')
        if i%5==1:
            m.box(x,-.34,z-.35,.81,.082,.05,'luminous')
    m.box(0,-.23,z-.02,w,.54,.72,'gasket')


def library(row,grade):
    w,h=row['length'],row['height']
    m=Model('Abdus Salam • east',row['xy'],grade(*row['xy']),row['angle'])
    m.box(0,.05,h/2-.58,w,.43,h+1.16,'night')
    rng=Random(row['id']+str(w))
    shopglass(m,w,3.44,rng)
    if w<10:
        m.name='Abdus Salam • glass fins'
        for s in (-1,1):
            m.box(s*(w*.5+.166),2,10.06,.72,5.31,20.84,'gasket')
            m.box(s*(w*.5+.234),2,9.97,.76,5.34,12.28,'frit')
            for j in range(32):
                m.box(s*(w*.5+.673),-.43+j*.151,9.97,.21,.04,12.22,'riser')
        for s in (-1,1):
            # The returns of the mapped projecting bay are too short to enter the facade list.
            m.box(s*(w*.5+.77),2.27,10,.29,5.62,21.93,'gasket')
            m.box(s*(w*.5+.95),2.27,9.97,.13,5.64,12.27,'riser')
            for j in range(37):
                m.box(s*(w*.5+1.04),-.505+j*.15,9.97,.15,.045,12.28,'opal')
        m.box(0,-.55,9.97,w+.14,.76,12.22,'frit')
        for j in range(39):
            x=w*(j/38-.5)
            m.box(x,-1.075,9.97,.047,.38,12.21,'riser')
            m.box(x,-1.265,9.97,.026,.018,12.22,'opal')
        for j in range(4):
            m.box(0,-1.11,3.9+j*4.064,w+.18,.32,.076,'metal')
        for side in (-1,1):
            for j in range(7):
                m.box(side*(w/2+.2),-.18*j,9.97,.34,.05,12.21,'riser')
        m.box(0,-.82,3.42,w+.4,1.21,.81,'gasket')
        m.text('ABDUS SALAM LIBRARY',0,-1.44,3.41,w-.43,.315)
        for x in (-1.57,0,1.57):
            m.box(x,-.53,1.43,.058,.19,2.87,'stainless')
            for s in (-1,1):
                m.post(x+s*.14,-.63,.87,1.69,.023,'stainless')
        for s in (-1,1):
            m.box(s*2.57,-.47,1.35,.75,.09,.99,'doorblue')
            m.box(s*2.57,-.524,1.36,.67,.033,.62,'enamel')
    else:
        n=round(w/1.63)
        for i in range(n):
            x=w*((i+.5)/n-.5)
            for j in range(3):
                m.box(x,-.338,5.54+3.42*j,w/n-.32,.536,3.413,'ashlar')
            u=x+w/(2*n)
            m.panel(u,-.215,8.97,.308,10.26,rng.choice(['mirror','tint','smoke']))
            for j in range(6):
                m.box(u,-.283,4.48+1.62*j,.31,.124,.11,'mullion')
        for z in (4.22,13.86):
            m.box(0,-.41,z,w,.46,1.15,'ashlar')
        m.box(0,-.17,14.47,w,1.23,.16,'enamel')
    top=16.25 if w<10 else 14.51
    n=round(w/1.49)
    for j in range(2):
        z=top+(h-top)*(.25+.50*j)
        for i in range(n):
            x=(i+.5)*w/n-w/2
            m.panel(x,-.384,z,w/n-.012,(h-top)/2,rng.choice(['mirror','mirror','tint']))
            m.box(x+w/(2*n),-.41,z,.039,.098,(h-top)/2,'aluminium')
        m.box(0,-.423,z+(h-top)/4-.09,w,.272,.206,'enamel')
    m.box(0,-.18,h+.17,w,.92,.47,'enamel')
    if 10<w<24:
        for i in range(6):
            x=w*(i/5-.5)
            m.post(x,.4,h+.1,h+1.43,.044,'aluminium')
        m.box(0,.4,h+1.4,w,.087,.105,'aluminium')
    return m


def sherfield(row,grade):
    w,h=row['length'],row['height']
    # The west end of this long wall runs through the library. Only build the exposed wing.
    width=min(99,w)
    offset=(w-width)/2
    a=row['angle']
    x0,y0=row['xy']
    xy=x0+cos(a)*offset,y0+sin(a)*offset
    m=Model('Sherfield • north side of lawn',xy,grade(*xy),a)
    rng=Random(1245)
    m.box(0,.24,h/2-1,width,.96,h+2,'night')
    shopglass(m,width,3.21,rng)
    n=round(width/1.46)
    for i in range(n):
        x=(i+.5)*width/n-width/2
        for j in range(4):
            z=5.46+4.24*j
            col=rng.choice(['mirror','mirror','mirror','tint','mirror','tint'])
            m.panel(x,-.354,z,width/n-.015,4.23,col)
            m.panel(x,-.371,z-1.47,width/n-.01,1.28,'spandrel')
            if rng.random()<.23:
                m.panel(x,-.369,z+1.714,width/n-.06,.74,rng.choice(['tint','sunblind','night']))
            for level in (-.85,1.28,2.03):
                m.box(x,-.409,z+level,width/n,.079,.049,'mullion')
        m.box(x+width/(2*n),-.447,11.86,.068,.193,17.1,'aluminium')
    m.box(0,-.36,20.56,width,.93,.661,'ashlar')
    # Stepped projecting bands leave the ground-level colonnade in shadow.
    for start,stop in [(-39,-10),(-8,21),(23,47)]:
        mid=(start+stop)/2
        for z in (2.86,5.88):
            m.box(mid,-1.66,z,stop-start,2.7,.46,'enamel')
        for i in range(round((stop-start)/2)):
            x=start+1+i*2
            m.panel(x,-2.799,4.27,1.992,2.72,'mirror')
            m.box(x-1,-2.81,4.27,.043,.073,2.78,'stainless')
        for i in range(5):
            m.box(start+1.6+i*(stop-start-3.2)/4,-2.46,1.01,.32,.52,3.43,'office')
    m.text('SHERFIELD BUILDING',-44,-.526,3.2,8.7,.32)
    return m


def stonework(xy,grade):
    for q in range(4):
        m=Model('Queen’s Tower • joinery',xy,grade(*xy),.136+q*pi/2)
        # Radial glazing bars, door boards, recessed bronze fittings and fluted pilasters.
        for j in range(7):
            m.box(0,-7.5-j*.31,-.28-j*.0855,5.819,.449,2.98-j*.171,'ashlar')
        for i in range(25):
            x=(i-12)*.175
            m.box(x,-6.889,3.695,.164,.055,4.68,'wood')
        for s in (-1,1):
            for j in range(3):
                m.box(s*1.02,-6.947,1.57+j*2.07,1.94,.074,.161,'oak')
            for j in range(4):
                m.box(s*(.12+j*.62),-6.95,3.66,.078,.081,4.64,'oak')
            m.post(s*.28,-7.04,2.02,2.73,.05,'gold')
            for x in (3.41,5.1):
                m.lathe(x*s,-7.21,[(1.15,.48),(1.54,.48),(1.66,.34),(1.79,.31),
                    (8.65,.28),(8.73,.42),(8.87,.42),(9.13,.49)],'portland',16)
                for i in range(11):
                    t=i*pi/10
                    m.post(x*s+.293*cos(t),-7.21-.293*sin(t),1.81,8.67,.031,'ivory',6)
            for z in (2.48,4.98,7.48):
                m.box(s*5.98,-7.27,z,.3,.46,.72,'gasket')
                m.box(s*5.98,-7.48,z,.235,.09,.55,'luminous')
        m.panel(0,-7.011,6.17,4.52,.17,'rail')
        for i in range(15):
            t=i*pi/14
            rod(m,(0,-6.98,6.29),(2.24*cos(t),-6.98,6.29+2.24*sin(t)),.025,'gasket')
        for z,w in [(10.9,14.48),(38.62,13.4),(49.36,13.32)]:
            for j in range(37):
                m.box(w*(j/36-.5),-w/2,z,.178,.314,.29,'portland')
        for s in (-1,1):
            for j in range(18):
                m.box(s*5.28,-6.31,13.92+1.317*j,1.02,.321,.18,'ivory')
        yield m


def frontage(row,grade):
    if row['style']=='library' and 1.4<row['angle']<1.9:
        return library(row,grade)
    if row['style']=='sherfield' and row['length']>90:
        return sherfield(row,grade)
