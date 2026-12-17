"""Close-up joinery and planting, shared by the riverfront businesses."""
from core import *
from film_show import mug,tagged,booklet,glass
from film_taphouse import spray,blossom,arc,boxflowers
from contextlib import contextmanager
IV='Ivory';TEAK='Teak';NAVY='Marine';JET='Black label';WHITE='Dressed';CHALK='Chalkboard';BRASS='Tarnished copper';PEAT='Garden shade'
def pane(m,x,y,z,w,h,mat='Plate • shop'):
    m.poly([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],np.array([[0,1,2],[0,2,3]],'i'),mat)
def words(m,title,x,y,z,w,h,dye=PAPER,font=1):
    print_line(m,title,x,y,z,w,h,dye,font)
def rim(m,x,y,z,w,h,b,d,trim):
    for s in [-1,1]:
        m.box((x+s*(w-b)*.5,y,z),(b,d,h),trim,.003)
        m.box((x,y,z+s*(h-b)*.5),(w-b*2,d,b),trim,.003)
def stand(m,x,y,w,h,colour,door=False):
    for s in [-1,1]:
        m.tube((x+w*.385*s,y-.17,.023),(x+w*.307*s,y,h+.017),.021,colour,8)
        m.tube((x+w*.373*s,y+.304,.023),(x+w*.31*s,y,h-.136),.018,colour,8)
        m.tube((x+w*.351*s,y-.104,.51),(x+w*.351*s,y+.191,.51),.011,colour,7)
    m.box((x,y-.033,h*.333),(w*.846,.061,.044),colour,.005)
def card(m,x,y,z,w,h,titles,r,trim=OAK,paper=PAPER,dye=INK):
    m.box((x,y,z),(w,.034,h),paper,.002)
    rim(m,x,y-.015,z,w+.033,h+.037,.028,.042,trim)
    words(m,titles[0],x,y-.022,z+h*.371,w*.841,min(.081,h*.102),dye)
    m.box((x,y-.022,z+.272*h),(.756*w,.005,.0065),dye)
    for j,t in enumerate(titles[1:]):
        zi=z+h*(.181-j*.612/(len(titles)-1))
        words(m,t,x,y-.026,zi,.694*w,min(.05,h*.05),dye)
        for k in range(2):
            for sd in [-1,1]:
                m.box((x+sd*w*.18,y-.022,zi-(.047+k*.029)*h),(r.uniform(.152,.304)*w,.005,.0048),dye)
def board(m,x,y,title,rows,r,col=OAK,ink=PAPER,base=CHALK,w=.62):
    stand(m,x,y,w,1.303,col)
    with basis(m,x,y-.073,.838,ang=-.12,axis='x'):
        card(m,0,0,0,w,.813,[title,*rows],r,col,base,ink)
def pendant(m,x,y,top,z,style=0,tint=BRASS,r=.148):
    m.band(x,y,top-.027,.059,.054,INK,12)
    m.band(x,y,(top+z)*.5,.005,top-z,INK,7)
    m.band(x,y,z+.086,.033,.156,tint,11,.026)
    m.band(x,y,z+.161,.041,.02,GOLD,12)
    if style==0:
        sphere(m,x,y,z-.062,r,r,r*1.024,'Lamp globe',12,8)
    elif style==1:
        m.band(x,y,z-.082,r,.197,tint,16,.055)
        m.band(x,y,z-.182,r*1.027,.016,GOLD,16)
        m.band(x,y,z-.194,r*.893,.008,'Interior light',16)
        sphere(m,x,y,z-.202,.045,.045,.04,'Lamp globe',9,5)
    else:
        m.band(x,y,z-.119,r*.907,.298,'Lamp globe',16,r*.907)
        for j in range(15):
            a=tau*j/15
            m.band(x+r*cos(a),y+r*sin(a),z-.121,.007,.33,tint,6)
        for h in [z+.037,z-.275]:m.band(x,y,h,r*1.013,.022,tint,16)
def leaf(m,p,u,v,colour,fold=.011):
    p=np.asarray(p);a=p+np.asarray(u);b=p+(a-p)*.44+[0,0,fold]
    side=np.asarray(v);m.poly([p,b-side,b,a,b+side],np.array([[0,1,2],[2,1,3],[0,2,4],[2,3,4],[0,2,1],[2,3,1],[0,4,2],[2,4,3]],'i'),colour)
