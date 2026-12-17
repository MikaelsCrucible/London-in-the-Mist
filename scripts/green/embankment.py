import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Curtis Green Building. Convert the high glass extrusion to a low curved public room."""
from exterior import *
from trim import horizontal_cut
from gothic import glow
D='Dressed';I='Black bronze';GL='Laminated';STONE='Portland'
def stonewing(m,x,w,upper,r):
    with basis(m,x,9.422,0):
        m.box((0,.118,15.011),(w+.022,.384,31.171),STONE,.005)
        for z in [.576,4.286,8.664,12.534,16.494,20.392,24.208,27.664]:
            m.box((0,-.049,z),(w+.019,.144,.109),D,.006)
        for j,(b,h)in enumerate([(1.134,2.781),(5.516,2.468),(9.438,2.437),(13.369,2.392),(17.32,2.376),(21.261,2.334),(25.093,2.201)]):
            if j>5 and not upper:continue
            glow(m,0,-.113,b,1.636 if j<5 else 1.467,h,r.randrange(372),2 if w>2 else 1,2,I,1,.097)
            m.box((0,-.232,b-.05),(1.838,.314,.121),STONE,.007)
            if j==4 and not upper:
                m.box((0,-.182,b+h+.157),(2.012,.293,.193),D,.007)
                for s in [-1,1]:m.box((s*.94,-.184,b+h-.071),(.174,.288,.372),STONE,.007)
        if not upper:
            m.box((0,-.11,23.854),(w-.221,.216,.343),D,.012)
            m.box((0,-.104,26.224),(1.271,.236,2.931),STONE,.022)
            m.box((0,-.174,27.437),(1.913,.361,.214),STONE,.011)
        if upper:
            m.box((0,-.063,24.307),(w,.094,.871),'Granite')
            for t in split(0,14,w):m.box((t,-.123,24.292),(.071,.062,.726),STONE,.005)
        for x1 in [-w/2,w/2]:
            m.box((x1,-.124,12.022),(.091,.11,23.584),STONE,.013)
        # Bronze-framed setback light box at roof level
        m.box((0,-.194,29.349),(w+.016,.27,2.429),I)
        m.panel(0,-.361,29.374,w-.117,2.253,'Window',1781+r.randrange(64))
        pane(m,0,-.394,29.382,w-.104,2.213,GL)
        for t in [-w/2,0,w/2]:m.box((t,-.411,29.366),(.086,.116,2.413),'Nickel',.005)
        m.box((0,-.396,30.404),(w,.18,.046),'Travel • tide')
def round_end(m,sign):
    n=22;R=5.501
    for j in range(n):
        v=(j+.5)*pi/n
        x=sign*(13.313+R*sin(v));y=5.199-R*cos(v);a=v*sign
        w=2*R*np.tan(pi/(2*n))
        with basis(m,x,y,0.,a):
            m.box((0,.016,.145),(w+.012,.196,.471),'Granite',.005)
            m.box((0,.112,4.732),(w+.016,.424,.642),'Black bronze',.004)
            m.box((0,.053,5.062),(w+.036,.439,.105),'Verdigris',.013)
            m.box((0,.308,2.329),(.041,.544,4.366),'Laminated',.006)
            pane(m,0,0.,2.348,w-.003,4.181,'Smoked screen')
            if j%3==0:m.box((.5*w,0,2.408),(.046,.148,4.211),'Nickel',.005)
            m.box((.5*w,.014,2.376),(.014,.047,4.298),I)
            for z in [.958,1.463]:
                for t in split(0,7,w):m.tube((t,-.031,z),(t,-.036,z),.014,D,7)
    for z1,dep,col in [(4.477,.136,'Linen'),(4.846,.412,'Black bronze'),(5.068,.1,'Verdigris')]:
        m.band(sign*13.313,5.199,z1,5.454,dep,col,n*2)
    # Shallow vertical bronze fins behind the glazing
    for a in np.linspace(0,pi,64):
        with basis(m,sign*(13.313+4.876*sin(a)),5.199-4.876*cos(a),2.379,a*sign):
            m.box((0,.074,0),(.071,.314,4.178),'Bronze',.007,rotate(-.397,'z'))
def lobby(m,r):
    m.box((0,4.832,.136),(29.278,10.346,.411),'Granite',.004)
    for z1,depth,dye in [(4.456,.157,'Linen'),(4.825,.53,'Black bronze'),(5.067,.105,'Verdigris')]:
        m.box((0,4.871,z1),(26.781,10.351,depth),dye,.013)
    for x in np.linspace(-13.312,13.312,23):
        m.box((x,-.298,2.427),(.023,.09,4.191),I,.004)
        m.box((x,.049,2.427),(.039,.688,4.191),GL,.004)
        for z in [.957,1.463]:
            for t in split(x,10,1.211):m.tube((t,-.349,z),(t,-.353,z),.014,D,7)
    for j,x in enumerate(split(0,22,26.624)):
        pane(m,x,-.321,2.357,1.206,4.159,'Smoked screen')
        if j in (10,11):
            rim(m,x,-.372,1.701,1.212,2.783,.071,.113,'Nickel')
            m.band(x+(.368 if j==10 else -.368),-.418,1.533,.021,.789,'Nickel')
        else:
            if j%2==0:
                m.band(x,2.494,2.341,.229,4.252,'Dressed',23)
                m.band(x,2.494,.463,.272,.341,'Black bronze',23)
            for y in [1.192,4.144]:m.box((x,y,4.364),(.939,.087,.053),'Deck light',.01)
    for k in [-1,1]:
        for x in split(k*7,4,8.727):
            with basis(m,x,1.532,.392,.179*r.random()):
                m.box((0,0,.239),(1.687,.539,.163),'Black bronze',.053)
                m.box((0,0,.327),(1.694,.571,.111),'Teak',.035)
                for s in [-1,1]:m.box((s*.638,0,.122),(.033,.511,.232),I)
        for x in np.linspace(k*3,k*11,13):
            m.box((x,5.194,2.38),(.419,.223,4.084),'Teak',.014,rotate(.331,'z'))
    m.box((0,5.373,.829),(6.013,1.373,1.163),D,.093)
    m.box((0,4.741,.846),(5.93,.124,.727),I,.047)
    for sign in [-1,1]:m.box((sign*1.693,5.477,1.676),(.618,.112,.369),I,.023)
    for s in [-1,1]:round_end(m,s)
    for k,(x,word,w) in enumerate([(-5.164,'NEW',2.504),(-.28,'SCOTLAND',6.152),(5.159,'YARD',3.337)]):
        words(m,word,x,-.431,4.788,w,.42,'Star bronzes',1)
    for i in range(5):
        x=2.411
        m.box((0,-.409-.479*i,.151-i*.033),(x*2+.239*i,.489,.397-.062*i),'Granite',.009)
        m.box((0,-.626-.479*i,.357-.065*i),(x*2+.239*i,.062,.022),'Dressed')
    for s in [-1,1]:
        m.tube((2.328*s,-.357,1.272),(2.713*s,-2.667,.967),.027,'Black bronze')
        for i in [0,2,4]:m.band(s*(2.341+.074*i),-.536-.517*i,.776-.063*i,.028,.945,'Black bronze')
def run():
    p=Package('Curtis',['https://www.ahmm.co.uk/projects/heritage/new-scotland-yard/','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5027097%2C-0.1234357&heading=274','June 2026 Victoria Embankment, street finishes and public massing only. Public room furniture illustrative.'])
    h=frame(3339);gone=[];r=Random(1937)
    strip(gone,range(3330,3347),'Curtis Green public frontage')
    m=Surface()
    for k,x in enumerate(split(0,13,38.306)):
        stonewing(m,x,38.306/13,2<=k<=10,r)
    for z in (20.692,24.249,27.978,30.625):
        cornice(m,0,9.067,z,38.364,STONE,False,.711)
    m.box((0,9.586,30.637),(38.621,1.138,.111),'Slate',.021)
    for s in [-1,1]:
        m.box((18.853*s,9.983,15.232),(.516,1.268,30.624),STONE,.014)
    lobby(m,r)
    h.add(p,m,'Blocks')
    for x in [-8.,.016,8.]:warm(p,h,x,1.718,4.257,(x,2.362,.511),172,69)
    clip=Module();clip.box((0,-.213,1.381),(26.824,.349,3.031),JET)
    for j in range(5):
        clip.box((0,-.409-.479*j,.148-j*.033),(4.822+.239*j,.489,.397-.062*j),JET)
    collision(p,clip,h.p,h.a,h.name)
    shots=[h.view(i+3540,c,t,77.)for i,(c,t)in enumerate([((-.693,-36.159,1.664),(0,4.337,12.113)),((-18.76,-11.3,1.617),(-6.446,1.173,5.461)),((14.671,-8.9,1.618),(12.792,.113,2.661)),((.331,-6.6,1.684),(.61,0.,2.194)),((24.215,-23.19,18.332),(4.417,5.776,11.078))])]
    csv_view(shots+[list([4,v[1]+10,*v[2:]])for v in shots[:3]],'CurtisView')
    p.notes=['One-storey public room and separate stone office mass replace incorrect full-height curtain wall. Trim at 9.587 m in the local inward direction, retaining the same rear and adjoining rooms.']
    keep(p,gone)
    cuts=[]
    for g in ('T_056423ab','T_ae803e0'):
        cuts+=list(horizontal_cut(h,g,([-19.63,-1.28,-5],[19.63,10.12,35]),9.587,'Curtis Green'))
    rc.attach(LAYER/'Curtis.json',cuts)
if __name__=='__main__':run()
