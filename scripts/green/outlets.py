import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Twenty commercial spaces in the green edition; shop coordinates are source metres.
No new venues are inferred from a window or a street name."""
from core import *
from dataclasses import dataclass
import film_arcade as underground
import film_herald as commons
@dataclass
class Shop:
    idx:int
    h:Facing
    style:str
    title:str
    name:str
    x:float
    depth:float
    opening:float
    @property
    def door(self):
        return self.h.child(self.name,self.x,w=self.opening)
def green_shops():
    entries=[]
    def add(h,style,title,name='',x=0.,d=3.82,o=1.884):
        entries.append(Shop(len(entries),h,style,title,name or h.name,x,d,o))
    for j,(u,v,name,style) in enumerate(underground.ENTRIES):
        width=underground.SPAN*(v-u)-.086
        p=underground.bs(underground.SPAN*(u+v)*.5,3.741)
        h=Facing(name,p,underground.WA,width)
        add(h,style,['超市','三明治与咖啡','纸杯蛋糕','咖啡店','三明治与咖啡','报刊亭'][j],['Tesco Express','Pret · Westminster',"Lola’s Cupcakes",'Caffè Nero','Treats','News'][j],d=3.71,o=min(2.15,(width/(2*max(2,round(width/2.93))))*2.))
    for j,h in enumerate(terrace):
        add(h,['dining','tapas','cafe','books','italian','ramen'][j],['餐厅','西班牙小馆','三明治与咖啡','书店','意式餐厅','亚洲风味餐厅'][j],['giraffe','La Gamba','Pret · Southbank','Foyles','Strada','wagamama'][j],d=7.53,o=2.07)
    for j,i in enumerate((16,17,19)):
        r=Outlet(book()['shops'][i])
        h=Facing('Walk '+str(i),r.p,r.a).child('Unit '+str(i),r.x,w=r.w)
        if j==2:
            add(h.child('Cabmen’s Shelter',0,3.514,angle=pi,w=5.08),'kiosk','车夫茶亭',d=2.751,o=1.012)
        else:
            add(h,'gift',['女王步道礼品铺','冰淇淋亭'][j],['Queen’s Walk · 01','Queen’s Walk · Ices'][j],d=r.d-.17,o=1.41)
    add(COUNTY.child('Zen Café',-2.522,210.625,angle=-pi/2,w=8.16),'cafe','咖啡店',d=4.16)
    pub=Facing('The Red Lion',commons.RL,commons.A,5.682)
    add(pub,'pub','英式酒吧',x=5.682/3,d=6.25,o=1.455)
    for i in (4,2):
        x,y,a,w,n,kind=commons.SECTIONS[i];name='St Stephen’s Tavern' if i==4 else 'UK Parliament Shop'
        h=pub.child(name,x,y,angle=a,w=w);h.p[2]+=commons.grade(h.p)
        add(h,'pub' if i==4 else 'gift','英式酒吧' if i==4 else '议会礼品店',x=0. if i==4 else -w*.375,d=4.934,o=1.947)
    add(DERBY,'hall','临街门厅','Derby Gate',x=.859,d=3.88,o=1.126)
    assert len(entries)==20
    return entries
if __name__=='__main__':
    vs=[]
    for i in green_shops():
        h=i.door
        print(i.idx,i.name,h.p.round(3),round(h.a,3),round(i.opening,2),round(i.depth,2))
        for j,pos in enumerate([(1.382,-4.136,1.657),(0.,-1.737,1.643),(.0,1.676,1.676)]):
            vs.append(h.view(4500+i.idx*3+j,pos,(0.,.194 if j==0 else 1.584 if j==1 else 4.67,1.419),85.))
    csv_view(vs,'Entrances')
