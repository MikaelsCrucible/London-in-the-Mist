# Westminster Abbey. Profiles derived from Wes12 (north transept), Wes15 (aisle) and 1m surface transects.
for key,c in [('Bath','c7b18c'),('Repoint','dad0ba'),('Tournai','827569'),('Weather bed','9b866e'),('Recess dark','615444'),('Old oak','403832'),('Dull lead','52575a'),('Relief','cabc9c'),('Hood mould','97826a'),('Limestone grey','aba69a')]:
 material(key,c,.653 if 'lead' not in key else .39,.438 if 'lead' in key else 0)
for key,c in [('Sapphire','27384c'),('Garnet','49343b'),('Grey grisaille','485458'),('Cobalt lights','343e5b'),('Lavender','403e54')]:
 material(key,c,.173,.237)
CAL=['Bath','Repoint','Relief','Weather bed','Hood mould']
PG=['Sapphire','Sapphire','Cobalt lights','Lavender','Garnet','Grey grisaille']
def higharch(m,x,y,z,w,h,r=.091,ma='Relief',twice=1):
 spring=z+h-min(w*.764,h*.45)
 for sign in (-1,1):
  for j in range(twice):
   rr=w/2+j*r*1.716
   m.path([(x+sign*rr*(2*sqrt(1-.75*t*t)-1),y+j*r*.211,spring+(z+h+j*r*1.602-spring)*t) for t in seq(10)],r*(.68 if j else 1),ma if not j%2 else 'Hood mould',7)
def rosette(m,x,y,z,r,n=5,ma='Relief'):
 m.hoop((x,y,z),r,r*.072,ma,Y,24,5)
 for b in ring(n):
  c=(x+.617*r*cos(b),y-.033,z+.617*r*sin(b))
  m.path([(c[0]+.313*r*cos(v),c[1],c[2]+.313*r*sin(v)) for v in grid(b-2.37,b+2.37,8)],r*.057,ma,5)
 m.ell((x,y,z),(r*.18,r*.103,r*.18),ma,6,3)
def crockets(m,x,y,z,w,h,n=9):
 for k in (-1,1):
  for j in range(n):
   u=(j+.4)/n
   root=V((x+k*w*(1-u),y,z+u*h))
   m.rod(root,root+V((k*.161,0,.192)),.083,'Relief',5,.117)
   m.ell(root+V((k*.17,0,.242)),(.12,.118,.094),'Limestone grey',6,3)
 m.cyl((x,y,z+h+.16),.092,.69,'Hood mould',7,.064)
 m.ell((x,y,z+h+.541),(.127,.206,.221),'Relief',7,4)
def effigy(m,x,y,z,h=1,pose=0,ma='Relief'):
 # Low relief drapery, niche figure, plinth, hands and attribute. Standard height two metres.
 def p(a,b,c):return (x+h*a,y+h*b,z+h*c)
 m.cyl(p(0,0,.061),h*.328,h*.143,'Hood mould',7,.361*h)
 m.rod(p(0,0,.118),p(.021,0,1.384),.306*h,ma,9,.202*h)
 m.ell(p(0,0,1.34),(.26*h,.222*h,.321*h),ma,8,4)
 for k in range(7):
  a=pi*(k+.44)/7
  m.path([p(.31*cos(a),-.31*sin(a),.166),p(.212*cos(a+.09),-.249*sin(a+.117),.702),p(.144*cos(a+.36),-.22*sin(a+.47),1.251)],.028*h,'Bath',5)
 m.ell(p(.022,-.05,1.751),(.13*h,.143*h,.172*h),ma,9,6)
 m.ell(p(.017,0,1.839),(.147*h,.163*h,.149*h),'Repoint',9,4)
 m.ell(p(.031,-.197,1.738),(.023*h,.041*h,.043*h),ma,6,3)
 for s in (-1,1):
  e=p(.247*s,-.084,1.175);f=p(.097*s,-.263,1.292+(.187 if s==1 and pose%2 else -.087))
  m.rod(p(.172*s,.034,1.467),e,.097*h,ma,7,.117*h)
  m.rod(e,f,.099*h,ma,7,.062*h)
  m.ell(f,(.063*h,.057*h,.084*h),ma,6,4)
 if pose%3==0:m.box(p(0,-.231,1.116),(.266*h,.12*h,.427*h),'Bath',.186)
 elif pose%3==1:m.rod(p(.194,-.264,.177),p(.127,-.27,1.876),.025*h,'Relief',6)
 else:m.cyl(p(0,-.08,1.978),.17*h,.17*h,ma,7,.057*h)
