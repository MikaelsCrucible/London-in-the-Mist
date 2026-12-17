"""Blender crossing origins and DSM profiles, from scripts/outer.py at export.
Frame coordinates in metres. Local +Y is the left bank of the crossing axis.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from on_foot import *
from dataclasses import dataclass
from math import *
@dataclass
class Span:
    j:int
    label:str
    start:tuple
    end:tuple
    width:float
    foot:float
    crown:float
    supports:list
    edge:str
    osm:int
    def __post_init__(self):
        self.p=np.array(self.start,'d')
        self.axis=np.array(self.end,'d')-self.p
        self.length=np.linalg.norm(self.axis);self.axis/=self.length
        self.left=np.array([-self.axis[1],self.axis[0]])
        self.steps=np.unique(np.concatenate([np.linspace(a,b,17)for a,b in zip([0.]+self.supports,self.supports+[self.length])]))
        self.bearing=atan2(self.axis[1],self.axis[0])
    def origin(self,x,y=0.):
        x,y=np.broadcast_arrays(x,y)
        return self.p+self.axis*x[...,None]+self.left*y[...,None]
    def local(self,p):return (np.asarray(p)-self.p)@np.column_stack((self.axis,self.left))
    def z(self,x):
        return self.foot+(self.crown-self.foot)*(1.-(2.*np.clip(np.asarray(x)/self.length,.0,1.)-1.)**2)
    def top(self,x):
        return np.interp(x,self.steps,self.z(self.steps))-.01245
    def view(self,x,y,h,tx,ty,tz,fov):
        a=self.origin(x,y);d=self.origin(tx,ty)-a
        return (*a[::-1],h,degrees(atan2(tz-h,np.linalg.norm(d))),degrees(atan2(*d)),fov)
    def walk(self):
        return .86 if self.j==717 else self.width*.5-2.041
    def survey(self):
        v=[];l=self.length;w=self.width
        y=self.walk()
        v.append(self.view(-18.,-w*.86,19.73,19.,-.2,self.z(14.),78.83))
        v.append(self.view(33.,w*1.111,19.157,-16.,.0,self.z(.0)-.74,73.71))
        v.append(self.view(l+26.,w*.83,18.49,l-19.,.0,self.z(l)-.29,73.21))
        v.append(self.view(l-23.,-w*1.23,18.74,l+17.,.0,self.z(l)-.44,75.72))
        v.append(self.view(9.,y,self.top(9.)+1.685,39.,y,self.top(39.)+1.16,76.52))
        v.append(self.view(l*.53,-y,self.top(l*.53)+1.685,l*.53-22.,-y*.85,self.top(l*.53)+.836,79.112))
        v.append(self.view(l-19.,y,self.top(l-19.)+1.67,l+16.,y*.94,self.z(l)-.513,77.39))
        return v
BRIDGES=[
 Span(716,'Lambeth',(-222.54,-1023.907),(14.334,-1055.36),19.275,7.83,11.564,[41.6,91.8,146.6,196.8],'Maroon',378460900),
 Span(720,'Waterloo',(173.04,714.94),(394.23,340.06),24.834,14.257,14.984,[102.4,179.7,256.7,333.4],'Portland',208169532),
 Span(714,'Blackfriars',(1147.54,542.44),(1142.41,837),34.885,9.35,12.818,[56.78,116.47,179.03,238.89],'Maroon',123464163),
 Span(719,'Vauxhall',(-471.51,-1746.15),(-252.55,-1898.49),24.21,8.324,11.112,[55.9,104.5,154.5,203.7],'Maroon',378283142),
 Span(718,'Southwark',(1900.34,717.59),(1822.82,485.74),18.138,10.37,12.914,[47.7,92.7,139.8,184.5],'Teal',378492763),
 Span(717,'Millennium',(1553.45,839.1),(1550.17,551.51),4.641,10.62,13.59,[81.2,222.5],'Steel',659424463)]
if __name__=='__main__':
    save('OuterDecks',[v for b in BRIDGES for v in b.survey()],1000)
    for i,b in enumerate(BRIDGES):print(b.label,1000+7*i,round(b.length,2))
