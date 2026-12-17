import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Five separate layouts. Interior details stop at what a pedestrian can see."""
from kit import *
from film_arcade import barista,showcase
from film_courts import collision
from instances import attach
from surgery import placed,position,rc
CLAY='Cayenne';SPICE='Corn';RED='Red cloth';TAN='Rattan'
def sideboard(m,x,y,w,c,reeds=True):
    m.box((x,y,.552),(w,.538,.883),c,.011)
    m.box((x,y,.142),(w+.014,.562,.083),INK,.007)
    m.box((x,y,1.015),(w+.076,.59,.057),PAPER,.008)
    if reeds:
        n=max(7,round(w/.064))
        for j in range(n):
            m.box((x+((j+.5)/n-.5)*w,y-.274,.575),(.037,.035,.768),TEAK,.006)
def wallrack(m,x,y,z,w,n):
    for dx in (-.46*w,.46*w):m.band(x+dx,y+.097,z+.163*n,.016,n*.369,BRASS,8)
    for j in range(n):
        zz=z+.34*j
        m.box((x,y,zz),(w,.288,.029),OAK,.005)
        m.box((x,y-.147,zz),(w+.009,.024,.044),BRASS,.003)
        if j:m.box((x,y-.066,zz-.026),(w-.051,.02,.012),'Interior light')
def drinks(m,x,y,w,r,colour):
    sideboard(m,x,y,w,colour,False)
    wallrack(m,x,y,1.095,w,3)
    for j in range(3):
        for i in range(int((w-.167)/.093)):
            if r.random()<.124:continue
            u=x-w*.5+.119+i*.093
            with basis(m,u,y+r.uniform(-.05,.03),1.112+.34*j,r.uniform(-.418,.319),scale=(1,1,r.uniform(1.187,1.416))):
                glass(m,0,0,0,r.choice(['Verde',INK,TEAK,WINE,'Olive',BRASS]))
def oven(m,x,y,r):
    sideboard(m,x,y,2.171,'Hearth')
    m.box((x,y+.181,1.579),(2.106,.73,1.243),'Hearth',.008)
    m.box((x,y-.213,1.312),(1.198,.036,.541),JET)
    for i in range(20):
        a=(i+.5)*pi/20
        m.box((x+.671*cos(a),y-.224,1.117+.576*sin(a)),(.107,.184,.17),'Fired tile' if i%4 else 'Roast',.007,rot=rotate(pi/2-a,'y'))
    for i in range(15):
        u=(i-7)*.067
        m.band(x+u,y-.25,1.172+r.uniform(.0,.018),.025,r.uniform(.043,.167),'Deck light' if i%4==2 else 'Lemon',7,.007)
    m.box((x,y-.27,1.111),(1.664,.336,.074),'Scott granite',.006)
    m.band(x,y+.068,2.564,.223,1.074,BRASS,16)
    m.box((x,y,2.147),(2.213,.879,.17),BRASS,.014)
def roundplate(m,x,y,z,r,style):
    m.band(x,y,z+.014,.117,.028,PAPER,21,.16)
    m.band(x,y,z+.029,.123,.013,'Waxed wood' if style==0 else CLAY,18)
    for j in range(17):
        a=tau*j/17;d=r.uniform(.012,.105)
        sphere(m,x+cos(a)*d,y+sin(a)*d,z+.046,.016,.019,.011,r.choice([SPICE,'Privet',CLAY,'Vellum','Bordeaux']),6,3)
def table_ware(m,x,y,z,r,kind):
    if kind==4:
        roundplate(m,x,y,z,r,0)
        m.box((x-.191,y-.02,z+.01),(.06,.186,.016),BONE,.004)
    elif kind==5:
        m.band(x,y,z+.051,.078,.096,'Porcelain',21,.143)
        m.band(x,y,z+.103,.134,.009,'Roast',21)
        for j in range(11):
            sphere(m,x+r.uniform(-.078,.074),y+r.uniform(-.064,.062),z+.117,.026,.023,.008,r.choice([PAPER,LEAF,SPICE]),6,3)
        for c in [-1,1]:m.tube((x-.185+c*.009,y-.055,z+.014),(x+.151+c*.009,y+.064,z+.145),.004,TEAK,6,.003)
    else:roundplate(m,x,y,z,r,1)
def kitchen(p,m,h,idx,r):
    w=h.w;half=w*.5
    if idx==0:
        barista(m,2.675,.512,1.886,'Table green',r)
        sideboard(m,-3.091,.474,2.099,'Table green')
        for j in range(4):
            x=-3.819+j*.473
            mug(m,x,.363,1.046,CLAY if j==2 else PAPER,True)
            mug(m,x+.141,.438,1.046,'Lemon')
        booklet(m,-2.26,.303,1.047,.292,'BRUNCH')
        for j,t in enumerate(['BREAKFAST','BRUNCH','ALL  DAY']):
            card(m,-3.781+.683*j,.29,2.126,.522,.701,[t,'COFFEE','JUICE','TOAST'],r,TEAK,PAPER,'Table green')
        for j in range(6):
            with basis(m,5.564+j*.511,.295,1.838):
                postcard(m,0,0,0,.407,.744,r.choice([CLAY,'Lemon','Table green']),IV,INK,r)
        for x in [1.712,2.611,3.584]:pendant(m,x,.492,3.01,2.322+.11*cos(x*4),1,CLAY,.19)
    elif idx==1:
        drinks(m,-3.794,.471,2.498,r,WINE)
        sideboard(m,3.364,.419,2.284,TEAK)
        for j in range(4):
            x=2.631+.445*j
            table_ware(m,x,.341,1.044,r,1)
            m.band(x,.386,1.201,.161,.014,BRASS,14)
            for k in [-1,1]:m.band(x+k*.153,.413,1.124,.006,.167,BRASS,6)
        for j in range(3):pendant(m,2.66+j*.699,.431,3.098,2.187+j%2*.191,2,BRASS,.13)
        for j,t in enumerate(['CAVA','TAPAS','GALICIA']):
            words(m,t,-4.486+j*.672,.283,2.318,.55,.103,'Old gilt')
        ledge(m,-3.22,-.184,.07,1.394,r,'Teal',('Pearl white','Civic cream','Lemon'))
    elif idx==2:
        showcase(m,-3.269,.49,2.671,'Pret',r,RED)
        showcase(m,-6.08,.487,2.394,'Pret',r,INK)
        barista(m,3.447,.548,2.451,RED,r)
        for t,x in [('SANDWICHES',-6.064),('MADE  TODAY',-3.268)]:
            m.box((x,.374,1.763),(2.286,.161,.221),RED,.011)
            words(m,t,x,.288,1.754,1.729,.113,'Ivory')
        for j,t in enumerate(['ESPRESSO','LATTE','TEA']):
            card(m,2.737+j*.791,.392,2.079,.724,.676,[t,'BLEND','MILK','ICED'],r,BRASS,CHALK,IV)
        pots(m,5.836,.401,.11,r,'Rattan',1.957)
        for x in [5.24,6.491,7.219]:pendant(m,x,.512,3.149,2.052+.229*sin(x*7),0,BRASS,.123)
    elif idx==4:
        oven(m,3.446,.563,r)
        drinks(m,-3.58,.453,2.056,r,'Olive')
        for s in [-1,1]:pots(m,s*5.446,.363,.093,r,CLAY,1.372)
        card(m,1.889,.281,1.774,.679,.946,['STRADA','PIZZA','PASTA','WINE'],r,TEAK,INK,IV)
        for x in [-1.931,4.94]:pendant(m,x,.387,2.814,2.036,1,'Old gilt',.166)
    else:
        for s in [-1,1]:
            x=2.181*s
            sideboard(m,x,.457,1.413,JET)
            for j in range(3):table_ware(m,x+.394*(j-1),.374,1.044,r,5)
            for j in [0,1]:
                pendant(m,x-.251+j*.491,.442,2.993,2.216-.223*j,2,TEAK,.156)
            m.box((x,.283,1.433),(1.367,.054,.164),INK,.006)
            words(m,'RAMEN'if s<0 else 'NOODLES',x,.242,1.441,.748,.073,IV)
    for s in [-1,1]:
        x=s*min(half-.994,3.317)
        warm(p,h,x,.881,2.791,(x,.312,1.203),149,67)
        warm(p,h,s*.981,1.526,2.942,(s*1.513,3.847,1.242),175,58,(1.,.855,.668))
    if idx in (0,2,4):warm(p,h,half-1.42,1.117,2.741,(half-1.285,.741,.951),139,58)
def parasol(m,x,y,w,d,coat,letters,dye):
    with basis(m,x,y,.021):
        m.box((0,0,.033),(.463,.463,.066),'Scott granite',.011)
        m.band(0,0,.196,.059,.28,INK,11)
        m.band(0,0,1.494,.031,2.907,STEEL,11)
        m.band(0,0,2.069,.074,.086,STEEL,10)
        m.band(0,0,2.941,.093,.069,INK,12,.04)
        c=[(w*.5,d*.5),(-w*.5,d*.5),(-w*.5,-d*.5),(w*.5,-d*.5)]
        for j in range(4):
            u,v=np.array(c[j]),np.array(c[(j+1)%4])
            # Slight dip in each fabric span, with a piped lower edge.
            base=np.r_[u,2.436]
            m.tube((0.,0.,2.889),base,.018,STEEL,8)
            m.tube((0.,0.,2.06),np.r_[u*.631,2.578],.013,STEEL,7)
            prev=base
            for l in range(6):
                f=(l+1)/6.
                q=np.r_[u+(v-u)*f,2.436-.04*sin(pi*f)]
                ve=[prev,q,np.array((0.,0.,2.916)),prev-[0,0,.205],q-[0,0,.205]]
                tri=np.array([[0,1,2],[0,3,4],[0,4,1]],'i')
                m.poly(ve,np.vstack([tri,tri[:,::-1]]),coat)
                m.tube(ve[3],ve[4],.009,coat,6)
                prev=q
        words(m,letters,0,-d*.5-.009,2.297,min(1.37,w*.638),.122,dye)
        for s in (-1,1):
            with basis(m,s*(w*.5+.009),0,2.297,s*pi/2):words(m,letters,0,0,0,min(1.03,d*.493),.113,dye)
def outside(p,m,h,idx,r,retired):
    clip=Module()
    # The grey circular umbrellas are replaced only on the three verified patios.
    if idx in [0,1,2]:
        for a,c,t,v,labels in placed(h,[-h.w*.49,-4.44,-.08],[h.w*.49,-4.19,.2]):
            if not any(k.startswith(('Open shade','Stowed shade'))for k in labels):continue
            if not permitted(position(t,rc.mesh(c['mesh'])['p'])).all():continue
            retired.append(dict(actor=a['label'],mesh=c['mesh'],transform=t,reason='RFH canvas'))
        arr=[[-1.432,4.34,7.147],[-3.409,-.197,3.012],[-5.223,-2.571,2.816,5.49]][idx]
        for j,u in enumerate(arr):
            w=(2.684 if idx==0 else 3.059 if idx==1 else 2.569)
            y=-4.498
            if not within(h,[(u+s*w/2,y+b*1.652)for s in [-1,1]for b in [-1,1]]):continue
            parasol(m,u,y,w,3.189,[IV,'Linen',RED][idx],['giraffe','LA GAMBA','PRET A MANGER'][idx],INK if idx!=2 else IV)
            clip.box((u,y,1.134),(.243,.243,2.222),INK)
        for x in [[8.464,1.254],[-4.933,4.461],[-6.758,6.967]][idx]:
            for d in [2.034,4.653,7.075]:
                if abs(x-1.254)<.05 and d>=7:continue
                shrub(m,x,-d,.03,.324+r.uniform(-.024,.031),r,'Paine'if idx!=1 else 'Teal')
                clip.box((x,-d,.452),(.499,.499,.873),INK)
        u=[9.15,5.128,7.751][idx]
        tone=['Table green','Teal',RED][idx]
        m.box((u,-6.703,.768),(.447,.238,1.521),STEEL,.013)
        m.box((u,-6.703,1.667),(.476,.252,.912),tone,.017)
        for j,t in enumerate(['giraffe','LA GAMBA','PRET'][idx]):
            if t!=' ':words(m,t,u,-6.839,1.985-j*.092,.091,.071,IV)
        card(m,u,-6.835,1.041,.352,.427,['MENU','DRINKS','FOOD'],r,tone)
        clip.box((u,-6.703,1.051),(.475,.244,2.126),INK)
        if idx==1:
            for s in [-1,1]:
                x=(-4.895 if s<0 else 4.425)
                for y in [-3.354,-5.897]:
                    with basis(m,x,y,.007,ang=pi/2*s):
                        m.box((0,-.313,.291),(1.86,.061,.573),'Teal',.006)
                        for k in range(12):
                            spray(m,r.uniform(-.83,.83),-.147,.858+r.uniform(-.179,.231),r,r.choice([-1,1]),.186,r.choice(['Pearl white','Lemon','']))
                        m.box((0,-.366,1.039),(1.916,.043,.047),BRASS,.005)
    if idx==4:
        for x in [-5.238,-4.516,4.747,5.56]:
            pots(m,x,-1.147,.022,r,'Fired tile',1.473,True)
            clip.box((x,-1.147,.37),(.347,.347,.74),INK)
    if idx==5:
        for x in [-2.381,2.412]:
            m.box((x,-.243,1.966),(.429,.019,1.073),JET,.011)
            for j,t in enumerate('RAMEN'):words(m,t,x,-.262,2.313-j*.169,.122,.131,IV)
    if clip.p:collision(p,clip,h.p,h.a,h.name+' patio')
def build():
    p=Package('Dining',['https://www.southbankcentre.co.uk/food-and-drink/restaurants/','https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.506376%2C-0.11732&heading=134','Waterfront seating, planters and parasols informed by June 2026. Interior arrangements indicative.'])
    gone=[]
    for j,h in enumerate(terrace):
        if j==3:continue
        m=Module();r=Random(8118+j)
        kitchen(p,m,h,j,r);outside(p,m,h,j,r,gone)
        h.add(p,m)
        p.notes.append(h.name+' street display, fittings and light')
    p.save();attach(p.name,gone)
    print('retired shades',len(gone))
if __name__=='__main__':build()
