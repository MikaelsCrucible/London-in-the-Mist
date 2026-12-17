import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Royal Festival Hall, river face. Lower glazing and an open public strip.
Left and right refer to the view from the river. The retained arched roof,
auditorium and interior stairs remain in the imported city. The Queen’s Walk
businesses have their own floor, doors and collision below the podium."""
from ornament import *
from kit import words,pane,rim,warm
from cocinita import vertical,sign
from importlib import import_module
REF=["https://www.southbankcentre.co.uk/venues/royal-festival-hall/","https://www.southbankcentre.co.uk/venues/outdoor-spaces/riverside-terrace/","https://www.southbankcentre.co.uk/food-and-drink/festival-bar-kitchen/","https://www.alliesandmorrison.com/projects/royal-festival-hall","https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5062879%2C-0.1175913&heading=124&pitch=6"]
RF=HALL.child('Royal Festival Hall • Level 2',z=8.36)
W=75.617;BAY=W/30
D='Black bronze';S='Steel tubes';Q='Nickel';L='Ivory'
A='Cladding';P='Portland';T='Dressed';OAK='Waxed wood';OPAL='Canopy light'
CLEAR='Plate • shop';LOW='Balcony glass';UP='Atrium glass'
NIGHT='232424';GOLD='e8ab18';WAX='d9b47c'
def strip(w):
    # A slab from the old foyer crossed the entrance at eye height. Select
    # optically and physically paired pages from the immutable Landing stage.
    w.p.credit=REF.copy()
    w.p.notes.append('Surveyed podium retained. Recessed glazed entrances replace the low imported slab and fascia. Through the central vestibule, the first 8 metres of the hall are walkable. Interior furniture and the summer display are an interpretation.')
    areas=[
       ([.538,-4.818,8.3618],[W-.548,7.746,12.425],'Royal Festival Hall • clear headroom'),
       ([.542,-3.,12.420],[W-.542,1.548,25.681],'Royal Festival Hall • full height glazing')]
    expected={'9bff05','5a6265','dc7fa0','ac7bc6','10e6c5','71356d','f98d31','ad574b','024ea1','58b1f4','f4ac88','e80aab','ae2a24','8ce36d','21f9e4','31f5b2'}
    gone=set()
    for lo,hi,note in areas:
        for rec,d,a,ii in w.each(HALL,lo,hi,{'Blocks','Detail','Monument','Walk','Street','Terraces'}):
            g=rec[4][2:8];gone.add(g)
            assert g in expected,(g,note)
            if g=='9bff05':
                w.remove(rec,'Original canopy caption')
                continue
            w.c.cut(rec,HALL,lo,hi,note)
    assert gone==expected,expected-gone
    # The older edge rail continued after the neighbouring terrace had been
    # raised to exactly this level. Re-open the joint and finish the two ends.
    assert w.isolate(RF,[81.27,-14.694,.006],[81.592,-2.855,1.374],
        'Riverside Terrace connection',clip={'58b1f4','ae2a24'},tiers={'Street','Walk'})==2
    m=Surface();c=Module()
    for y in [-14.696,-2.854]:
        m.band(81.43,y,.589,.057,1.184,S,13)
        m.band(81.43,y,.034,.131,.072,Q,12)
        m.band(81.43,y,1.181,.067,.045,Q,12,.052)
        c.band(81.43,y,.595,.065,1.192,S,8)
    for v in [81.394,81.482]:m.box((v,-8.776,.006),(.028,11.787,.016),S,.005)
    w.add(RF,m,c)
def block(m,c,xyz,whd,colour,b=.0,nav=True,shade=.0):
    m.box(xyz,whd,colour,b,shade=shade)
    if nav:c.box(xyz,whd,colour)
def plaque(m,x,y,z,w,h,chip,txt,ink='ede7dc',fs=.5):
    vertical(m,x,y,z,w,.039,h,chip,.006)
    sign(m,txt,x,y-.022,z,.864*w,h*fs,ink,0)
def recess(m,x,y,z,r=.113):
    for rad,o,d,k in [(r,.0,.033,Q),(r*.767,-.013,.017,D),(r*.566,-.024,.006,OPAL)]:m.band(x,y,z+o,rad,d,k,14)
def floor(w):
    # Granite-tile grid over the original concrete at level 2. Keep the main
    # corridor free between the door line, columns and the lift from the bar.
    m=Surface();c=Module();h=RF
    block(m,c,(W*.5,2.789,-.084),(74.527,9.963,.169),P,.009)
    block(m,c,(W*.5,7.683,1.992),(74.527,.157,4.047),D,.011)
    for x in [.584,W-.584]:
        block(m,c,(x,2.627,1.958),(.323,10.221,4.062),P,.013)
        m.box((x,-2.541,2.024),(.413,.185,3.994),A,.012)
    for i in range(62):
        x=.56+(i+.5)*1.2015
        for j in range(8):
            m.box((x,-1.489+(j+.5)*1.123,.004),(1.198,1.119,.013),('Stone' if (i+j*7)%37==0 else 'Portland'),.002,shade=.018+(i*317+j*59)%9*.004)
        if i%2==1:
            m.box((x+.591,7.587,1.969),(.023,.08,3.957),S,.002)
    # Warm translucent upper panels behind the shallow interior. A shadow line
    # behind the front columns marks the change in ceiling height.
    for x in np.arange(1.826,W-.744,2.409):
        m.box((x,7.547,1.923),(2.362,.131,3.853),'Teak',.016,shade=.146)
        if 31<x<51 or 16<x<23:continue
        if (round(x/2.409)%6>3):
            m.box((x,7.439,1.505),(2.109,.116,3.007),D,.014)
            for u in [-.506,.506]:
                m.box((x+u,7.369,1.365),(.971,.068,2.685),'Walnut',.008)
                m.box((x+u,7.319,1.754),(.128,.037,.644),LOW,.007)
                m.box((x+u,7.296,1.021),(.901,.049,.042),Q,.003)
            m.box((x,7.294,2.73),(.36,.062,.114),'Marine',.004)
            words(m,'EXIT',x,7.26,2.737,.209,.061,L,0)
        else:
            m.box((x,7.461,1.72),(2.291,.074,1.807),'Window',.01,shade=.168)
            m.box((x,7.401,2.491),(2.208,.091,.033),'Interior light',.008)
            for u in [-1.09,0.,1.09]:
                m.box((x+u,7.408,1.725),(.049,.075,1.886),D,.005)
    block(m,c,(W*.5,2.663,3.956),(74.605,10.244,.245),L,.021)
    m.box((W*.5,-2.35,3.832),(74.486,.18,.072),D,.011)
    for i in range(30):
        x=(i+.5)*BAY
        for y in [-2.109,1.069,4.672]:
            recess(m,x,y,3.83)
        for y in [.182,5.922]:
            m.box((x,y,3.829),(1.82,.229,.043),'Cladding',.004)
            for j in range(5):
                m.box((x,y+.04*(j-2),3.806),(1.745,.014,.005),D,.002)
        if i%3==1:
            x=(i+.5)*BAY
            for s in [0.,3.384]:
                m.box((x+1.261,s+.91,3.835),(.021,3.365,.011),'Light grey')
        if i in (1,4,8,11,14,17,21,24,28):
            warm(w.p,h,x,.665,3.769,(x,1.065,1.202),359,83,(1.,.872,.728))
    for i,x in enumerate([3.17,12.241,20.82,29.397,40.327,46.287,54.528,63.769,72.411]):
        y=3.392 if i%3!=0 else 3.568
        m.band(x,y,1.916,.286,3.832,'Portland',24)
        m.band(x,y,.09,.299,.171,S,24)
        m.band(x,y,3.796,.319,.077,L,24)
        c.band(x,y,1.915,.288,3.846,P,12)
    w.add(h,m,c)
def build():
    w=Repair('Concourse','landing')
    strip(w);floor(w)
    for job in sys.argv[1:]:
        print(job,flush=True)
        import_module(job).build(w)
    w.save('Southbank')
if __name__=='__main__':build()
