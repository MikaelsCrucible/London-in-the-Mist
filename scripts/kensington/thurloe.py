"""Terrace bays, retail and pavement on the short link to Exhibition Road."""
from math import sin,cos,tau,pi
from random import Random

from forms import Model
from imperial import rod
from arcade import shop
from fittings import rack,cycle,bin_model
from planting import leaf

ANGLE=.285


def street_xy(u,v):
    return -3655.11+u*cos(ANGLE)-v*sin(ANGLE),-1146.31+u*sin(ANGLE)+v*cos(ANGLE)


def sash(m,x,z,w,h,trim,c):
    m.panel(x,-.204,z,w,h,c)
    for side in (-1,1):
        m.box(x+w*.5*side,-.269,z,.085,.17,h,'enamel')
        m.box(x+(w+.162)*.5*side,-.287,z,.101,.279,h+.178,trim)
        m.box(x,-.276,z+side*h/2,w+.195,.154,.095,'alabaster')
    for j in (-1,1):
        m.box(x+w*j/6,-.253,z,.024,.065,h,'alabaster')
        m.box(x,-.25,z+h*j/4,w,.073,.025,'alabaster')
    m.box(x,-.313,z,w,.119,.079,'alabaster')
    m.box(x,-.346,z-h*.5-.127,w+.47,.463,.128,trim)
    m.box(x,-.374,z+h*.5+.117,w+.482,.384,.104,trim)


def parade(row,grade):
    w,h=row['length'],row['height']
    m=Model('Thurloe • '+row['id'],row['xy'],grade(*row['xy']),row['angle'])
    rng=Random(row['id']+str(row['xy']))
    shops=sorted(row['shops'])
    north=row['angle']>0
    front='buff' if north else 'ivory'
    m.box(0,.066,h/2-.75,w,.489,h+1.5,front)
    if h>7:
        floors=max(1,round((h-4.44)/3.5))
        height=(h-4.2)/floors
        bays=round(w/2.68)
        span=w/bays
        for k in range(floors):
            base=4.05+height*k
            glassheight=height*(.695 if k<2 else .575)
            if k==0 or not north:
                m.box(0,-.306,base,w,.532,.191,'cream')
            for i in range(bays):
                x=span*(i+.5)-w/2
                z=base+height*.49
                pane=rng.choice(['mirror','night','smoke','tint'])
                sash(m,x,z,span*.51,glassheight,'alabaster',pane)
                if i%3==0:
                    m.box(x-span*.485,-.23,base+height*.47,.22,.344,height,'cream')
                if not k:
                    if north:
                        m.box(x,-.748,base+.064,span,1.392,.183,'cream')
                        length=span/14
                        for j in range(14):
                            u=x+length*(j-6.5)
                            m.post(u,-1.368,base+.152,base+1.126,.014,'iron',6)
                            if j%5==1:
                                m.post(u,-1.368,base+.152,base+1.247,.035,'iron')
                        for dh in (.22,.83,1.096):
                            m.box(x,-1.37,base+dh,span,.075,.046,'iron')
                    else:
                        for s in (-1,1):
                            rod(m,(x,-.4,z+.5*glassheight+.536),
                                (x+s*span*.385,-.4,z+.5*glassheight+.12),.065,'alabaster')
        for i in range(round(w/.33)):
            m.box(-w/2+.16+i*.33,-.448,h-.6,.147,.313,.256,'cream')
        m.box(0,-.361,h-.305,w,.814,.17,'alabaster')
        m.box(0,-.184,h+.04,w,.56,.54,'cream')
        for i in range(1,round(w/7.4)):
            x=i*7.4-w/2
            m.box(x,1,h+.696,.613,1.68,1.83,'umber')
            m.box(x,1,h+1.586,.731,1.752,.169,'ashlar')
            for j in range(3):
                m.lathe(x,.55+j*.45,[(h+1.65,.13),(h+2.02,.101),(h+2.08,.135)],'terra',9)
    # Place retail over the sorted OSM nodes, rather than alphabetically distributing signs.
    if shops:
        dividers=[-w/2]+[(a[0]+b[0])/2 for a,b in zip(shops,shops[1:])]+[w/2]
        if min(b-a for a,b in zip(dividers,dividers[1:]))<3.3:
            dividers=[w*(j/len(shops)-.5) for j in range(len(shops)+1)]
        for j,(_,name,id_) in enumerate(shops):
            a,b=dividers[j:j+2]
            colors=['teagreen','plum','oxblood','railblue','ink','leather']
            tint={'South Kensington Books':'teagreen','Honest Burgers':'iron',
                  'Paul':'charred','Five Guys':'oxblood','Chopstix':'postbox'}.get(name,colors[id_%6])
            shop(m,(a+b)/2,b-a-.048,name,tint,j,awning=(j%2==1 or name=='South Kensington Books'))
            if b-a>5.8:
                x=a+.522
                rod(m,(x,-.26,3.92),(x,-1.948,3.92),.036,'iron')
                for y in (-1.166,-1.804):
                    m.post(x,y,3.66,3.916,.019,'bronze')
                m.box(x,-1.49,3.357,.162,.854,.68,tint)
                for side in (-1,1):
                    m.text(name[:1],x+side*.09,-1.481,3.364,.703,.391,'bronze',side*pi/2)
    else:
        for j in range(max(1,round(w/5.4))):
            span=w/max(1,round(w/5.4))
            x=span*(j+.5)-w/2
            m.box(x,-.261,1.469,span,.48,4.759,'alabaster')
            m.box(x,-.481,1.429,1.714,.142,3.394,'railblue')
            m.panel(x,-.577,2.696,1.45,.663,'mirror')
            m.box(x,-.605,1.171,.44,.112,.078,'bronze')
            for s in (-1,1):
                u=x+1.24*s
                m.lathe(u,-1.126,[(-.561,.224),(.257,.237),(.352,.18),(3.563,.14),
                                   (3.685,.224),(3.785,.225)],'alabaster',16)
            m.box(x,-.84,3.795,span,1.41,.231,'cream')
            m.box(x,-.99,-.058,2.923,1.7,.299,'slab')
    return m