def lancet_lead(m,x,y,z,w,h,lanes=2,arch=True):
 # Chamfered mullions, stained lights and saddle bars below tracery
 lancet(m,x,y,z,w,h,'Sapphire','Hood mould',0,.103,1)
 t=min(h*.37,w*.81)
 if arch:higharch(m,x,y-.093,z,w+.186,h+.136,.072,'Relief',2)
 for j in range(lanes):
  dx=x+((j+.5)/lanes-.5)*w
  sw=w/lanes;v=h-t*.72
  lancet(m,dx,y-.068,z+.041,sw-.11,v,PG[(j+int(z*11))%6],'Relief',0,.048)
  for k in range(1,9):
   m.box((dx,y-.107,z+(h-t)*k/9),(sw-.081,.03,.036),'Dull lead')
  for s in [-1,0,1]:m.box((dx+s*sw*.207,y-.102,z+(h-t)*.5),(.019,.029,h-t),'Dull lead')
  if j:
   u=dx-sw/2
   m.rod((u,y-.191,z),(u,y-.191,z+h-t+.143),.079,'Relief',8)
   m.cyl((u,y-.176,z+h-t+.014),.126,.166,'Hood mould',8,.178)
 if h>3:
  rosette(m,x,y-.218,z+h-t*.524,min(t*.32,w*.189),4)
 m.box((x,y-.138,z), (w+.385,.408,.141),'Hood mould')
