"""25 Wardour Street. Non-emissive pastry, display dishes and folded paper."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from film_trade import *
from film_recut import attach,variant,mesh,LAYER
from math import pi,cos,sin,tau
import pack as pk
SOURCE='M_954d59b1c271eb84280143'
def revise():
    data=mesh(SOURCE)
    xyz=data['p'][data['f']].mean(1)
    x,y,h=xyz.T
    region=(abs(y-.651)<.186)&(abs(x-3.02+.889)<.672)
    remove=np.zeros(len(x),bool)
    for j,n in enumerate([4992,8800,4672,4992]):
        select=region&(h>.700+j*.274)&(h<.835+j*.274)
        assert select.sum()==n
        remove|=select
    light=np.rint(data['m']*512-.5).astype(int)==pk.palette['Cafe gold']['id']
    assert light.sum()==14704 and h[light].max()<2.52
    # On the deep display change just the baked goods. Keep the bronze plinth.
    for key,which in [('Rattan',light),('Corn',light&(h>1.14)),('Old gilt',light&(abs(h-.593)<.036))]:
        data['m'][which]=(pk.palette[key]['id']+.5)/512
    return variant(SOURCE,data,remove,'Front four shelves restocked by their matching bilingual shelf descriptions. Non-emissive secondary cases.')
def bun(m,kind,r):
    if kind=='pandan':
        for j in range(4):
            ma=['Clover','Bone china','Clover','Vellum'][j]
            m.box((0,0,.017+j*.02),(.112,.114,.023 if j%2==0 else .017),ma,.003)
        for j in range(3):
            sphere(m,-.024+j*.021,.007*(j-1),.088,.018,.016,.011,'Bone china',9,5)
        sphere(m,.022,-.017,.101,.012,.012,.016,'Claret',9,6)
        m.box((-.017,.009,.101),(.048,.011,.003),'Privet',.001,rot=rotate(.691,'z'))
        return
    if kind=='tart':
        m.band(0,0,.019,.044,.038,'Rattan',24,.062)
        m.band(0,0,.031,.059,.013,'Corn',30,.064)
        m.band(0,0,.039,.053,.005,'Lemon',26,.052)
        for j in range(18):
            a=tau*j/18
            m.tube((.043*cos(a),.043*sin(a),.004),(.061*cos(a),.061*sin(a),.034),.0033,'Corn',5)
        for j in range(r.randint(3,7)):
            a=r.random()*tau;t=r.uniform(.013,.046)
            sphere(m,t*cos(a),t*sin(a),.0413,r.uniform(.002,.0047),.0035,.0009,'Roast',6,4)
        return
    color={'pork':'Corn','pine':'Rattan','custard':'Vellum'}[kind]
    m.band(0,0,.018,.048,.034,'Rattan' if kind!='custard' else 'Linen',17,.066)
    sphere(m,0.,0.,.034,.067,.063,.043,color,15,7)
    if kind=='pine':
        for i in [-2,-1,0,1,2]:
            for j in [-2,-1,0,1,2]:
                if i*i+j*j>5:continue
                ang=.0203*i;step=.0195*j
                m.box((ang,step,.076-.0024*(i*i+j*j)),(.0187,.0179,.007),r.choice(['Lemon','Corn','Rattan']),.002,rot=rotate(i*.102,'y')@rotate(-j*.101,'x'))
    elif kind=='pork':
        for i in range(9):
            a=r.uniform(0,tau);q=r.uniform(.004,.034)
            m.box((q*cos(a),q*sin(a),.077-.005*(q/.033)**2),(.007,.003,.0017),'Vellum',.0006,rot=rotate(r.uniform(0,pi),'z'))
    else:
        for j in range(7):
            a=j*tau/7
            m.tube((.041*cos(a),.041*sin(a),.061),(.006*cos(a-.38),.006*sin(a-.38),.081),.0057,'Bone china',7,.004)
def stock(m):
    r=Random(302614)
    n=0
    for j,stock in enumerate([('pine','pork'),('tart','custard'),('pandan','tart'),('custard','pine')]):
        for s,flav in zip((-1,1),stock):
            x=2.131+s*.325;z=.701+j*.274
            m.box((x,.671,z+.003),(.607,.434,.007),STEEL,.002)
            m.box((x,.669,z+.007),(.588,.413,.003),'Linen',.0007,rotate(r.uniform(-.021,.021),'z'))
            for y in (.454,.888):m.box((x,y,z+.009),(.609,.008,.016),'Alloy',.002)
            for dx in (-.302,.302):m.box((x+dx,.671,z+.01),(.009,.431,.018),'Alloy',.003)
            for u in range(4):
                for v in range(2):
                    if (j*5+s*2+u*3+v)%9==0 or (j,s,u,v)==(2,-1,3,0):continue
                    pos=x+(u-1.5)*.145+r.uniform(-.004,.004)
                    co=.666+(v-.5)*.179+r.uniform(-.014,.018)
                    size=r.uniform(.93,1.011)
                    with basis(m,pos,co,z+.009,r.uniform(-.22,.22),scale=(size,size,r.uniform(.933,1.143))):bun(m,flav,r)
                    n+=1
            for c in range(9):
                m.band(x+r.uniform(-.262,.262),.669+r.uniform(-.179,.179),z+.01,r.uniform(.001,.003),.002,r.choice(['Oak','Corn']),5)
    return n
def build():
    h=shops(9,9)[0]
    assert abs(h.w-3.02)<.0001
    p=begin('Pastry',[h],['https://chinatown.co.uk/en/brands/chinatown-bakery/'])
    count=stock(h.m);h.commit(p)
    p.notes.append(dict(pastries=count,tiers=4,labelsMatched=8,materials='Non-emitting display. Existing lamps kept. Serving selection is illustrative.'))
    p.save()
    attach(LAYER/'Pastry.json',[revise()])
if __name__=='__main__':build()