def planter(xy,grade,seed):
    m=Model('Thurloe • tree pot',xy,grade(*xy))
    rng=Random(seed)
    m.lathe(0,0,[(.021,.328),(.082,.386),(.86,.589),(.887,.619),(.924,.615)],'steel',28)
    m.post(0,0,.917,.937,.569,'umber',32)
    m.post(0,0,.857,2.302,.052,'bark',9)
    for i in range(12):
        t=tau*i/12
        rod(m,(0,0,1.65),(.427*cos(t),.427*sin(t),2.45),.028,'bark',6,.008)
    for j in range(1250):
        a=rng.random()*tau
        z=rng.uniform(-.72,.72)
        r=(.79**2-z*z)**.5*rng.random()**.31
        leaf(m,rng,r*cos(a),r*sin(a),2.368+z,rng.uniform(.052,.132),
             rng.choice(['plane','deep','deep','sage','moss']))
    return m


def pavement(grade):
    m=Model('Thurloe • paving',street_xy(0,0),0,ANGLE)
    def p(x,y,h=0):
        return x,y,grade(*street_xy(x,y))+.043+h
    for a,b,c in [(-8.16,-5.76,'shopstone'),(-5.76,-5.6,'grille'),(-5.6,4.558,'setts'),
                  (4.558,4.72,'grille'),(4.72,8.44,'shopstone')]:
        n=max(1,round((b-a)*1.55))
        for j in range(n):
            v=a+(b-a)*j/n
            r=a+(b-a)*(j+1)/n
            for i in range(-54,109):
                u=i*.5
                m.quad(p(u,v),p(u+.5,v),p(u+.5,r),p(u,r),c)
    for u,v in [(-7,-3),(5.82,.77),(11,-3.96),(26.38,1.087),(41.49,-1.481)]:
        z=p(u,v)[2]
        m.box(u,v,z,.847,.641,.043,'steel')
        m.box(u,v,z+.021,.776,.574,.027,'iron')
        for j in range(10):
            for i in range(6):
                m.box(u+(j-4.5)*.075,v+(i-2.5)*.09,z+.035,.047,.063,.008,'steel',.25)
    yield m
    for i,(u,v) in enumerate([(-9.46,.02),(-12.03,-3.42),(8.58,1.06),(17.53,1.07),
                               (31.83,-4.36),(35.49,-4.36),(39.19,-4.36)]):
        yield planter(street_xy(u,v),grade,i)
    for u in (4.04,22.63,-16.11,43.55):
        xy=street_xy(u,2.03)
        yield bin_model(xy,grade,.286)
    for j in range(7):
        x=-14+1.057*j
        yield rack(street_xy(x,3.21),grade,ANGLE+pi/2)
        if j%3:
            xy=street_xy(x-.26,3.21)
            yield cycle(xy,grade(*xy)+.048,ANGLE+pi/2+.087*j,'skyblue' if j==1 else 'metal')
    for i in range(3):
        xy=street_xy(2.49+i*18.73,-.46)
        m=Model('Thurloe • steel column',xy,grade(*xy),ANGLE)
        m.lathe(0,0,[(-.155,.107),(.611,.095),(5.61,.073),(5.837,.077)],'aluminium')
        for s in (-1,1):
            rod(m,(0,0,5.42),(0,s*.679,5.47),.029,'steel')
            m.post(0,s*.77,5.43,5.535,.207,'steel',20)
            m.post(0,s*.77,5.401,5.43,.194,'litwhite',20)
        yield m
    for i in range(13):
        xy=street_xy(1.37+i*3.606,-4.469)
        m=Model('Thurloe • bollard',xy,grade(*xy),ANGLE)
        m.lathe(0,0,[(-.118,.071),(.993,.067),(1.02,.06)],'aluminium')
        m.post(0,0,.895,.939,.071,'stainless',16)
        yield m
