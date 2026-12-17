# Stand each of the seven ridge turrets on a real drum.
def roofdrum(m,src,angle0,x,y,w,d,z):
 def p(dx,dy):return local(src,angle0,x+dx,y+dy)
 m.reset(src,angle0)
 z0=18.926
 m.box((x,y,(z+z0)*.5),(w-.262,d-.263,z-z0+.031),'Anston')
 for h,dm in [(z-3.529,.1),(z-1.981,.22),(z-.377,.41),(z+.307,.258)]:
  m.box((x,y,h),(w+dm,d+dm,.257),'Cut stone' if dm<.33 else 'Anston smoke')
 for key in range(4):
  h=key*pi/2
  mid=p(sin(h)*w/2,-cos(h)*d/2)
  m.reset(mid,angle0+h)
  span=(w if key%2==0 else d)-.654
  n=max(3,round(span/2.41));unitw=span/n
  for j in range(n):
   k=-span*.5+(j+.5)*unitw
   zz=z-5.618;ww=unitw*.689
   m.box((k,-.059,z-2.54),(unitw+.023,.251,6.481),'Anston')
   lancet(m,k,-.21,zz,ww,4.519,'Recess dark','Relief',1,.081,1)
   for v in range(8):m.box((k,-.262,zz+.29+v*.423),(ww-.151,.076,.116),'Roof lead')
   for v in (-1,1):m.cyl((k+ww*v*.45,-.287,zz+1.611),.07,3.632,'Relief',7)
   m.box((k+unitw/2,-.227,z-2.318),(.293,.39,6.357),'Anston light')
   m.box((k,-.281,z-.553),(unitw+.028,.425,.197),'Anston light')
   if j%2==0:rosette(m,k,-.258,z-.027,.326,5)
   m.cyl((k,-.304,z+.403),.103,.884,'Relief',7,.083)
   dx=k*(.74 if key%2==0 else .44)
   m.rod((k,.012,z+.043),(dx,(d*.28 if key%2==0 else w*.13),z+4.27),.052,'Dull lead',6)
  m.box((0,-.121,z+.274),(span+.671,.787,.217),'Cut stone')
 m.reset(src,angle0)


def battlement(m,x,y,z,w,d,kind='Relief',n=6):
 for offset,t in [(-.42,.52),(-.108,.174),(.318,.69)]:
  m.box((x,y,z+offset),(w+(.32 if t<.3 else 0),d+(.32 if t<.3 else 0),t),kind if t>.3 else 'Hood mould')
 for i in range(n):
  for sign in (-1,1):
   dx=(i/(n-1)-.5)*(w-.636)
   dy=(i/(n-1)-.5)*(d-.636)
   loc=(x+dx,y+sign*(d-.441)/2,z+1.071)
   m.box(loc,(.671,.445,.841),kind);m.box(V(loc)+Z*.466,(.766,.561,.117),'Weather bed')
   if i not in (0,n-1):
    loc=(x+sign*(w-.441)/2,y+dy,z+1.073)
    m.box(loc,(.445,.674,.841),kind);m.box(V(loc)+Z*.462,(.561,.77,.117),'Weather bed')
def hallglass(m,x,y,z,w,h):
 # Geometric subdivisions of the nine-light north window. Follow the pointed arch at the shoulders.
 lancet(m,x,y,z,w,h,'Grey grisaille','Tournai',0,.163)
 higharch(m,x,y-.18,z,w+.287,h+.21,.123,'Bath',4)
 for i in (-1,1):
  for j in range(4):
   m.cyl((x+i*(w/2+.087+.19*j),y-.271+j*.047,z+h*.319),.131,h*.638,'Relief' if j%2==0 else 'Bath',8)
 n=9;lane=w/n
 for j in range(n):
  X0=x+(j-4)*lane;t=(1-abs(j-4)/4.56)
  hh=h*.614+.339+2.171*t
  lancet(m,X0,y-.141,z+.08,lane-.139,hh,'Inky','Repoint',0,.069)
  for i in [-1,0,1]:
   m.box((X0+i*lane*.238,y-.183,z+hh*.478),(.03,.042,hh*.917),'Dull lead')
  for dz in grid(.426,hh-.998,11):
   m.box((X0,y-.173,z+dz),(lane-.184,.061,.027),'Dull lead')
  if j:
   m.cyl((X0-lane/2,y-.291,z+(hh-.514)*.5),.093,hh-.512,'Relief',8)
   m.cyl((X0-lane/2,y-.288,z+hh-.614),.147,.252,'Bath',8,.186)
  if abs(j-4)<=3:
   for k in [-1,1]:
    hh1=.927+1.273*t-abs(j-4)*.238
    lancet(m,X0+k*lane*.194,y-.236,z+hh-.003,lane*.36,hh1,'Sapphire','Relief',0,.044)
    rosette(m,X0+k*lane*.194,y-.32,z+hh+hh1-.231,.103,4)
  for dz in [h*.282,h*.542]:
   for k in (-1,1):
    m.path([(X0+k*lane*.441,y-.264,z+dz-.309),(X0+k*lane*.304,y-.279,z+dz-.08),(X0,y-.282,z+dz)],.042,'Bath',5)
 for dz in (0,h*.282,h*.542):m.box((x,y-.246,z+dz),(w+.241,.264,.171),'Relief')
 m.box((x,y-.172,z-.281),(w+1.738,.828,.359),'Hood mould')
