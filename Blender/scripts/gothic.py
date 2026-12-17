def spire(m,p,r,h,mat='Ashlar',n=8,top='Traceries',detail=1):
 x,y,z=p;v=V(p)
 def tier(lo,hi,a,b,c):m.rod(v+Z*(h*lo),v+Z*(h*hi),a*r,c,n,b*r,False,True,pi/n)
 tier(0,.065,1.04,1,mat);tier(.065,.51,.81,.78,mat);tier(.49,.54,1.03,1.03,top)
 tier(.54,.59,.99,.83,mat);tier(.59,.93,.82,.058,mat);tier(.92,1,.099,.032,top)
 if detail:
  for a in ring(min(8,n),pi/n):
   d=unit(a)*r
   m.rod(v+d*.8+Z*(h*.045),v+d*.8+Z*(h*.56),.12*r,top,5)
   m.rod(v+d*.94+Z*(h*.54),v+d*.94+Z*(h*.68),.13*r,top,5,.012)
   if detail>1:
    for u in [.64,.71,.78,.85,.92]:
     root=v+d*((.94-u)*2.5)+Z*(h*u)
     m.rod(root,root+d*.19+Z*(r*.29),.115*r,top,5,.063*r)
 m.cyl(v+Z*h*.948,r*.188,h*.024,top,6)
def lancet(m,x,y,z,w,h,mat='Window',edge='Carving',bars=1,r=.06,extra=0):
 # paired two-centre Gothic arcs, local outward normal -Y
 t=min(h*.37,.81*w);spring=z+h-t
 path=[(x-w*.5,y,z),(x-w*.5,y,spring)]
 for u in grid(0,1,5)[1:]:path.append((x+w*(.5-sqrt(1-.75*u*u)),y,spring+u*t))
 path.extend((2*x-p[0],p[1],p[2]) for p in reversed(path[:-1]))
 if mat:m.face(path[::-1],mat)
 if edge:m.path([(a,b-r*.55,c) for a,b,c in path],r,edge,6)
 if extra:
  for s in (-1,1):
   m.box((x+s*(w*.5+r),y-r*.45,z+(h-t)*.5),(r*1.53,r*2.43,h-t),'Ashlar')
   m.box((x+s*(w*.5+r),y-r*.75,spring),(r*2.81,r*3.9,r*1.53),edge)
  m.hoop((x,y-r,spring+t*.32),min(w*.145,t*.208),r*.43,edge,Y,12,5)
 for j in range(1,bars+1):
  u=j/(bars+1)
  m.box((x+(u-.5)*w,y-r*.68,z+(h-t)*.5),(r*1.27,r*1.46,h-t),edge)
 if bars:
  m.box((x,y-r*.8,z+h*.44),(w,1.44*r,r*1.16),edge)
  if extra:
   for i in range(bars+1):
    a=x-w/2+i*w/(bars+1)
    m.path([(a,y-r,spring),(a+w*.13/(bars+1),y-r,spring+w*.21),(a+w*.5/(bars+1),y-r,spring+w*.31),(a+w*.87/(bars+1),y-r,spring+w*.21),(a+w/(bars+1),y-r,spring)],r*.56,edge,5)
def quatre(m,x,y,z,r,t,mat,n=8):
 for j in range(4):
  a=j*pi/2
  m.path([(x+r*(cos(a)*.54+cos(b)*.4),y,z+r*(sin(a)*.54+sin(b)*.4)) for b in grid(a-2.38,a+2.38,n)],t,mat,5)
def pyramid(m,x,y,z,z2,w,d,wt,dt,mat):
 m.add([(x+a*i*.5,y+b*j*.5,k) for i,j,k in [(w,d,z),(wt,dt,z2)] for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]],cube,mat)
def mould(m,x,y,z,w,dep,mat='Ashlar'):
 for dh,wd,dd,h,c in [(-.17,.02,.56,.16,'Recess'),(-.035,.16,.83,.11,mat),(.047,.24,1,.055,'Carving'),(.142,.08,.89,.123,mat)]:
  m.box((x,y-dd*dep/2,z+dh),(w+wd,dd*dep,h),c)
def belfry(m,a,w,z,n,height,depth):
 m.reset(-unit(a+pi/2)*w*.5,a)
 for j in range(n):
  x=((j+.5)/n-.5)*w
  lancet(m,x,-.062,z,w/n*.73,height,'Inky','Ashlar',0,.072,1)
  for i in range(1,6):
   m.box((x,-.08,z+i*height*.119),(.69*w/n,.08,.054),'Rail')
  m.box((x+w/n*.5,-.16,z+height*.5),(.12,.23,height+.14),'Carving')

