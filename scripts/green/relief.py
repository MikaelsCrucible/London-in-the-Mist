import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""The bronze cast in the Victoria Embankment memorial.
Modelling in metres, facing the pavement. Small features are the same
weathered metal as the cast. Static architectural ornament, no skeleton."""
from ornament import *
from foundry import casting,tether
BR='Black bronze'
BR2='Bronze'
BR3='Tarnished copper'
def sitter(m):
    # The coat and collar disappear into the circular recess. Distinct planes
    # along the lapel and shirt allow the low-angle glint of the bronze to show.
    casting(m,[(-.269,.0,-.013,.044,.053),(-.252,.0,-.010,.177,.099),
        (-.196,.0,-.013,.236,.110),(-.145,.0,-.005,.217,.092),
        (-.097,.0,.004,.114,.074),(-.069,.0,.004,.079,.071),(-.042,.0,.005,.066,.059)],BR,42,.026)
    m.band(0.,.0,-.074,.067,.144,BR,29,.052)
    for s in (-1,1):
        outline=[(.006,-.253),(.093,-.101),(.151,-.133),(.118,-.168),(.164,-.158),(.177,-.179),(.073,-.237)]
        pierce(m,[(s*x,z) for x,z in outline],-.137,.089,BR)
        tether(m,[(s*x,y,z)for x,y,z in [(.011,-.139,-.254),(.074,-.138,-.163),(.092,-.132,-.097),(.083,-.083,-.067)]],[.005,.007,.009,.006],BR2)
        pierce(m,[(s*.057,-.082),(0.,-.127),(s*.043,-.164),(s*.083,-.116)],-.105,.041,BR2)
        with basis(m,s*.022,-.112,-.134,s*.141,axis='y'):
            orb(m,0.,.0,.0,.022,.008,.015,BR,13,7)
    pierce(m,[(.0,-.131),(.022,-.158),(.004,-.225),(-.021,-.157)],-.129,.023,BR)
    orb(m,.0,-.129,-.142,.016,.011,.015,BR2,12,7)
    with basis(m,.0,-.027,-.005,.127):
        # Narrow cheeks and a high bald crown on a turned axis.
        casting(m,[(-.079,.0,-.022,.019,.025),(-.072,.0,-.031,.052,.052),
            (-.042,.0,-.012,.076,.078),(.013,.0,-.005,.089,.096),(.051,.0,.0,.099,.098),
            (.092,.0,.0,.094,.109),(.143,.0,.003,.087,.09),(.181,.0,.008,.056,.064),
            (.193,.0,.01,.032,.039),(.198,.0,.009,.002,.004)],BR,43)
        casting(m,[(-.016,.0,-.116,.009,.009),(-.002,.0,-.112,.022,.022),(.011,.0,-.112,.019,.023),
                   (.031,.0,-.106,.014,.021),(.061,.0,-.092,.013,.012),(.092,.0,-.082,.008,.008)],BR,17)
        for s in [-1.,1.]:
            orb(m,s*.099,.003,.027,.019,.021,.04,BR,15,8)
            orb(m,s*.019,-.111,.001,.011,.009,.009,BR,13,8)
            orb(m,s*.045,-.073,.014,.033,.019,.029,BR,16,8)
            # Eye sockets delineated by eyelids projecting just clear of the brow.
            orb(m,s*.04,-.090,.043,.019,.009,.009,BR,15,8)
            tether(m,[(s*.012,-.107,.058),(s*.029,-.106,.067),(s*.049,-.098,.068),(s*.072,-.076,.059)],
              [.004,.009,.009,.002],BR2)
            for j in (1,-1):
                tether(m,[(s*.022,-.099,.044),(s*.04,-.100,.044+j*.007),(s*.06,-.086,.045)],[.001,.003,.001],BR2)
            # Ear helix, hair over the temple and backing locks.
            tether(m,[(s*.095,-.016,.039),(s*.11,-.009,.062),(s*.119,-.004,.044),(s*.11,-.012,.006),(s*.10,-.014,-.004)],[.002,.005,.006,.004,.003],BR2)
            for j in range(4):
                x=.086+j*.004
                tether(m,[(s*(x-.02),.029,.153-j*.009),(s*x,.013,.135-j*.012),(s*(x+.012),-.016,.108-j*.009),
                    (s*(x+.012),-.034,.09-j*.011),(s*(x+.006),-.016,.056-j*.011)],[.003,.01,.012,.011,.002],BR if j!=2 else BR2)
            for j in range(4):
                a=.009*j
                tether(m,[(s*.004,-.115,-.009-a*.219),(s*(.017+a),-.123,-.015-a*.12),
                     (s*(.044+a),-.107,-.022+a*.07),(s*(.061+a),-.085,-.014+a*.292),
                     (s*(.058+a),-.083,-.008+a*.31)], [.003,.007,.009,.005,.001],BR if j!=1 else BR2)
            # Whiskers and sideburns decrease towards the chin.
            for j in range(7):
                t=j/6.;x=.081-.076*t;y=-.058-.034*t
                tether(m,[(s*x,y+.009,-.004-.032*t),(s*(x+.003),y-.009,-.026-.023*t),
                    (s*(x-.006),y-.012,-.049-.022*t),(s*(x-.017),y-.005,-.07-.021*t)],
                    [.003,.011,.012,.004],BR)
        orb(m,0.,-.106,-.032,.024,.006,.004,BR2,15,6)
        for j in range(3):
            z=.086+j*.012
            tether(m,[(-.047,-.096,z+.003),(.0,-.109,z),(.047,-.096,z+.003)],[.0007,.0016,.0007],BR)
