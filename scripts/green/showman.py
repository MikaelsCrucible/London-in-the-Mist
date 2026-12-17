import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Trailer running gear on the Queen's Walk. Survey coordinates are independent
of the neighbouring ride. All wheel clearances measured from pavement level."""
from ornament import *
from tyres import wheel,arch
from undercroft import drinks,till,drink,shaft
from kit import pane,warm,words
from riverhall import D,Q,L,S,T,OAK,P,A,OPAL,CLEAR,LOW,NIGHT,vertical,sign,block,plaque
MINT=Facing('Jubilee waterfront',(155.35,118.715,5.1),1.264)

POPS=MINT.child('Paletas • summer 2026',4.457,1.499,.006,-.047)
COCKTAILS=MINT.child('The Thirsty Farrier',22.857,.807,.005,-.042)
SITES=["https://www.southbankcentre.co.uk/food-and-drink/paletas/","https://www.southbankcentre.co.uk/food-and-drink/the-thirsty-farrier/","https://www.thethirstyfarrier.co.uk/where-to-find-us","https://www.google.com/maps/@51.5052514,-0.1184819,10a,75y,66.65h,90t/data=!3m7!1e1!3m5!1sNY5EZNMcozFIYzkRfMFuzw!2e0","https://www.google.com/maps/@51.5051089,-0.1185172,7a,75y,282.49h,90t/data=!3m7!1e1!3m5!1s8qWS4neL98wb9YYQ2ppptw!2e0","https://www.google.com/maps/@51.5051089,-0.1185172,7a,75y,19.98h,90t/data=!3m7!1e1!3m5!1s8qWS4neL98wb9YYQ2ppptw!2e0"]
def underbody(m,c,w,b,r,metal=True):
    c.box((0.,0.,1.328),(w*2,b*2,2.58),D)
    # Zinc plated joints, breakaway cable, small cast jockey wheel.
    m.box((.0,.0,.405),(2*w-.148,2*b-.436,.11),S,.018)
    m.box((.0,.0,.469),(2*w-.093,2*b-.528,.044),'Walnut',.009)
    for s in [-1,1]:
        m.box((0.,s*(b-.411),.302),(2*w-.06,.124,.113),Q,.012)
        m.tube((-.362,s*(b-.418),.221),(.371,s*(b-.418),.221),.044,D,9)
        for v in [-1,1]:
            x=v*(w-.261);y=s*(b-.391)
            m.band(x,y,.017,.071,.034,D,10)
            m.band(x,y,.188,.027,.351,S,9)
            m.band(x,y,.281,.044,.208,Q,9)
            m.tube((x,y,.106),(x-v*.283,y,.365),.027,Q,7)
            m.box((v*(w-.094),y,.342),(.192,.371,.107),D,.007)
    for u in [-1,1]:
        m.tube((.389*u,-b+.204,r),(.389*u,b-.204,r),.051,S,8)
    for s in [-1,1]:
        with basis(m,0.,0.,0.,pi if s==1 else 0.):
            for v in [-1,1]:
                wheel(m,v*.389,-b-.013,r,r,metal,False,10)
                arch(m,v*.389,-b-.136,r,r+.033,.027,Q,depth=.223)
                m.box((v*(w-.137),-b-.037,.539),(.098,.039,.094),'Red cloth',.01)
                m.box((v*((w+.821)*.5),-b+.013,.562),(w-.828,.094,.167),Q,.017)
                m.box((v*.797,-b-.023,.337),(.026,.244,.209),D,.009)
            m.box((0.,-b-.058,r+.085),(.061,.219,.161),S,.011)
            m.box((0.,-b-.04,.681),(1.667,.209,.06),A,.012)
            m.box((0.,-b-.161,r+.399),(1.698,.094,.061),Q,.009)
            for x in [-.767,-.472,-.177,.177,.472,.767]:m.tube((x,-b-.166,.694),(x,-b-.212,.694),.012,S,7)
    # Angled A-frame runs toward the river side of the seating patch
    with basis(m,-w,.0,.0):
        for s in [-1,1]:
            m.tube((.269,s*.615,.333),(-.797,s*.023,.339),.057,S,6)
        m.tube((-.947,0.,.34),(-.627,0.,.34),.067,Q,10)
        thread(m,[(-.711,.118,.321),(-.767,.171,.197),(-.866,.113,.166),(-.93,.063,.327)],.008,'Cayenne',6)
        m.band(-.572,.04,.349,.031,.428,Q,8)
        m.tube((-.549,-.054,.088),(-.549,.052,.088),.085,D,14)
        m.tube((-.572,.04,.57),(-.685,.04,.571),.011,Q,6)
        m.band(-.688,.04,.623,.017,.104,D,8)
    c.box((-w-.461,.0,.27),(.935,.458,.562),S)
def bandlight(m,x,y,z,width):
    m.box((x,y,z),(width,.047,.036),S,.007)
    m.box((x,y,z-.024),(width-.03,.041,.013),OPAL,.004)
def bolt(m,x,y,z,r=.012):
    m.tube((x,y,z),(x,y-.013,z),r,S,7,r*.88)
def hinge(m,x,y,z):
    for n in [-1,1]:
        m.box((x+n*.049,y,z),(.078,.017,.076),S,.006)
        for t in [-1,1]:bolt(m,x+.06*n,y-.009,z+.02*t,.006)
    m.band(x,y-.012,z,.013,.103,Q,9)
def board(m,x,y,z,w,h,col,text,paper='eee4bb'):
    vertical(m,x,y,z,w,.04,h,col,.007)
    sign(m,text,x,y-.024,z,w*.876,h*.487,paper,0)
def brace(m,x,lip,front,h):
    m.tube((x,front,h-.484),(x,lip,h+.071),.017,Q,8)
    m.tube((x,front,h-.484),(x,(lip+front)*.5,h-.206),.026,D,8)
    for v,z in [(front,h-.484),(lip,h+.071)]:
        m.box((x,v,z),(.062,.076,.069),Q,.009)
def awning(m,a,b,front,lip,z,cloth,rim):
    for x in (a+.026,b-.026):brace(m,x,lip+.081,front,z)
    mid=(a+b)*.5;w=b-a;d=front-lip
    with basis(m,0.,front,z,-.107,'x'):
        vertical(m,mid,-d*.5,.0,w,d,.044,cloth,.012)
        for v in [-.01,-d,-d*.63]:
            m.box((mid,v,-.034),(w+.006,.028,.039),Q,.007)
        for x in [a+.016,mid,b-.016]:
            m.box((x,-d*.5,-.034),(.028,d,.039),Q,.007)
        bandlight(m,mid,-d*.757,-.057,w-.139)
        vertical(m,mid,-d-.019,-.046,w,.048,.126,rim,.006)
        for x in np.linspace(a+.061,b-.061,11):bolt(m,x,-d-.041,-.049,.008)
def wetbar(m,lenhalf,front,top):
    m.box((0.,front,top-.071),(lenhalf*2,.567,.094),OAK,.016)
    m.box((0.,front,top-.025),(lenhalf*2+.033,.581,.051),Q,.012)
    for x in (-lenhalf+.181,lenhalf-.181):
        with basis(m,x,front-.154,top-.077,-.386,'x'):
            m.box((.0,.0,-.181),(.04,.045,.352),A,.007)