def abbey_bay(m,pt,a,i):
 # Nine bays west of the north crossing. The main aisle is narrower on the north.
 lo=12.861 if i>0 else 17.67
 step=5.878;A=a+(pi if i>0 else 0)
 seed=random.Random(7553)
 m.reset(pt(40.018,0),a)
 m.box((0,i*(lo-.827),10.29),(54.65,1.942,21.3),'Bath')
 m.box((0,i*((lo+7.64)*.5),20.637),(54.5,lo-7.22,.873),'Roof lead')
 for j in range(9):
  x=15.764+j*step
  m.reset(pt(x,i*lo),A)
  for h in (1.18,3.061,11.55,15.711,20.913):
   mould(m,0,-.114,h,step-.16,.379,'Limestone grey')
  lancet_lead(m,0,-.267,3.37,4.317,7.93,2)
  lancet_lead(m,0,-.26,12.028,4.371,7.806,2)
  for k in (-1,1):
   rosette(m,1.037*k,-.451,14.232,.922,4,'Relief')
  m.box((0,-.449,15.816),(4.6,.53,.149),'Limestone grey')
  # Slight shifts in replacement block colour around the knees of the buttresses
  for u in range(23):
   side0=seed.choice([-1,1])
   m.box((side0*seed.uniform(2.332,2.729),-.143,seed.uniform(1.32,20.567)),(.323,.052,seed.uniform(.169,.427)),seed.choice(CAL))
  m.reset(pt(x,i*8.14),A)
  lancet_lead(m,0,-.215,21.693,4.044,10.217,2)
  mould(m,0,-.046,32.075,step,.612)
  for v in range(4):
   m.box(((v-1.5)*step/4,-.139,32.901),(.772,.58,1.231),'Repoint')
   m.box(((v-1.5)*step/4,-.14,33.462),(.856,.664,.234),'Bath')
  m.reset(pt(x-step*.5,0),a)
  m.box((0,i*(lo+.47),10.74),(1.286,2.047,21.77),'Repoint')
  m.box((0,i*8.12,24.02),(.939,2.18,17.44),'Bath')
  for z in [2.77,9.34,12.91,15.32,19.891,21.46]:
   m.box((0,i*(lo+.592),z),(1.54,2.202,.372),'Hood mould')
   m.box((0,i*(lo+.592),z+.224),(1.392,2.351,.108),'Limestone grey')
  for z in [18.379,22.392]:
   m.beam((0,i*(lo+.667),z),(0,i*8.411,z+6.617),.964,.907,'Repoint')
   path=[(0,i*(lo+.318-(lo-8.207)*u*u),z-3.124+9.664*u) for u in seq(8)]
   m.path(path,.287,'Bath')
  spire(m,(0,i*(lo+.329),20.873),.941,7.719,'Bath',8,'Relief',1)
  spire(m,(0,i*8.489,31.91),.595,4.417,'Bath',8,'Relief',1)
  m.reset(pt(x-step*.5,i*(lo+1.61)),A)
  for z in [18.58,23.12]:
   lancet(m,0,-.072,z,1.037,2.621,'Recess dark','Repoint',0,.118)
   effigy(m,0,-.19,z+.062,.929,j)
   m.path([(-.689,-.233,z+1.911),(0,-.372,z+3.691),(.689,-.233,z+1.911)],.124,'Relief')
   rosette(m,0,-.245,z+2.785,.291,4,'Bath')
  if j%2==0:
   m.rod((.67,-.268,0),(.67,-.268,19.22),.074,'Dull lead',8)
   for z in range(1,19,3):m.cyl((.67,-.268,z),.112,.122,'Limestone grey',8)
