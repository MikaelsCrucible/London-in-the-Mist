import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Two bays of 21–22, followed by two bays for 19–20 Embankment Place.
Separate enamel/acrylic signage, detailed convenience case and sandwich counter."""
from giftbox import *
K='272f30'; BLUELETTER='1c55ac'; APL='b32022'
def apsign(m,i):
    vertical(m,.0,-.091,3.081,2.563,.051,.327,'cbc7b6',.015)
    vertical(m,-1.087,-.136,3.076,.254,.045,.214,APL,.004)
    vertical(m,-1.087,-.163,3.031,.253,.019,.094,'214687',.002)
    sign(m,'A P',-1.087,-.174,3.104,.214,.079,'f1efe8',0)
    sign(m,'FOOD',-1.087,-.176,3.03,.212,.047,'eee9df',1)
    sign(m,'A.P. FOOD',-.222,-.149,3.076,1.385,.221,BLUELETTER,0)
    with basis(m,.86,-.147,3.031,ang=.044,axis='y'):
        sign(m,'Express',0.,0.,0.,.687,.147,APL,3)
def fridge(m,x,y,width,seed):
    g=Random(seed)
    with basis(m,x,y,.0):
        vertical(m,.0,.17,1.09,width,.179,2.16,'464c4e')
        vertical(m,.0,.06,1.187,width-.049,.052,1.689,'a7b5aa')
        for i in range(6):
            z=.337+.259*i
            m.box((0.,-.086,z),(width,.334,.036),'Steel tubes',.006)
            count=max(3,round(width/.128))
            for k in range(count):
                a=width*((k+.5)/count-.5)
                col=['ae3b31','d37923','55778f','37834e','a99540','9a2c2c','364358','dad5bd'][(2*(k//3)+seed+i)%8]
                if g.random()<.07:continue
                with basis(m,a,-.16,z+.019):
                    if i%3==1 or k%4:
                        with m.coat(col):
                            m.band(.0,.0,.082,.042,.156,T,8)
                            if i%2:m.band(.0,.0,.179,.039,.046,T,8,.019)
                        m.band(.0,.0,.101,.043,.041,'Vellum',8)
                        m.band(.0,.0,.202 if i%2 else .166,.021 if i%2 else .039,.011,'Nickel',8)
                    else:
                        vertical(m,.0,.0,.109,.093,.081,.211,col,.003)
                        vertical(m,.0,-.039,.127,.092,.008,.058,'ebe1c3',.001)
                    if k%2==0:
                        vertical(m,.027,-.099,-.012,.067,.004,.027,'e3d3b1',.001)
        for i in [-1,1]:
            m.box((i*(width*.5-.018),-.021,1.176),(.042,.367,1.994),'Steel',.007)
            m.box((i*(width*.5-.049),-.222,1.133),(.019,.032,1.778),'Canopy light',.004)
        vertical(m,.0,-.126,.146,width,.263,.307,'383e42')
        vertical(m,.0,-.117,2.068,width,.272,.184,'16272b')
        for i in range(4):vertical(m,.0,-.266,.115+.035*i,width*.89,.024,.014,'1c2120',.002)
        sign(m,['COLD DRINKS','CHILLED','SOFT DRINKS'][seed%3],.0,-.257,2.077,width*.793,.063,'e6dfcc',0)
        pane(m,0.,-.269,1.137,width-.078,1.649,V)
def spinner(m,n,x,y,seed):
    g=Random(seed)
    with basis(m,x,y,.0):
        m.band(.0,.0,.906,.029,1.805,'Dull lead',9)
        for i in range(4):
            with basis(m,.0,.0,.0,i*pi*.5):
                m.box((.0,-.123,.084),(.037,.293,.039),'Black bronze',.006)
                m.tube((-.023,-.24,.045),(.023,-.24,.045),.044,'Rubber',10)
                vertical(m,.0,-.129,.911,.28,.018,1.487,'634f3e')
                for j in range(5):
                    z=.191+j*.275
                    sh=g.choice([DOS,CREAM,'bf5826','d4873c','d1ac34','368055'])
                    vertical(m,0.,-.158,z+.128,.232,.051,.258,sh,.011)
                    with m.coat('e3cdab'):disk(m,.0,-.187,z+.163,.076,.062,T,10)
                    m.box((.0,-.209,z+.036),(.267,.013,.022),'Steel',.003)
        vertical(m,.0,.0,1.722,.409,.094,.216,APL)
        sign(m,'SNACKS',0.,-.055,1.734,.344,.06,CREAM,1)
    n.box((x,y,.886),(.463,.451,1.759),T)
def bags(m,n):
    # Brown, stone and graphite checked cases at the opening. Recessed wheels,
    # inset zips, pull handles and ribs visible at player height.
    for i,k in enumerate(['61574e','988476','46463d','908877']):
        x=1.417+(i-1.5)*.359
        with basis(m,x,-.476,.0,.081*(i-1)):
            h=.589 if i%2 else .511
            vertical(m,.0,.0,h*.5+.056,.34,.224,h,k,.029)
            m.frame(.0,-.103,h*.5+.056,.273,h-.092,.014,.039,'Black bronze',.004)
            for j in range(-2,3):
                vertical(m,j*.043,-.112,h*.5+.056,.018,.01,h-.168,k,.003)
            for sg in [-1,1]:
                m.tube((sg*.125,-.056,.044),(sg*.125,.031,.044),.044,'Rubber',8)
                m.band(sg*.087,.0,h+.09,.008,.104,'Nickel',7)
            vertical(m,0.,.0,h+.151,.206,.042,.027,OB,.006)
            vertical(m,-.053,-.122,h-.073,.079,.01,.113,'ddb33e',.002)
        n.box((x,-.476,h*.5+.039),(.348,.294,h+.07),T)
def groceries(m,n,i):
    apsign(m,i)
    for j in range(3):fridge(m,(j-1)*.826,1.157,.824,97+i*33+j)
    if i==4:
        spinner(m,n,-.862,-.284,28)
        bags(m,n)
        vertical(m,-.639,.481,.619,.919,.49,1.219,'7f603c',.012)
        for z in [.319,.672,1.029]:
            for j in range(7):package(m,(-.929+j*.103,.216,z),'ab3323' if j<3 else '5f7a42',.81)
    else:
        sign(m,'FOOD',.39,.853,1.173,.426,.13,CREAM)
        vertical(m,1.023,.269,1.09,.416,.189,1.901,'162220')
        for i in range(3):vertical(m,.964+i*.064,.156,1.349,.043,.04,.397-i*.058,'80ae49')
        sign(m,'ENERGY',1.031,.157,1.023,.347,.059,'b6d876')
def subname(m,i):
    # Enamel arch and fascia in the yellow / dark green observed at 19–20.
    if i==6:
        with m.coat('13713f'):
            xx=np.linspace(-1.29,1.29,24);h=lambda q:2.565+.348*sqrt(max(.0,1-(q/1.362)**2))
            pierce(m,[(x,h(x))for x in xx]+[(x,h(x)+.362)for x in xx[::-1]],-.089,.135,T)
    else:
        vertical(m,.0,-.085,3.074,2.638,.071,.392,'1a6943',.017)
        sign(m,'SUB',-.471,-.129,3.088,.812,.243,'edbc22',0)
        sign(m,'WAY',.446,-.129,3.088,.945,.243,'ebebd9',0)
def subroll(m,x,y,z,g):
    with basis(m,x,y,z):
        for t in [.014,.093]:
            with m.coat(g.choice(['d59956','bb8550','ce9844'])):
                orb(m,0.,0.,t,.151,.053,.043,T,9,5)
        for u in range(5):
            with m.coat(['8aad4d','b4362d','edd77d'][u%3]):
                orb(m,(u-2)*.053,-.023,.057,.043,.041,.015,T,7,4)
def sandwich(m,i):
    subname(m,i)
    g=Random(i+793)
    m.box((0.,1.264,1.114),(2.68,.129,2.315),'Cill white')
    if i==7:
        for p in range(3):
            x=(p-1)*.797
            vertical(m,x,1.111,1.846,.77,.08,.563,'1f513e',.008)
            sign(m,['SUBS','WRAPS','SALADS'][p],x,1.062,2.029,.532,.069,'efc347',0)
            for j in range(5):
                z=1.949-.072*j
                vertical(m,x+.084,1.06,z,.287,.013,.013,'eadbaa',.003)
                vertical(m,x+.249,1.065,z,.061,.009,.025,'d6c7a2',.003)
            subroll(m,x-.17,.981,1.761,g)
        m.box((0.,.764,.468),(2.5,.451,.913),'Teak',.008)
        m.box((0.,.726,.959),(2.525,.546,.082),'Steel band',.007)
        for i in range(7):
            x=(i-3)*.331
            m.box((x,.718,1.015),(.314,.184,.042),'Nickel',.009)
            subroll(m,x,.669,1.076,g)
        for k in [-1,1]:
            for x in [-1.253,.0,1.253]:m.band(x,.662+.179*k,1.219,.015,.46,'Steel tubes',8)
        pane(m,.0,.461,1.228,2.493,.472,V)
        vertical(m,0.,.465,.604,1.661,.026,.482,'155c38')
        sign(m,'FRESH',0.,.444,.617,.916,.176,'ecd425',0)
    else:
        for j in range(5):
            vertical(m,(j-2)*.499,1.148,1.171,.482,.031,2.179,['decd9b','ddddbc'][j%2])
        for x in (-.711,.711):
            m.band(x,.865,.373,.038,.717,FORGE,9)
            m.band(x,.867,.722,.327,.046,'Waxed wood',22)
            m.band(x,.868,.863,.053,.229,'Vellum',12,.072)
            subroll(m,x+.196,.783,.791,g)
            for k in [-1,1]:
                m.band(x+k*.33,.518,.251,.026,.49,'Steel',8)
                m.band(x+k*.33,.518,.499,.172,.053,'Waxed wood',16)
        for u in [-.911,.0,.91]:
            m.band(u,.79,1.914,.012,.836,'Black bronze',6)
            m.band(u,.79,1.642,.156,.143,'Black bronze',14,.076)
            m.band(u,.79,1.572,.139,.018,'Lamp globe',14)
        sign(m,'SUBWAY',0.,1.123,1.37,1.232,.189,'195b38',0)
