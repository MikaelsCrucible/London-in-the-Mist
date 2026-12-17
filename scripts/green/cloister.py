import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Individual frontages at Dean's Yard. English Heritage 1219508 & 1066405.
All scales in measured metres. Reserve the shared corners for one side only."""
from gothic import *
from court import pointed,crest
from surveyors import mansard
from film_taphouse import stationlamp
BR='Brick red';HONEY='Bath';GOLD='Old gilt'
def lintel(m,x,y,b,w,c):
    m.box((x,y,b),(w,.177,.088),c,.011)
    m.box((x,y-.026,b+.062),(w+.066,.186,.054),c,.007)
    for s in [-1,1]:
        m.box((x+s*(w/2-.038),y,b-.109),(.089,.136,.266),c,.008)
        m.box((x+s*(w/2+.062),y,b-.259),(.228,.154,.073),c,.005)
def tooth(m,w,z,col=T):
    cornice(m,0,-.247,z,w,col,False,.667)
    m.box((0,-.204,z+.36),(w+.035,.372,.607),col,.009)
    n=max(1,round(w/1.077))
    for u in split(0,n,w):
        m.box((u,-.192,z+.769),(w/n*.592,.439,.339),col,.016)
        m.box((u,-.189,z+.946),(w/n*.615,.466,.073),col,.006)
        m.box((u,-.219,z+.584),(w/n,.397,.079),col,.005)
def window(m,x,b,w,ht,seed,count=2,c=HONEY,pattern=True,y=-.194):
    glow(m,x,y,b,w,ht,seed,count,round(ht/.818),c,2,.119,pattern,.287 if pattern else 0)
    lintel(m,x,y-.139,b+ht+(.389 if pattern else .21),w+.514,c)
    for s in (-1,1):
        for j in range(round(ht/.363)):
            if (j+int(s))%3:continue
            m.box((x+s*(w*.5+.193),y-.053,b+j*.363+.077),(.167,.147,.253),c,.003,shade=.131)
def oriel(m,x,b,w,top,col=HONEY):
    with basis(m,x,-.214,b,scale=(w/2.67,1,1)):
        h=top-b
        for t in [(.0,.0,2.41,0),(-1.069,.496,.971,-.83),(1.069,.496,.971,.83)]:
            u,offset,d,a=t
            with basis(m,u,-.964+offset*.691,0,a):
                if a==0:d=1.701
                m.box((0,.036,h*.5),(d+.059,.149,h),col,.008)
                for j in range(2):
                    z=.53+j*(h*.5)
                    glow(m,0,-.061,z,d-.246,h*.5-1.33,63+j,2 if a==0 else 1,3,col,2,.091,True,.277)
                for z in [.04,h*.5,h]:
                    m.box((0,-.096,z),(d+.119,.3,.177),col,.013)
                    m.box((0,-.122,z+.117),(d+.179,.322,.074),col,.011)
                for s in [-1,1]:
                    pier(m,d*.49*s,-.142,.133,h-.244,.107,col,False)
        m.box((0,-.506,h),(2.156,1.136,.147),'Roof lead')
        for k in range(6):
            d=1.-k*.098
            m.box((0,-.527*d,-.067-k*.133),(2.133*d,d*1.148,.148),col,.041)
        for u in (-.673,0,.673):sphere(m,u,-.574,-.638,.124,.169,.249,T)
        crest(m,0,-1.019,h*.5+.027,.514,T)
def raven(m,w,b,h,brick=BR,col=HONEY):
    m.box((0,.057,h*.5-.148),(w,.356,h+.516),brick,.004)
    for z,t in [(.216,.61),(.562,.161),(.728,.089),(b-.192,.216),(b-.041,.072)]:
        m.box((0,-.142,z),(w+.033,.27,t),col if z>.48 else CH,.009)
def line(m,w,z,col):
    for dz,dy,t in [(0,.297,.149),(-.137,.216,.069),(.105,.34,.061)]:
        m.box((0,-.153,z+dz),(w+.063,dy,t),col,.006)
def door(m,x,w,z,h,sig,col=HONEY,leaf='Old oak'):
    with basis(m,x,-.153,z):
        paneldoor(m,0,-.101,.0,w,h,leaf,IRON,False,w>1.27)
        half(m,0,-.163,h-.006,w,.727,'Black bronze')
        for j in range(3):hood(m,0,-.23-.09*j,h-.067,w+.096+.184*j,.831+.121*j,.138,col,23,.498)
        m.box((0,-.299,h+.174),(w*.623,.133,.257),IRON,.008)
        if sig:words(m,sig,0,-.375,h+.174,.207 if len(sig)<3 else w*.54,.101,IV,2)
        for s in (-1,1):
            u=s*(w*.5+.21)
            m.box((u,-.173,h*.5),(.443,.322,h+.064),col,.009)
            for off in [-.087,.087]:m.band(u+off,-.347,h*.524,.076,h*.924,'Granite',13)
            for b in [.217,h-.09,h+.016]:m.box((u,-.251,b),(.453,.418,.109),col,.008)
        for step in range(3):
            m.box((0,-.166-.217*step,-.059-.11*step),(w+.671+.138*step,.773,.13),'Granite',.019)
def railclip(m,clip,w,doorx=None,h=1.223,offset=.918):
    spans=[(-w/2+.149,w/2-.149)] if doorx is None else [(-w/2+.149,doorx-1.198),(doorx+1.198,w/2-.149)]
    for a,b in spans:
        if b-a<.4:continue
        railing(m,(a+b)/2,-offset,.029,b-a,h)
        clip.box(((a+b)/2,-offset*.5,.947),(b-a+.058,offset+.093,2.415),IRON)
def first(p):
    h=frame(5703);w=h.w
    m=Surface();clip=Module();raven(m,w,1.064,14.585)
    for z in (4.861,8.524,12.428):line(m,w,z,HONEY)
    for i,u in enumerate(split(0,3,w)):
        for j,b in enumerate([1.259,5.151,8.883]):
            window(m,u,b,1.296,2.336,31*i+j,2)
    cap(m,[(-w*.5,12.703),(w*.5,12.703),(0.,17.644)],-.207,1.684,BR)
    for s in [-1,1]:
        m.box((s*w*.25,-.211,15.189),(5.96,.482,.187),T,.013,rotate(s*.994,'y'))
        m.box((s*w*.25,1.895,15.187),(6.045,4.141,.124),SH,.012,rotate(s*.994,'y'))
        m.box((s*(w*.5-.143),-.272,12.771),(.391,.522,.397),T,.021)
        pipe(m,(w*.5-.14)*s,-.349,.037,12.732)
    window(m,0,12.837,1.989,1.732,127,2,T,True,-.239)
    crest(m,0,-.342,15.869,.571)
    chimney(m,-2.652,2.451,13.14,1.173,3.415,'Brick red',2)
    railclip(m,clip,w,offset=.792)
    h.add(p,m,'Blocks');collision(p,clip,h.p,h.a,h.name)
    h=frame(5705);m=Surface();raven(m,h.w,1.05,14.517)
    door(m,0,1.069,.41,2.339,'1',HONEY,'West End door green')
    for z in [5.235,8.852]:window(m,0,z,.932,2.11,18,1)
    for z in (4.861,8.524,12.428):line(m,h.w,z,HONEY)
    h.add(p,m,'Blocks')
    return frame(5703)
def weston(p):
    labels=[]
    for j,n in [(5804,5),(7399,2),(7400,1),(7401,4)]:
        h=frame(j);labels.append(h);m=Surface();clip=Module();w=h.w;high=faces()[j]['height']
        eave=high-3.877
        raven(m,w,1.063,high,BR)
        for z in (4.663,8.728,eave-.679):line(m,w,z,HONEY)
        mansard(m,w,eave,2.189)
        tooth(m,w,eave,HONEY)
        dx=None
        for k,u in enumerate(split(0,n,w)):
            width=min(w/n*.644,2.121)
            if (j==7401 and k==3)or (j==5804 and k==2):
                door(m,u,1.243,.357,2.518,'3'if j==7401 else'3A')
                dx=u
                stationlamp(m,u-.998,-.548,2.397)
            else:window(m,u,1.222,width,2.384,j+k,2)
            if (j==7399 and k==1) or (j==5804 and k==0):oriel(m,u,4.784,width*1.392,eave-.431)
            else:
                for b in [5.081,9.144]:
                    window(m,u,b,width,min(2.583,eave-b-1.023),j*3+k,3 if j==7401 else 2)
            with basis(m,u,.458,eave+.064,scale=(.711,.735,.774)):
                m.box((0,.822,1.686),(2.084,1.741,3.431),SH,.014)
                glow(m,0,-.096,1.197,1.311,1.361,j+7,2,3,T,1,.104)
                triangle(m,0,-.155,2.696,2.41,.887,T,.451,.115)
                quatre(m,0,-.212,3.082,.11,T,.021)
        if j in (5804,7401):
            for s in (-1,1):
                u=s*(w*.5-.316)
                chimney(m,u,1.688,eave-1.272,1.173,6.657,BR,3)
                pipe(m,u,-.279,-.102,eave)
            for u in np.arange(-w*.5+.491,w*.5-.5,1.277):
                quatre(m,u,-.241,4.211,.123,HONEY,.017)
        railclip(m,clip,w,dx,1.063,1.346 if j in (7399,5804)else .872)
        h.add(p,m,'Blocks');collision(p,clip,h.p,h.a,h.name)
    return labels
def yard(p):
    h=frame(5736);m=Surface();clip=Module();w=h.w;r=Random(1917)
    raven(m,w,1.148,12.576,'Stock',T)
    tooth(m,w,11.78,T)
    for b in (4.019,7.933):line(m,w,b,T)
    ux=split(0,7,w)
    for i,x in enumerate(ux):
        if i in (1,6):
            door(m,x,1.355,.313,2.162,'YARD' if i==6 else 'DEAN’S',T,'West End door black')
        else:window(m,x,1.192,1.859,1.844,i,3,T,False)
        if i==3:
            oriel(m,x,4.334,2.649,11.286,T)
        else:
            window(m,x,4.672,1.997,2.366,i+31,3,T,i%2==0)
            window(m,x,8.593,1.638,2.061,i+42,2,T,False)
        m.box((x,-.092,3.678),(2.624,.106,.103),T,.006)
    for u in [ux[0]-1.398,ux[2]+1.482,ux[4]+1.482,ux[6]+1.394]:pipe(m,u,-.301,.012,11.648)
    for u in (ux[2],ux[5]):chimney(m,u,2.023,11.77,1.482,2.838,'Brick',3)
    for x,sign in [(ux[0]-1.021,1),(ux[4]+.529,-1)]:
        hgt=2.18
        stationlamp(m,x,-.452,hgt)
    for x,wid in [(ux[0],2.822),(np.mean(ux[2:6]),12.168)]:
        railing(m,x,-1.306,.056,wid,1.084)
        clip.box((x,-.66,1.011),(wid,1.37,2.507),JET)
    h.add(p,m,'Blocks');collision(p,clip,h.p,h.a,h.name)
    return h
def plain(p,j,n,style,dx=-1):
    h=frame(j);m=Surface();clip=Module();w=h.w;ht=faces()[j]['height']
    if j in [5800,7445]:
        # finish one external part-bay back from the immutable neighbourhood limit
        d=2.174
        h=h.child(h.name,d/2 if j==7445 else -d/2,w=w-d)
        w=h.w
    c,stone,level,high=style
    raven(m,w,.976,ht,c,stone)
    tooth(m,w,ht-.793,stone) if high else cornice(m,0,-.141,ht-.332,w,stone,True,.91)
    v=(ht-.592)/level
    for i in range(1,level):line(m,w,.255+v*i,stone)
    doorx=None
    for ix,u in enumerate(split(0,n,w)):
        ww=min(w/n*.58,1.733 if level<=3 else 2.133)
        if ix==dx:
            doorx=u
            door(m,u,min(1.361,ww),.238,max(1.914,min(2.49,v-1.213)),'',stone)
        else:window(m,u,1.133,ww,max(.969,v-1.712),ix+42,2,stone,level>3)
        if j==7403 and ix in (1,4):oriel(m,u,4.423,2.673,ht-5.184,stone)
        for k in range(1,level):
            if j==7403 and ix in (1,4)and k<3:continue
            window(m,u,.968+v*k,ww*.927,v-1.529,ix*13+k,2 if ix%2 or ww<1.73 else 3,stone,(ix+k)%3==0)
    if j==5709:
        m.box((0,-.271,4.167),(w,.456,.086),stone,.007)
        crest(m,0,-.408,4.58,.696)
        stationlamp(m,-1.322,-.494,2.187)
    if j in (7403,5800):
        chimney(m,-w*.296,1.483,ht-1.09,1.466,3.581,'Brick',2)
        if j==7403:
            # Ogee cupola on the northern return
            u=-w*.434
            with basis(m,u,1.794,ht-.221):
                m.band(0,0,.73,1.113,1.942,'Granite',8)
                for a in np.arange(8)*pi/4:
                    with basis(m,1.071*sin(a),-1.071*cos(a),0,a):
                        glow(m,0,0,.163,.562,1.138,19,1,2,T,2,.074,True,.149)
                lathe(m,0,0,[(1.272,1.681),(1.211,1.723),(.986,1.904),(.839,2.107),(.638,2.611),(.304,2.822),(.191,2.992),(.053,3.341)],'Patinated roof',16,smooth=True)
                sphere(m,0,0,3.383,.123,.123,.142,GOLD)
    if j in (5743,7403,5800,7445):railclip(m,clip,w,doorx,1.128,.804)
    if w>5.6:pipe(m,w*.5-.217,-.343,.05,ht-.506)
    h.add(p,m,'Blocks');collision(p,clip,h.p,h.a,h.name)
    return h
def run():
    p=Package('Cloister',['https://historicengland.org.uk/listing/the-list/list-entry/1219508','https://historicengland.org.uk/listing/the-list/list-entry/1066405','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.49906%2C-0.1292089&heading=266','June 2014 street imagery on the yard. OSM building numbers, setback oriels, listed Gothic forms.'])
    gone=[]
    extra=[(5708,2,('Brick',HONEY,2,False),-1),(5709,2,('Brick',HONEY,2,False),0),(5737,3,('Stock',T,3,True),-1),(5743,2,('Stock',T,3,True),-1),(7403,6,('Stone',T,4,True),4),(5800,3,('Stone',T,4,True),1),(7445,2,('Brick',HONEY,4,False),-1)]
    strip(gone,[5703,5705,7399,7400,7401,5804,5736,5657]+[a[0]for a in extra],'Dean’s Yard',STYLE+('Entry / portland',))
    a=first(p);west=weston(p);b=yard(p)
    fs={j:plain(p,j,*other)for j,*other in extra}
    shots=[]
    for h,eye,to in [(a,(-.423,-8.9,1.631),(1.213,.0,5.632)),(a,(-.14,-5.97,1.646),(4.441,1.55,2.487)),(west[-1],(11.21,-8.854,1.646),(-4.242,.0,6.484)),(west[-1],(-.811,-19.555,1.637),(-4.486,.0,8.797)),(west[0],(3.598,-16.386,1.661),(-1.,0.,6.613)),(b,(-7.625,-20.421,1.682),(.661,0.,5.87)),(b,(4.89,-7.116,1.598),(7.921,0.,2.762)),(fs[7403],(5.41,-11.591,1.639),(-.698,0.,8.349)),(fs[5709],(1.622,-4.756,1.614),(-.139,0.,2.354))]:
        shots.append(h.view(3560+len(shots),eye,to,84))
    csv_view(shots,'YardView')
    p.notes=['No 1 arched return, No 3 south range, north passages and Great Smith Street returns. Exact tracery and assignments to volumes inferred. Existing school, road and courtyard access retained.']
    keep(p,gone)
if __name__=='__main__':run()