def chapterfront(m,pt,a,i):
 A=a+(pi if i>0 else 0)
 m.reset(pt(83.27,i*(35.09 if i>0 else 34.86)),A)
 se=random.Random(70044)
 # Stone shell with a complete gable and deep narthex returns.
 m.box((0,1.39,10.273),(27.721,3.014,21.551),'Bath')
 m.box((0,1.281,26.797),(15.49,3.917,12.791),'Limestone grey')
 m.add([(x,y,z) for y in (-.651,2.114) for x,z in [(-8.258,32.916),(8.258,32.916),(0,40.866)]],
       [(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],'Repoint')
 m.path([(-8.12,-.742,33.136),(0,-.742,40.871),(8.12,-.742,33.136)],.236,'Dull lead',8)
 for j in range(3):
  for k in range(3-j):
   x=(k-1+j*.5)*3.176;z=34.76+1.656*j
   rosette(m,x,-.727,z,1.052,4,'Hood mould')
   m.hoop((x,-.756,z),1.173,.071,'Relief',Y)
 crockets(m,0,-.756,33.31,8.132,7.637,16)
 for z in [11.28,17.106,20.673,32.89,33.293]:
  wd=15.178 if z>24 else 27.61
  mould(m,0,-.533 if z>20 else -.201,z,wd,.89,'Repoint')
  for x in grid(-wd*.475,wd*.475,round(wd/.448)):m.box((x,-.935 if z>20 else -.71,z-.256),(.212,.157,.288),'Relief')
 # A continuous blind arcade directly below the rose.
 for j in range(16):
  x=(j-7.5)*1.672
  lancet(m,x,-.312,17.402,1.487,2.886,'Weather bed','Repoint',0,.081,1)
  higharch(m,x,-.512,17.422,1.643,2.938,.082,'Bath',2)
  rosette(m,x,-.503,19.547,.233,4)
  m.cyl((x-.834,-.553,18.351),.088,2.029,'Repoint',8)
  m.cyl((x-.834,-.553,19.211),.095,.285,'Relief',8,.162)
 for x in (-9.53,-2.806,2.806,9.53):
  w=5.05 if abs(x)<5 else 4.662
  lancet_lead(m,x,-.366,10.66,w,6.306,2)
  higharch(m,x,-.624,10.162,w+.344,6.97,.111,'Relief',3)
 # Triple portals, oak leaves, recessed archivolts, trumeau and reliefs.
 for x in [-9.225,0,9.225]:
  center=x==0
  w=7.166 if center else 4.236;h=10.866 if center else 8.336;door=4.312 if center else 3.792
  lancet(m,x,-.39,.023,w,h,'Hood mould','Bath',0,.133)
  for j in range(8):
   y=-.447-.19*j
   w0=w+.301*j;h0=h+.166*j
   ma=['Tournai','Bath','Limestone grey','Hood mould','Repoint','Relief','Weather bed','Repoint'][j]
   lancet(m,x,y,0,w0,h0,None,ma,0,.124 if j%2 else .104)
   for s in [-1,1]:
    xx=x+s*w0*.5
    spring=h0-min(.81*w0,.37*h0)
    m.cyl((xx,y,spring/2),.146,spring,'Dull lead' if j%3==1 else ma,10)
    for z,r,t in [(.411,.221,.664),(.833,.177,.179),(spring-.289,.178,.242),(spring-.126,.246,.173)]:m.cyl((xx,y,z),r,t,ma,9)
    if not j%2:
     for z in [1.035,spring-.499]:m.hoop((xx,y,z),.153,.04,'Relief',Z,12)
  for k in (-1,1):
   p=x+k*w*.184
   m.box((p,-.544,door/2),(w*.365,.237,door),'Old oak')
   for j in range(9):
    u=p+(j-4)*w*.03983
    m.box((u,-.679,door*.51),(w*.037,.038,door*.939),'Old oak' if j%3 else 'Walnut')
    for z in [.512,1.455,2.263,3.412]:
     m.ell((u,-.723,z),(.031,.028,.032),'Bronze',5,3)
   for z in [.231,1.829,door-.219]:m.box((p,-.709,z),(w*.354,.053,.089),'Bronze')
   m.box((x+.14*k,-.744,1.285),(.071,.091,.534),'Bell metal' if 'Bell metal' in mats else 'Gold')
  for z in (.22,door,door+.194,door+.48):
   if z<1:continue
   mould(m,x,-.43,z,w-.342,.624,'Relief')
  if center:
   m.cyl((x,-.768,door*.53),.236,door*1.06,'Relief',8)
   effigy(m,x,-1.033,1.06,1.435,1)
   for j in range(2):
    for k in range(13-j*2):
     xx=x+(k-(6-j))*.455
     z=door+.495+j*1.189
     lancet(m,xx,-.514,z,.437,1.213,'Tournai','Relief',0,.033)
     effigy(m,xx,-.59,z+.02,.462,j+k,'Bath')
   m.hoop((0,-.56,8.43),1.14,.104,'Relief',Y)
   effigy(m,0,-.722,7.439,1.06,1)
   for s in [-1,1]:effigy(m,1.481*s,-.673,7.063,.752,3)
  else:
   rosette(m,x,-.552,6.298,1.076,5,'Bath')
  # Stone over the arch forms a peaked hood instead of a free-standing outline.
  w1=w*.5+1.314;base=7.847 if center else 6.246;top=16.012 if center else 11.225
  tri=[(x-w1,-1.645,base),(x+w1,-1.645,base),(x,-1.645,top)]
  # tapered front fills each spandrel above the curve
  spring=(h+1.162)*.63
  for s in (-1,1):
   pts=[]
   for u in seq(14):
    j=s*(w*.5+1.09)*(2*sqrt(1-.75*u*u)-1)
    zz=spring+(h+1.172-spring)*u
    pts.extend([(x+j,-1.69,zz),(x+j,-1.69,base+(top-base)*(1-abs(j)/w1))])
   m.add(pts,[(k,k+2,k+3,k+1) if s<0 else (k,k+1,k+3,k+2) for k in range(0,len(pts)-2,2)],'Repoint')
   m.beam((x+s*w1,-1.142,base),(x,-1.142,top),1.332,.321,'Dull lead')
  m.path(tri[:1]+tri[2:]+tri[1:2],.134,'Hood mould',8)
  crockets(m,x,-1.75,base,w1,top-base,13 if center else 9)
  rosette(m,x,-1.793,top-(2.031 if center else 1.161),.818 if center else .412,4,'Hood mould')
  m.hoop((x,-1.769,top-(2.031 if center else 1.161)),.93 if center else .483,.052,'Relief',Y)
 # Profiled buttresses, patches of dressed stone and niches in the transept turrets.
 for col0,xx in enumerate((-13.137,-6.275,6.275,13.137)):
  inner=abs(xx)<8;z1=32.681 if inner else 29.761;w=1.748 if inner else 1.836
  m.box((xx,-.765,z1*.5),(w,2.452,z1),'Bath')
  for j in range(101):
   u=se.randrange(3);v=se.randrange(int(z1/.428))
   m.box((xx+(u-1)*w/3,-1.997,v*.428+.214),(w/3-.02,.021,.418),se.choice(CAL))
  for z in [1.12,5.73,11.39,16.86,20.57,24.911,29.49,z1]:
   mould(m,xx,-1.853,z,w,.451,'Repoint')
  for idx,z in enumerate([11.73,21.061,25.135]):
   lancet(m,xx,-2.044,z,1.13,3.419,'Tournai','Repoint',0,.099,1)
   higharch(m,xx,-2.27,z,1.272,3.671,.083,'Relief',2)
   effigy(m,xx,-2.216,z+.086,1.241,col0+idx)
   m.path([(xx-.81,-2.28,z+2.899),(xx,-2.45,z+4.973),(xx+.81,-2.28,z+2.899)],.098,'Relief')
   rosette(m,xx,-2.397,z+3.869,.284,4)
  for k in [-1,1]:
   m.rod((xx+k*.776,-2.023,.21),(xx+k*.776,-2.023,5.522),.112,'Tournai',7)
   lancet(m,xx+k*.412,-2.032,2.956,.766,2.636,'Bath','Repoint',0,.09)
  m.cyl((xx,-.673,z1+1.94),1.123,5.141,'Repoint',8,s=False,phase=pi/8)
  for z in [-.37,2.6,4.101]:m.cyl((xx,-.673,z1+z),1.244,.311,'Hood mould',8,s=False,phase=pi/8)
  m.cyl((xx,-.673,z1+7.135),1.22,6.21,'Dull lead',8,.036,s=False,phase=pi/8)
  for t in ring(8,pi/8):
   v=V((xx,-.673,z1+4.232))+unit(t)*1.145
   m.rod(v,V((xx,-.673,z1+10.231)),.05,'Hood mould',6,.028)
   if inner:spire(m,v-Z*.89,.248,2.631,'Relief',6,'Repoint',0)
  for k in [-1,1]:m.rod((xx+.812*k,-1.786,5.73),(xx+.812*k,-1.786,z1+.034),.092,'Hood mould',7)
  if inner:
   ds=1 if xx>0 else -1
   for high in [22.265,28.423]:
    m.beam((xx,-.99,high+2.398),(xx+ds*6.44,-.88,high-.368),1.375,1.181,'Limestone grey')
    for j in range(6):
     xx1=xx+ds*(.751+.876*j)
     lancet(m,xx1,-1.631,high+1.831-.37*j,.684,.873,'Bath','Relief',0,.064)
 # Leaded rosette with sixteen elongated lights, outer quatrefoils and dark central bullseye.
 z=26.879
 m.rod((0,-.731,z),(0,-.952,z),5.848,'Sapphire',80)
 for r,y,t,m0 in [(5.984,-.972,.289,'Hood mould'),(5.78,-1.067,.121,'Relief'),(5.561,-1.114,.122,'Bath'),(2.132,-1.162,.191,'Relief'),(.783,-1.122,.122,'Relief')]:
  m.hoop((0,y,z),r,t,m0,Y,64,8)
 for j,t in enumerate(ring(16,pi/16)):
  v=V((cos(t),0,sin(t)));d=V((-sin(t),0,cos(t)));o=V((0,-1.101,z))
  m.rod(o+v*1.954,o+v*5.635,.077,'Bath',7)
  pp=[o+v*(3.413+1.294*cos(k))+d*.55*sin(k)*(1+.34*cos(k)) for k in ring(24)]
  m.face(pp,PG[(j+1)%4]);m.path(pp+[pp[0]],.091,'Relief',6)
  for k in [-.338,0,.338]:
   m.rod(o+v*2.46+d*k*.737,o+v*4.35+d*k,.022,'Dull lead',5)
   m.rod(o+v*(3.48+k)-d*.511,o+v*(3.48+k)+d*.511,.022,'Dull lead',5)
  pos=o+v*4.982+d*.893
  m.rod(pos,pos+Y*.051,.571,PG[(j+1)%6],18)
  m.hoop(pos,.616,.091,'Bath',Y,24)
 for j,t in enumerate(ring(8)):
  pos=V((1.378*cos(t),-1.166,z+1.378*sin(t)))
  m.hoop(pos,.52,.074,'Relief',Y,16)
  m.rod(pos,pos+Y*.048,.47,PG[(j+2)%6],20)
 rosette(m,0,-1.162,z,.717,6,'Repoint')
 for xx in (-4.981,4.981):
  for zz in (22.148,31.683):rosette(m,xx,-.821,zz,.753,5,'Hood mould')
 for j in (-1,1):
  m.box((j*10.06,.121,20.296),(6.886,1.396,.586),'Dull lead')
 m.box((0,1.273,-.236),(28.277,7.483,.579),'Stone')
def margaret(g):
 # The parish church has its own orientation. Its roof ridge is 19–20m AOD, west tower near 37m.
 p=V((-376.13,-454.164,5.12));a=.03881
 def pt(x,y,z=0):return local(p,a,x,y,z)
 m=Mesh()
 shape0=buildings[54486345][1].simplify(.055)
 m.prism(shape0,3.68,13.338,'Portland','Dull lead')
 m.reset(p,a)
 m.box((0,0,9.901),(41.231,8.393,8.103),'Repoint')
 pyramid(m,0,0,13.243,14.729,41.513,8.871,41.433,.312,'Roof lead')
 m.box((0,0,14.771),(41.561,.283,.144),'Dull lead')
 for x in grid(-20.57,20.57,31):
  for s in [-1,1]:
   m.rod((x,0,14.806),(x,4.244*s,13.253),.043,'Steel',5)
 for s in (-1,1):
  m.reset(pt(.022,s*10.673),a+(pi if s>0 else 0))
  for h in [.41,1.121,7.92,8.382]:mould(m,0,-.021,h,41.202,.436,'Portland')
  m.box((0,-.111,8.451),(41.26,.496,.806),'Portland')
  for x in grid(-20.511,20.506,39):
   m.box((x,-.11,9.123),(.546,.493,.826),'Repoint')
   m.box((x,-.109,9.478),(.651,.62,.175),'Relief')
  for j in range(8):
   x=(j-3.5)*5.122
   if not (s==1 and j==7 or s==-1 and j==6):
    lancet_lead(m,x,-.185,1.403,3.552,6.291,3)
   m.box((x+2.54,-.442,3.84),(.633,1.068,7.871),'Repoint')
   pyramid(m,x+2.54,-.361,7.191,8.241,.802,1.227,.653,.22,'Limestone grey')
   for z in [.617,2.716,6.835]:mould(m,x+2.544,-.644,z,.628,.322,'Portland')
   # High clerestory behind the aisle roof and small drain heads in the parapet
   lancet_lead(m,x,6.171,9.081,3.579,3.683,3)
   m.box((x+2.56,6.13,11.134),(.552,.692,4.298),'Portland')
   m.box((x,6.184,13.539),(5.158,.762,.711),'Portland')
   m.box((x,6.171,13.959),(5.147,.841,.167),'Limestone grey')
   if j%2==0:
    m.cyl((x+2.067,-.436,3.959),.078,7.886,'Dull lead',7)
    m.box((x+2.071,-.46,7.83),(.376,.441,.448),'Dull lead')
 for s in (-1,1):
  m.reset(pt(20.599*s,0),a+s*pi/2)
  m.box((0,.137,10.526),(8.522,.691,7.524),'Portland')
  for x in [-7.383,7.383]:
   lancet_lead(m,x,-.284,1.586,3.612,6.071,3)
  m.box((0,-1.526,6.128),(8.255,3.197,12.389 if s>0 else 3.936),'Portland')
  if s<0 and stage>=11:
   for d in [-1,1]:
    m.reset(pt(-22.859,d*4.382),a+(pi if d>0 else 0))
    for z in [.725,1.34,5.79,8.31,12.34]:mould(m,0,-.194,z,4.021,.572,'Repoint')
    for z,h in [(1.523,4.816),(8.783,3.173)]:
     lancet_lead(m,0,-.213,z,1.979,h,2)
    m.box((0,.346,10.402),(3.926,1.113,4.177),'Portland')
    for dx in [-1.701,1.694]:
     m.box((dx,-.203,6.241),(.49,.66,12.647),'Repoint')
     for z in [.56,5.768,8.131,12.481]:m.box((dx,-.221,z),(.68,.835,.231),'Limestone grey')
   m.reset(pt(-21.804,0),a-pi/2)
   m.box((0,-1.485,9.993),(8.473,3.192,4.98),'Portland')
   m.box((0,-2.438,12.733),(8.842,1.372,.683),'Relief')
   for dx in grid(-4.083,4.116,8):m.box((dx,-2.693,13.324),(.547,.893,.761),'Repoint')
   for dx in (-3.376,3.376):lancet_lead(m,dx,-3.326,1.405,1.137,3.88,1,False)
  if s>0:lancet_lead(m,0,-3.262,2.111,6.979,9.623,6)
  else:
   lancet_lead(m,0,-3.277 if stage>=11 else -.424,8.077,5.872,4.457,4)
   for j in range(4):lancet(m,0,(-3.668 if stage>=11 else -3.458)+j*.132,0,4.575-j*.227,6.883-j*.264,'Old oak' if j==3 else None,'Relief',0,.156)
   m.box((0,-3.106,3.823),(.301,.523,7.606),'Repoint')
   for z in [.394,3.77,7.819]:mould(m,0,-2.977,z,8.261,.65,'Repoint')
  for xx in [-4.138,4.138]:
   m.box((xx,-1.73,6.28),(.759,3.891,12.571),'Repoint')
   spire(m,(xx,-3.27,11.68),.523,3.421,'Relief',8,'Limestone grey',1)
 if stage>=11:
  # South-east aisle extension, perimeter masonry and two buttressed returns.
  for xx,yy,aa,w in [(12.401,-16.124,0,8.423),(18.392,-12.558,pi/2,4.31),(8.222,-13.322,-pi/2,5.637)]:
   m.reset(pt(xx,yy),a+aa)
   for h in [.486,1.382,7.091,8.221]:mould(m,0,-.153,h,w+.21,.424,'Portland')
   for x in (-w*.447,w*.447):
    m.box((x,-.164,4.041),(.54,.686,8.32),'Repoint')
    pyramid(m,x,-.164,8.042,8.817,.663,.921,.409,.318,'Relief')
   for x in ([-1.819,1.783] if w>6 else [0]):lancet_lead(m,x,-.191,1.614,2.478,5.126,2)
   for x in grid(-w*.39,w*.39,int(w/1.101)):
    m.box((x,-.121,8.672),(.539,.572,.876),'Repoint')
    m.box((x,-.134,9.133),(.636,.621,.151),'Relief')
 else:
  for z in [1.74,6.97]:m.reset(p,a);m.box((15.327,-14.23,z),(8.684,1.7,.254),'Portland')
 m.finish('St Margaret’s • eight-bay nave and clerestory',g)
 # Tower surveyed independently, four faces. North clock restored 2020, three remaining sundials.
 t=V((-395.875,-440.561,5.12));a=.0786;m=Mesh()
 m.box((0,0,15.448),(8.305,8.304,31.442),'Portland')
 for x in (-3.822,3.822):
  for y in (-3.821,3.821):
   m.cyl((x,y,15.467),.748,30.851,'Repoint',8,.582,s=False,phase=pi/8)
   for z in (1.03,5.47,10.79,19.78,29.69,31.48):m.cyl((x,y,z),.871,.421,'Limestone grey',8,.823,s=False,phase=pi/8)
   spire(m,(x,y,31.154),.568,3.814,'Repoint',8,'Hood mould',1)
 for z in [.46,1.57,6.58,12.69,19.374,20.64,29.22,30.93]:
  for off,wd,h,mat in [(-.23,8.56,.154,'Tournai'),(0,8.786,.322,'Repoint'),(.22,8.941,.116,'Relief')]:
   m.box((0,0,z+off),(wd,wd,h),mat)
 for k,b in enumerate(ring(4)):
  m.reset((0,0,0),b)
  for xx in (-3.772,-3.197,3.197,3.772):
   m.cyl((xx,-4.228,15.553),.129,30.713,'Repoint',8)
  for z in [2.61,8.136]:lancet_lead(m,0,-4.229,z,2.62,3.717,2)
  for x in [-1.267,1.267]:
   lancet(m,x,-4.273,21.344,2.307,7.248,'Inky','Repoint',2,.114,1)
   higharch(m,x,-4.461,21.344,2.441,7.404,.102,'Repoint',2)
   for j in range(16):m.box((x,-4.329,21.561+.333*j),(2.089,.104,.146),'Dull lead')
  for x in grid(-3.381,3.381,8):
   rosette(m,x,-4.258,30.094,.358,4,'Hood mould')
   m.box((x,-4.131,31.632),(.509,.624,1.221),'Repoint')
   m.box((x,-4.142,32.272),(.628,.803,.139),'Relief')
  z=16.12
  m.rod((0,-4.203,z),(0,-4.46,z),2.009,'Blue steel',48)
  for r in [1.949,1.417]:m.hoop((0,-4.486,z),r,.062,'Gilt',Y,48,6)
  for t0 in ring(12 if k==2 else 24):
   v=V((sin(t0),0,cos(t0)));q=V((0,-4.523,z))
   m.rod(q+v*(1.526 if k==2 else .347),q+v*1.822,.057 if k==2 else .021,'Gold',5)
  if k==2:
   for theta,r in ((4.633/12*tau,1.096),(38/60*tau,1.83)):
    m.rod((0,-4.55,z),(sin(theta)*r,-4.553,z+cos(theta)*r),.084,'Gilt',7,.042)
   m.ell((0,-4.586,z),(.146,.113,.146),'Gold',8,4)
  else:
   m.rod((0,-4.529,z),(.203,-5.163,z+.521),.061,'Gold',6,.037)
   m.rod((.203,-5.163,z+.521),(.251,-4.511,z+.932),.034,'Gold',6)
 m.finish('St Margaret’s • clock and three sundials',g,t,a)