def shrub(m,x,y,z,r,seed,bowl='Paine',ell=.97):
    # A clipped small-leaf evergreen, with dense interior mass and a loose outer edge.
    m.band(x,y,z+.183,r*.72,.36,bowl,16,r*.904)
    m.band(x,y,z+.364,r*.949,.055,bowl,16)
    m.band(x,y,z+.394,r*.84,.012,PEAT,14)
    m.band(x,y,z+.437,.035,.238,OAK,8)
    z+=.438+r*ell
    sphere(m,x,y,z,r*.885,r*.875,r*ell*.89,PEAT,12,8)
    colours=['Privet','Garden shade','Olive','Acanthus','Privet']
    n=int(128+r*266)
    for j in range(n):
        f=j*2./n-1.;u=2.399963*j
        g=sqrt(max(.0,1.-f*f))
        t=r*seed.uniform(.839,1.02)
        q=(x+t*g*cos(u),y+t*g*sin(u),z+f*t*ell)
        v=seed.uniform(.038,.067)
        leaf(m,q,(v*cos(u),v*sin(u),seed.uniform(.021,.056)),(-v*.402*sin(u),v*.402*cos(u),.002),seed.choice(colours))
def ledge(m,x,y,z,w,r,box=TEAK,colours=('Cayenne','Tea rose','Civic cream')):
    m.box((x,y,z+.116),(w,.296,.229),box,.011)
    m.box((x,y,z+.239),(w+.026,.322,.039),box,.009)
    m.box((x,y,z+.262),(w-.043,.291,.016),PEAT,.002)
    for j in range(round(13*w)):
        u=x+r.uniform(-.47,.47)*w
        spray(m,u,y+r.uniform(-.053,.13),z+r.uniform(.263,.471),r,r.choice((-1,1)),r.uniform(.063,.367) if j%4==0 else 0.,r.choice(colours)if j%3==0 else '')
def postcard(m,x,y,z,w,h,paper,ink,spine,r,title=''):
    # Original abstract covers and prints. No photographs or artwork reproduced.
    with basis(m,x,y,z):
        m.box((0,.012,0),(w,.038,h),paper,.002)
        m.box((-.48*w,-.009,0),(.069*w,.005,h),spine)
        m.tube((.139*w,-.009,.066*h),(.139*w,-.012,.066*h),w*.182,ink,13)
        for i in range(5):
            u=(i-2)*.153*w
            u0=h*r.uniform(.124,.331)
            m.box((u,-.013,-h*.362+u0*.5),(w*.143,.005,u0),ink if i%3 else spine)
        if title:words(m,title,0.,-.014,h*.316,w*.78,h*.104,ink)
        else:
            for j in range(2):m.box((.02*w,-.012,h*(.341-.071*j)),(w*(.729-j*.172),.005,h*.027),ink)
def bollamp(m,x,y,z,col=BRASS):
    m.band(x,y,z+.016,.074,.032,col,12)
    m.band(x,y,z+.125,.012,.211,col,8)
    m.band(x,y,z+.237,.087,.119,'Interior light',16,.069)
    m.band(x,y,z+.303,.076,.014,col,16)
def pots(m,x,y,z,r,c=OAK,scale=1.,flower=False):
    with basis(m,x,y,z,scale=(scale,)*3):
        m.band(0.,0.,.128,.094,.252,c,13,.143)
        m.band(0.,0.,.239,.157,.043,c,13)
        m.band(0.,0.,.264,.126,.009,PEAT,12)
        for i in range(21):
            a=2.4*i;t=r.uniform(.085,.296);u=r.uniform(.217,.491)
            v=np.array([cos(a),sin(a),0.]);sd=np.array([-sin(a),cos(a),0.])
            p=v*t*.3+[0,0,.26]
            m.tube(p,p+v*t*.24+[0,0,u*.43],.004,LEAF,5)
            leaf(m,p+v*t*.24+[0,0,u*.429],v*t+[0,0,u*.57],sd*r.uniform(.024,.064),r.choice(['Olive',PEAT,LEAF,'Acanthus']),.046)
            if flower and i%3==1:blossom(m,t*.863*cos(a),t*.863*sin(a),u+.177,r,r.choice(['Tea rose','Lemon','Cayenne']),.034)
def warm(p,h,x,y,z,aim,energy=36,degrees=62,tint=(1.,.79,.534)):
    spot(p,h,x,y,z,*aim,energy,degrees,tint,name=h.name)
