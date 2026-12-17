import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Short public bays behind the existing window dressing, with fitted returns.
These three layouts are interpretations of programme, not measured interiors.
"""
from doorframe import *
from film_pastry import bun

def furnish(work,e):
    i=e.i;z=e.level; p=work.p
    a=max(-e.s.h.w*.5-e.s.x+.118,{15:-2.423,18:-1.039,19:-1.719}[i])
    b=min(e.s.h.w*.5-e.s.x-.118,{15:3.368,18:3.744,19:1.792}[i])
    depth={15:4.063,18:4.42,19:3.75}[i]
    start={15:1.269,18:1.81,19:.516}[i]
    ceiling={15:2.758,18:2.813,19:2.684}[i]
    work.clear(e,[a,start,z-.015],[b,depth,z+ceiling])
    # A second, narrower opening connects the inside of the surround to the public floor.
    work.clear(e,[max(a,-e.r),e.y+.167,z+.011],[e.r,start+.271,z+e.head])
    if i==18:work.clear(e,[.464,1.402,z+.006],[1.369,2.27,z+2.33])
    # Local floor origin, tightly constrained to the box cut above.
    h=e.h.child(e.s.name,0,0,z)
    m=Surface();n=Module();r=Random(i+718);w=b-a;cx=(a+b)*.5
    L=depth-start
    finish={15:'Ivory',18:'Civic cream',19:'Portland'}[i]
    timber={15:'Teak',18:'Walnut',19:'Black bronze'}[i]
    floor={15:'Dressed',18:'Old oak.001',19:'Reveals'}[i]
    def box(pos,size,material,bevel=0.,collide=False):
        m.box(pos,size,material,bevel)
        if collide:n.box(pos,size,material)
    def cub(x0,x1,y0,y1,lo,top,material,bev=.0,hard=False):
        box(((x1+x0)*.5,(y1+y0)*.5,(lo+top)*.5),(x1-x0,y1-y0,top-lo),material,bev,hard)
    # Continuous floor, narrow brass separator and timber or stone finish.
    cub(a,b,start,depth,-.106,.002,floor,0,True)
    cub(max(-e.r,a),e.r,e.y+.267,start+.018,-.092,.001,floor,0,True)
    cub(max(-e.r,a),e.r,start-.013,start+.012,.002,.006,BRASS,.001)
    pitch=.168 if i==18 else .509
    for j in range(1,int(w/pitch)+1):
        box((a+j*pitch,(start+depth)/2,.003),(.003,L,.002),'Dull lead')
    if i!=18:
        for j in range(1,int(L/pitch)+1):box((cx,start+j*pitch,.003),(w,.003,.002),'Dull lead')
    cub(a,b,start,depth,ceiling-.012,ceiling+.081,finish)
    for x,s in ((a,1),(b,-1)):
        box((x-.028*s,(start+depth)/2,ceiling*.496),(.085,L+.065,ceiling+.072),finish,0,True)
        for zh,ht,wd in ((.108,.198,.067),(.952,.043,.053),(ceiling-.119,.142,.107)):
            box((x+s*wd*.5,(start+depth)*.5,zh),(wd,L,ht),timber,.004)
        # Reveal at the side of the room, behind the historic frontage
        xf=max(a,-e.r) if s==1 else e.r
        if abs(x-xf)>.08:
            box(((x+xf)*.5,start+.016,ceiling*.5),(abs(x-xf),.078,ceiling),finish,0,True)
            box(((x+xf)*.5,start+.079,.105),(abs(x-xf),.063,.209),timber,.004)
    box((cx,depth+.02,ceiling*.5),(w,.098,ceiling+.076),finish,0,True)
    box((cx,depth-.059,.088),(w,.062,.172),timber,.005)
    box((cx,depth-.082,ceiling-.112),(w,.123,.219),timber,.006)
    if i==19:
        # A public entrance hall only. No modeled access past the internal door.
        x=cx-.416;yd=depth-.098
        box((x,yd,1.129),(1.37,.094,2.26),'Teak',.009)
        rim(m,x,yd-.063,1.151,1.452,2.342,.084,.121,'Walnut')
        for ht,den in ((.528,.736),(1.51,1.056)):
            rim(m,x,yd-.068,ht,1.06,den,.037,.051,'Old oak.001')
        box((x+.474,yd-.118,1.069),(.064,.048,.283),'Old gilt',.014)
        box((x+.426,yd-.168,1.048),(.172,.052,.038),'Old gilt',.011)
        rim(m,b-.664,depth-.15,1.57,.808,.906,.044,.056,'Black bronze')
        box((b-.664,depth-.134,1.57),(.774,.038,.855),'Marine')
        for j,s in enumerate(('DERBY','GATE')):
            words(m,s,b-.664,depth-.166,1.76-j*.218,.582,.118,'Old gilt')
        box((b-.314,1.93,.246),(.479,1.98,.492),timber,.017,True)
        box((b-.326,1.93,.503),(.496,1.986,.074),'Verde',.025)
        shrub(m,a+.391,depth-.489,.015,.208,r)
        pendant(m,cx,2.013,ceiling,2.332,0,'Old gilt',.13)
        warm(p,h,cx,2.178,2.25,(cx,2.92,.3),53,72)
    else:
        # Backlit shelving and a short, return-ended counter with a public aisle.
        mix=i==15
        x=(a+b)*.5+.21
        span=w-1.213
        rear=depth-.322
        box((x,rear+.072,1.23),(span,.307,2.446),timber,.009,True)
        box((x,rear-.091,1.316),(span-.105,.025,2.101), 'Chalkboard' if mix else 'English green')
        for loc in (-1,0,1):
            box((x+loc*(span*.5-.042),rear-.192,1.208),(.066,.213,2.417),timber,.006)
        for j in range(4):
            zs=.41+j*.461
            box((x,rear-.189,zs),(span,.229,.041),timber,.004)
            box((x,rear-.308,zs),(span,.021,.029),'Old gilt',.004)
            if j>0:box((x,rear-.287,zs-.025),(span-.084,.024,.007),'Interior light')
            count=int(span/.24)
            for k in range(count):
                if r.random()<.156:continue
                xx=x+span*((k+.5)/count-.5)
                if abs(xx-x)<.075:continue
                if mix:
                    mat=r.choice(['Bone china','Tarnished copper','Tea rose','Chalkboard'])
                    ht=r.uniform(.124,.225)
                    m.band(xx,rear-.192,zs+ht*.5+.021,.072,ht,mat,10)
                    m.band(xx,rear-.192,zs+ht+.033,.076,.023,'Nickel',10)
                else:
                    for f in range(3):
                        dy=r.choice(['Black label','Paine','Spruce','Navy moquette','Claret glass','Walnut'])
                        ht=r.uniform(.201,.342)
                        box((xx+(f-1)*.049,rear-.202,zs+ht*.5+.022),(.043,.16,ht),dy,.003)
                        box((xx+(f-1)*.049,rear-.285,zs+.114),(.028,.006,.018),'Old gilt')
        text='COFFEE    &    TEA'if mix else 'WESTMINSTER'
        words(m,text,x,rear-.227,2.211,min(2.41,span-.338),.125,IV)
        till=depth-1.147;leg=x+.17;span2=span*.79
        box((leg,till,.489),(span2,.523,.971),timber,.009,True)
        for j in range(1,18):
            box((leg+span2*(j/18-.5),till-.271,.474),(.018,.024,.902),'Old oak.001',.004)
        box((leg,till,.986),(span2+.06,.606,.085),'Dressed',.017)
        box((leg,till-.286,.136),(span2,.013,.044),BRASS)
        for j in range(3):
            xx=leg+span2*(j-1)*.242
            if mix:mug(m,xx,till-.085,1.029,'Civic cream',j==1)
            else:booklet(m,xx,till-.081,1.029,.222,('LONDON','UK','RIVER')[j])
            tagged(m,xx,till-.244,1.03,'TEA'if mix else 'BOOKS')
        for j in (-1,1):
            pendant(m,leg+j*span2*.283,till-.055,ceiling,2.34,1 if mix else 2,BRASS,.123)
        warm(p,h,leg,till-.31,2.36,(leg,till+.223,.86),62,72)
        shrub(m,a+.349,depth-.498,.01,.197,r)
    h.add(p,m,'Street')
    collision(p,n,h.p,h.a,e.s.name)
