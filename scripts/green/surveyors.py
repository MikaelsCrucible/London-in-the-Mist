import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Great George Street and Little George Street, facing Canning Green."""
from gothic import *
from court import pointed,crest
OCHRE='Bath';TRIM='Dressed';RED='Brick red';CLAY='Brick'
def cill(m,x,b,w,h,n,seed,y=-.212,c=OCHRE):
    glow(m,x,y,b,w,h,seed,n,2,c,1,.126,False)
    m.box((x,y-.151,b+h+.151),(w+.338,.334,.147),c,.008)
    for u in np.linspace(x-w/2,x+w/2,n+1):
        m.box((u,y-.159,b+h/2),(.107,.167,h+.028),c,.011)
def mansard(m,w,z,depth=2.37):
    start=(0,-.14,z);end=(0,depth,z+3.206)
    alpha=-atan2(depth+.14,3.206)
    m.box((0,(depth-.14)*.5,z+1.603),(w,.143,np.hypot(depth+.14,3.206)),'Slate',.01,rotate(alpha,'x'))
    for u in split(0,int(w/.43),w):m.tube((u,-.153,z),(u,depth-.037,z+3.215),.018,'Granite',6)
    m.box((0,depth,z+3.243),(w,.26,.131),T,.015)
    cornice(m,0,-.117,z,w,OCHRE,True,1.02)
def hall(p):
    h=frame(7249);w=h.w;m=Surface()
    m.box((0,.019,8.03),(w+.067,.342,16.894),RED,.017)
    for z in [.135,.417,1.462,4.47,4.81,12.783,13.562,13.996]:
        m.box((0,-.17,z),(w+.154,.296,.136),OCHRE,.008)
    for i in range(7):
        x=(i-3)*2.271
        if i in (2,3,4):
            pointed(m,x,5.317,1.932,5.528,1.421,2,-.221)
            for u in split(x,8,1.876):
                m.box((u,-.381,8.01),(.011,.013,5.363),'Nickel')
        else:
            for u in split(x,2,2.23):
                m.box((u,-.264,8.941),(.087,.236,6.884),OCHRE,.015)
                arc(m,u+.551,-.303,11.788,1.074,.611,.064,OCHRE,18,.097,False)
            m.box((x,-.232,8.818),(2.23,.214,.117),OCHRE,.012)
        if i!=3:
            cill(m,x,1.586,1.646,2.197,2,13*i)
        m.box((x-1.114,-.236,7.11),(.139,.217,13.092),OCHRE,.004)
    for side in (-1,1):
        for i in range(9):
            m.box((side*(w/2-.219),-.234,.571+i*1.514),(.44,.307,.496),OCHRE,.006)
        m.box((w*.5*side,-.134,6.89),(.201,.393,14.389),RED,.011)
        pipe(m,side*(w/2-.402),-.429,.061,13.742)
        railing(m,side*4.965,-.851,.056,6.368,1.032)
    for i,u in enumerate(split(0,21,w)):
        m.box((u,-.214,13.237),(.499,.226,.662),OCHRE,.016)
        arc(m,u,-.354,13.347,.341,.109,.041,T,10)
        m.box((u,-.331,13.169),(.289,.081,.381),RED,.006)
    cornice(m,0,-.271,4.871,w,OCHRE,False,1.361)
    paneldoor(m,0,-.245,.113,2.077,2.64,'Old oak',M)
    fan(m,0,-.363,2.783,2.16,1.064,OCHRE,IRON)
    for s in [-1,1]:
        carved(m,1.461*s,-.326,.11,.361,.411,4.127,OCHRE)
        stationlamp(m,1.483*s,-.661,2.31)
    m.box((0,-.48,4.306),(3.442,.644,.373),OCHRE,.015)
    crest(m,0,-.859,4.431,.832,OCHRE)
    mansard(m,w,14.31)
    for x in split(0,5,w-1.753):
        m.box((x,.426,14.972),(1.731,1.145,1.363),SH,.009)
        fan(m,x,-.142,15.523,1.784,.388,SH,IRON,n=3)
        glow(m,x,-.196,14.481,1.433,.969,32,2,2,M,1,.108)
        m.box((x,.339,15.773),(1.865,1.041,.269),SH,.029)
    chimney(m,-w*.436,2.578,15.257,1.444,2.882,WARM,3)
    h.add(p,m,'Blocks')
    clip=Module()
    for s in [-1,1]:clip.box((s*4.965,-.489,.86),(6.47,.913,2.246),JET)
    collision(p,clip,h.p,h.a,h.name)
    return h
def pennon(m,x,i):
    m.band(x,-1.478,4.334,.061,8.741,'Cill white',12,.041)
    m.tube((x,-1.478,8.361),(x+1.732,-1.921,7.246),.031,'Nickel',8)
    sphere(m,x,-1.478,8.746,.074,.074,.108,'Gold')
    def pt(t,v,d=0):
        return (x+1.674*t+.039*sin(v*4.44),-1.487-.44*t+.083*sin(6*t+2.6*v)+d,8.316-t*1.143-v*(2.768-t*1.14))
    for s in [-1,1]:
        if i!=1:
            with m.coat('56328a'):
                weave(m,[[pt(t,v,s*.009)for t in np.linspace(0,1,13)]for v in np.linspace(0,1,11)],'Red cloth',False,s<0)
            with basis(m,x+.892,-1.842,6.224,-.26):
                if s>0:continue
                words(m,'RICS',0,-.079,0,1.274,.367,IV,2)
                loop(m,0,-.071,.594,.232,.207,.031,IV,18)
                for j in [-1,0,1]:
                    sphere(m,j*.107,-.067,.563+.087*cos(j),.069,.035,.059,IV)
        else:
            for k,tone in enumerate(('f47a21','f5c346','63348d','eee3d6')):
                with m.coat(tone):
                    weave(m,[[pt(t,v,s*.009)for t in np.linspace(k*.25,(k+1)*.25,6)]for v in np.linspace(0,1,11)],'Red cloth',False,s<0)
def rics(p):
    h=frame(7250);w=h.w;m=Surface()
    m.box((0,-.051,8.031),(w+.017,.289,16.944),RED,.006)
    for z in [.094,.479,1.146,4.318,4.623,9.89,10.211,10.802,12.157,13.343,13.677,14.137]:
        m.box((0,-.217,z),(w+.074,.339,.164),OCHRE,.007)
    for k,x in enumerate([-6.954,0,6.954]):
        if k==0:
            paneldoor(m,x,-.324,.044,2.419,1.828,IRON,IRON)
            fan(m,x,-.397,1.898,2.473,1.195,OCHRE,OCHRE,n=1)
            for side in [-1,1]:
                m.box((x+side*1.354,-.326,1.005),(.219,.256,2.147),OCHRE,.011)
                cill(m,x+side*2.211,1.429,.823,2.278,1,38)
        else:
            cill(m,x,1.154,5.207 if k==1 else 4.709,2.942,5,34+k)
        m.box((x,-.217,7.351),(6.124,.223,5.708),WARM,.008,shade=.102)
        cill(m,x,4.957,4.534,4.512,4,77+k,-.322)
        for t in split(x,24,5.428):
            m.box((t,-.392,9.762),(.131,.146,.09),T,.005)
        cill(m,x,11.028,2.931,2.141,3,17+k)
        for s in [-1,1]:
            m.box((x+s*2.811,-.311,7.396),(.166,.273,5.667),T,.009)
            m.box((x+s*2.889,-.27,11.908),(.183,.189,2.717),OCHRE,.007)
            for j in range(6):
                m.box((x+s*1.762,-.278,11.051+j*.377),(.42 if j%2 else .25,.17,.337),T,.006)
    for u in (-9.997,-3.454,3.47,10.017):
        pipe(m,u,-.477,.046,14.167)
        for z in [4.231,4.593,10.192,10.76,13.352]:m.box((u,-.347,z),(.472,.274,.121),OCHRE,.011)
    cornice(m,0,-.312,10.746,w,T,True)
    mansard(m,w,14.056,1.886)
    for u in [-6.933,0.,6.933]:
        triangle(m,u,-.219,13.645,3.606,2.731,OCHRE,.631,.137)
        triangle(m,u,-.379,13.976,2.726,2.043,RED,.148,.086)
        for j in range(3):
            m.box((u,-.421,14.277+j*.57),(2.109-.64*j,.135,.159),OCHRE,.005)
        m.box((u,-.514,14.402),(.59,.153,.967),IRON,.007)
        half(m,u,-.541,14.849,.596,.319,IRON)
        arc(m,u,-.537,14.849,.71,.395,.111,OCHRE,15,.139,False)
        for s in (-1,1):pier(m,u+s*.362,-.499,13.971,.918,.087,OCHRE,False)
        m.band(u,-.167,16.501,.092,.399,'Granite',9,.049)
    for u in (-3.417,3.511):chimney(m,u,1.136,14.554,1.423,3.531,OCHRE,2)
    for i,u in enumerate([-9.384,-6.928,-4.504]):pennon(m,u,i)
    railing(m,0,-.857,.03,w,1.097)
    h.add(p,m,'Blocks')
    clip=Module();clip.box((0,-.508,1.216),(w,1.048,2.801),JET)
    collision(p,clip,h.p,h.a,h.name)
    return h
def run():
    p=Package('Surveyors',['https://historicengland.org.uk/listing/the-list/list-entry/1357063','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5010007%2C-0.1277099&heading=324.62','July 2026 view across Canning Green. Red brick, dressed buff surrounds, retained boundary masses.'])
    gone=[];strip(gone,[7249,7250],'Great George Street')
    a=hall(p);b=rics(p)
    shots=[]
    for h,v,t in [(a,(9.724,-24.526,1.68),(3.116,.0,7.814)),(a,(-2.237,-8.116,1.616),(0,.0,3.549)),(b,(-12.992,-31.827,1.665),(-8.291,.0,7.549)),(b,(-.291,-11.832,1.609),(-5.923,.0,5.521))]:
        shots.append(h.view(3530+len(shots),v,t,78.))
    csv_view(shots,'CanningView')
    p.notes=['Seven-bay arched hall and red brick neighbours, roof and cast rail details. The flags follow the street observation.']
    keep(p,gone)
if __name__=='__main__':run()
