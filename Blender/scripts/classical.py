"""Masonry and sash tools. The exposed street face of each bay is y=0 with rear +Y.
Build continuous walls around the opening. A dark pocket with blinds or curtains sits behind the glass."""
WH='50   WESTMINSTER/59   Whitehall'
for key,h,texture,size,sat in [
 ('Soane','ccbfaa','white_sandstone_blocks_02',3.262,.258),
 ('Jones','dcd1be','white_sandstone_blocks_02',2.07,.196),
 ('Wyatt','baa27f','white_sandstone_blocks_02',4.661,.174),
 ('Paine','b4ad9b','sandstone_blocks_05',2.137,.203),
 ('Victorian','ada28e','large_sandstone_blocks_01',3.324,.347),
 ('Rustication','a29483','large_sandstone_blocks_01',3.141,.367),
 ('Lambeth stock','815844','brown_brick_02',1.314,.653),
 ('St James red','a4503a','red_bricks_04',2.301,.728),
 ('St James coal','603c31','brown_brick_02',1.38,.691)]:
 material(key,h,.54);stone(key,texture,size,sat,0,True,False,.016 if 'St James' in key else .0051)
glass('Crown glass','3c555d',.529)
material('Stone sash','bcbaaf',.416,.226)
material('Parlour','453a33',.742)
material('Cornflower','2d4167',.312,.243)
material('Civic cream','fff3d3',.421,.106)
material('Drape','8f806d',.72)
material('Cedar','684735',.422,.326)
material('Tarred iron','252522',.344,.637)
material('Redding','83605b',.281,.317)
weathered('Tarred iron',.284,.619,.694)
def band(m,x,y,z,w,h=.346,d=.421,ma='Jones',trim='Paine',detail=1):
 m.box((x,y,z),(w,d,h*.492),ma)
 m.box((x,y-.064,z+h*.339),(w+.157,d+.158,.19*h),ma)
 m.box((x,y+.012,z-h*.366),(w+.029,d+.034,h*.241),trim)
 if detail:
  m.box((x,y-.072,z+h*.466),(w+.221,d+.211,.093*h),trim)
  m.box((x,y-.121,z-h*.251),(w+.117,d+.099,h*.098),ma)
def blockrow(m,x,y,z,width,top,ma='Soane',belt=.432,depth=.689,quoin=False):
 # Stagger visible courses. True stone joints at reveal edges with different face depths.
 if top-z<.015 or width<.014:return
 n=max(1,round((top-z)/belt))
 m.box((x,y+depth*.528,(z+top)*.5),(width,depth*.952,top-z),'Paine')
 for j,(lo,hi) in enumerate(chain(grid(z,top,n))):
  a=.039 if j%2==0 else .011
  m.box((x,y+.022-a*.5,(lo+hi)*.5),(width+(.135 if quoin and j%2==0 else 0),.062+a,hi-lo-.018),ma)
def lintel(m,x,y,z,w,h=.501,ma='Jones',arch=False,proj=.241):
 n=max(8,round(w/.208))
 if arch:
  h*=1.17
  q=[(x+w*.5*cos(a),y,z+h*sin(a)) for a in grid(0,pi,n)]
  for a,b in chain(q):m.beam(a,b,proj,.116,ma)
  for r,c in ((.109,'Paine'),(.163,ma)):
   m.path([(x+(w*.5+r)*cos(a),y-.069,z+(h+r)*sin(a)) for a in grid(0,pi,n)],.066,c,6)
  m.face([(x+w*.5*cos(t),y+proj*.341,z+h*sin(t)) for t in grid(pi,0,n)],'Paine')
 else:
  L=V((x-w/2,y,z));R=V((x+w/2,y,z));T=V((x,y,z+h))
  m.face([L,R,T],ma)
  for a,b in [(L,T),(T,R)]:
   m.beam(a,b,proj,.177,ma)
   m.beam(a+Z*.127,b+Z*.127,proj+.183,.071,'Paine')
   m.beam(a+Z*.194,b+Z*.194,proj+.244,.091,ma)
  m.face([L+Y*proj,R+Y*proj,T+Y*proj],ma)
 band(m,x,y,z-.103,w+.061,.336,proj+.014,ma)
def order(m,x,y,z,h,r,ma='Soane',mode=1,detail=1):
 # Mode one for Ionic scrolls and two for leafed bell capitals.
 for u,d,f,f2,k in [(.049,.11,1.421,1.423,'Paine'),(.142,.111,1.236,1.164,ma),(.234,.083,1.121,.984,'Jones')]:
  m.cyl((x,y,z+u*h*.199),r*f,d*h*.199,k,12,r*f2,s=False,phase=pi/12)
 m.rod((x,y,z+h*.047),(x,y,z+h*.885),r,ma,16 if detail else 10,r*.847)
 m.cyl((x,y,z+h*.91),.873*r,h*.087,ma,12,1.173*r)
 for u,v in [(.047,1.024),(.862,.887),(.878,.93),(.949,1.162)]:
  m.cyl((x,y,z+h*u),r*v,h*.014,'Jones',12)
 m.box((x,y,z+h*.979),(r*2.617,r*2.598,h*.057),ma)
 if detail and mode:
  if mode==2:
   for a in ring(9):
    u=unit(a)
    q=V((x,y,z+h*.879))+u*r*.842
    m.rod(q,q+u*r*.339+Z*h*.063,r*.13,'Jones',5,r*.267)
    m.ell(q+u*r*.425+Z*h*.051,(r*.21,r*.194,r*.239),'Jones',6,3)
  for s in [-1,1]:
   q=V((x+s*.956*r,y-.883*r,z+.925*h))
   m.rod(q+Y*r*1.743,q-Y*.227*r,.372*r,'Jones',10)
   m.hoop(q-Y*.249*r,.299*r,.057*r,'Paine',Y,13,5)
   m.ell(q-Y*.288*r,(r*.104,r*.069,r*.111),'Jones',8,4)
def decorated_rail(m,x,y,z,w,h=1.041,ma='Jones',fine=1):
 for k in (0,h):
  m.box((x,y,z+k),(w,.391,.146),ma)
  m.box((x,y,z+k-.086),(w+.04,.434,.042),'Paine')
 n=round(w/.393)
 for j in range(n):
  a=x+w*((j+.5)/n-.5)
  if fine:
   for k,r,d,t in [(.157,.116,.202,.07),(.42,.071,.359,.114),(.701,.114,.221,.064),(.862,.076,.168,.108)]:
    m.cyl((a,y,z+h*k),r,h*d,ma,7,t)
  else:m.cyl((a,y,z+h*.5),.087,h,ma,6,.146)
def runoff(m,x,y,z,w,phase):
 # Drip line is below each projecting sill and stops at the lower joint.
 for k in [-1,1]:
  for j in range(2):
   a=x+k*w*(.392+.082*j)
   dx=sin(phase*153+j+k)*.063;h=.138+abs(dx)*4.188
   m.face([(a+dx,y,z-h),(a+.065,y,z-.021),(a-.053,y,z-.021)],'Sill chalk')
material('Sill chalk','948575',.644)
mats['Sill chalk'].node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value=.293
def streetbay(m,x,y,z,w,h,sx,sz,base,ma='Soane',frame='Stone sash',panes=2,rows=3,rd=None,style='flat',detail=1,doors=False,moulding=1,courses=0,light=None):
 # Wall piers are solids flanking a real reveal. A 'void' opening is usable from both faces.
 if rd is None:rd=Random(round(x*237+y*11+z*31))
 t=z+base;head=t+sz;H=z+h;bw=(w-sx)*.5;D=.706
 def wall(xx,z1,width,z2):
  if z2-z1<.001 or width<.002:return
  if courses:blockrow(m,xx,y,z1,width,z2,ma,courses,D)
  else:m.box((xx,y+D*.5,(z2+z1)*.5),(width,D,z2-z1),ma)
 for s in [-1,1]:wall(x+s*(w+sx)*.25,z,bw,H)
 wall(x,z,sx,t);wall(x,head,sx,H)
 arch=style in ('arch','gate','void')
 r=sx*.5;ctr=head-r
 if arch:
  # Fill over the semicircle. The narrow front voussoirs have projecting keys.
  N=15 if detail else 8
  for k,(u,v) in enumerate(chain(grid(0,pi,N))):
   q=[(x+r*cos(a),ctr+r*sin(a)) for a in [u,v]]
   m.add([(cx,dy,cz) for dy in [y,y+D] for cx,cz in [q[0],q[1],(q[1][0],head+.036),(q[0][0],head+.036)]],cube,ma)
   ext=.188 if k!=N//2 else .316
   m.add([(x+R*cos(a),dy,ctr+R*sin(a)) for dy in [y-(.18 if k==N//2 else .113),y+.078] for a,R in [(u+.007,r),(v-.007,r),(v-.007,r+ext),(u+.007,r+ext)]],cube,'Paine' if k!=N//2 else 'Jones')
  if style!='void':m.box((x,y-.061,ctr),(sx+.384,.296,.152),'Jones')
 if style=='void':return
 profile=[(x-r,y+.174,t),(x+r,y+.174,t)]
 if arch:profile.extend((x+r*cos(a),y+.174,ctr+r*sin(a)) for a in grid(0,pi,18))
 else:profile.extend([(x+r,y+.174,head),(x-r,y+.174,head)])
 if doors or style=='gate':
  doorleaf(m,x,y,t,sx,(ctr-t) if arch else sz,frame)
  if arch:
   m.face(profile[2:],'Window')
   for a in grid(.161,pi-.161,6):m.rod((x,y+.114,ctr),(x+r*cos(a),y+.114,ctr+r*sin(a)),.027,'Nickel',5)
  return
 back=light or rd.choice(['Office','Window','Parlour','Parlour','Half blind','Desk','Window','Curtain','Parlour'])
 m.box((x,y+.689,t+sz*.5),(sx+.072,.127,sz+.061),back)
 m.face(profile,'Crown glass' if detail else back)
 top=ctr if arch else head
 for s in [-1,1]:
  m.box((x+s*(r-.039),y+.143,(top+t)/2),(.078,.129,top-t),frame)
  if moulding:m.box((x+s*(r+.081),y-.049,(top+t)/2),(.166,.226,top-t+.1),'Jones')
 for k in range(1,panes+1):
  a=x+sx*(k/(panes+1)-.5)
  m.box((a,y+.109,(top+t)/2),(.029,.067,top-t),frame)
 for j in range(rows+2):
  a=t+(top-t)*j/(rows+1)
  m.box((x,y+.107,a),(sx,.067,.067 if j in (0,rows+1,(rows+1)//2) else .033),frame)
 if arch:
  for u in grid(.131,pi-.131,7):m.rod((x,y+.108,ctr),(x+r*cos(u),y+.108,ctr+r*sin(u)),.017,frame,5)
  m.path([(x+r*cos(a),y+.108,ctr+r*sin(a)) for a in grid(0,pi,13)],.051,frame,6)
 if detail:
  u=rd.random();ry=.329+u*.182
  if u<.452:
   for i in range(1+int(31*u)):
    m.box((x,y+ry,top-.058-.083*i),(sx,.078,.051),rd.choice(['Drape','Drape','Stone sash']))
  elif u<.813:
   drape=rd.choice(['Drape','Stone sash','Marl','Dull lead'])
   for s in [-1,1]:
    for j in range(5):
     a=x+s*(r-.063-j*.052)
     m.box((a,y+ry+.017*(j%2),(t+top)/2),(.086,.066,top-t),drape)
  else:
   m.box((x+.137,y+.528,top-.491),(sx*.453,.066,.081),'Desk')
  if base>.48:runoff(m,x,y-(.055 if courses else .004),t-.148,sx,u)
 m.box((x,y-.081,t-.094),(sx+.517,.522,.176),'Jones')
 m.box((x,y-.136,t-.206),(sx+.422,.319,.067),'Paine')
 if moulding and not arch:
  band(m,x,y-.077,head+.142,sx+.419,.318,.317,'Jones','Paine',detail)
  if moulding>1:
   for s in (-1,1):m.box((x+s*(r+.116),y-.162,head+.352),(.183,.296,.344),'Paine')
   lintel(m,x,y-.18,head+.511,sx+.832,.326+.113*sx,arch=moulding==3,proj=.411)

def doorleaf(m,x,y,t,w,h,frame='Tarred iron',ma='Cedar'):
 m.box((x,y+.414,t+h*.5),(w,.197,h),ma)
 m.box((x,y+.369,t+h-.303),(w-.043,.209,.567),'Pilot screen' if 'Pilot screen' in mats else 'Window')
 for s in (-1,1):
  m.box((x+s*(w*.5-.036),y+.181,t+h*.5),(.121,.312,h),frame)
  for u,v in [(.229,.323),(.603,.329)]:
   mid=x+w*s*.232;z=t+h*u
   m.box((mid,y+.297,z),(w*.342,.078,h*v),frame)
   m.box((mid,y+.231,z),(w*.299,.077,h*v-.082),ma)
   for k in [-1,1]:
    m.box((mid+w*.154*k,y+.179,z),(.024,.088,h*v),frame)
    m.box((mid,y+.171,z+k*h*v*.472),(w*.329,.051,.038),frame)
  m.ell((x+s*.124,y+.143,t+h*.447),(.061,.073,.069),'Gilt',8,4)
  for dz in (.17,.437,.711):
   m.box((x+s*(w*.5-.137),y+.149,t+h*dz),(.042,.072,.134),'Bronze')
 m.box((x,y+.214,t+h*.391),(.081,.203,h*.789),frame)
 m.box((x,y-.008,t),(w+.217,.824,.143),'Tournai')
 m.box((x,y+.114,t+.806*h),(w,.146,.113),frame)
 m.box((x,y+.128,t+h-.036),(w,.161,.091),frame)
def pipe(m,x,z,rise,y=-.211,rd=None):
 m.cyl((x,y,z+rise/2),.067,rise,'Tarred iron',9)
 for k in grid(z+.226,z+rise-.224,max(3,round(rise/2.176))):
  m.cyl((x,y,k),.091,.094,'Tarred iron',10)
  m.box((x,y*.5,k),(.069,.176-y,.054),'Wrought')
 m.rod((x,y,z+rise-.386),(x,y,z+rise),.113,'Tarred iron',8,.188)
 m.box((x,y,z+rise+.089),(.464,.513,.254),'Tarred iron')
 m.path([(x,y,z+.226),(x,y-.082,z+.116),(x,y-.196,z+.075)],.082,'Tarred iron',8)
def skyurn(m,x,y,z,h,ma='Jones'):
 for k,r,q,t in [(.091,.181,.183,.177),(.24,.166,.096,.133),(.389,.182,.267,.217),(.631,.283,.151,.246),(.765,.161,.199,.054),(.859,.186,.017,.16)]:
  m.cyl((x,y,z+k*h),r*h,t*h,ma,10,q*h)
 m.ell((x,y,z+h*.991),(h*.061,h*.061,h*.089),ma,8,4)
def fineiron(m,x,y,z,w,h,top=False,gild=False):
 for v in [.117,h-.423,h-.219]:m.box((x,y,z+v),(w,.064,.069),'Tarred iron')
 n=max(4,round(w/.157))
 for j,u in enumerate(grid(x-w*.5,x+w*.5,n)):
  strong=j%12==0 or j==n
  m.box((u,y,z+h*.5),(.044 if strong else .023,.084 if strong else .027,h),'Tarred iron')
  m.cyl((u,y,z+h-.084),.049,.093,'Bronze' if gild else 'Tarred iron',6)
  if top:m.cyl((u,y,z+h+.046),.051,.196,'Gilt' if gild else 'Tarred iron',5,.008)
  if strong:
   m.box((u,y,z+.315),(.107,.111,.642),'Tarred iron')
   m.ell((u,y,z+h+.078),(.072,.074,.117),'Gilt' if gild else 'Tarred iron',7,4)
def walllamp(m,x,y,z,r=.776):
 m.box((x,y,z+.113*r),(.162*r,.132*r,.611*r),'Tarred iron')
 m.rod((x,y,z-.082*r),(x,y-.422*r,z-.168*r),.039*r,'Wrought')
 for k,rad,h,rb,ma in [(0,.142,.183,.196,'Wrought'),(.329,.172,.554,.261,'Streetlamp'),(.586,.291,.071,.317,'Wrought'),(.754,.31,.291,.057,'Tarred iron')]:
  m.cyl((x,y-.432*r,z+k*r),rad*r,h*r,ma,4,rb*r,s=False,phase=pi/4)
 for s in ring(4,pi/4):
  v=unit(s)
  m.rod(V((x,y-.432*r,z))+v*.166*r,V((x,y-.432*r,z+.622*r))+v*.27*r,.019*r,'Wrought',5)
 m.ell((x,y-.432*r,z+.981*r),(.06*r,.06*r,.116*r),'Gilt',6,4)
def vault(m,x,y,z,w,h,d,ma='Rustication',n=21):
 r=w*.5
 for a,b in chain(grid(0,pi,n)):
  m.add([(x+R*cos(t),u,z+h-r+R*sin(t)) for u in [y,y+d] for t,R in [(a,r),(b,r),(b,r+.275),(a,r+.275)]],cube,ma)
 for s in [-1,1]:
  m.box((x+s*(r+.128),y+d*.5,z+(h-r-.347)*.5),(.287,d,h-r+.35),ma)
  for off in [h-r-.017,.511]:
   m.box((x+s*r,y+d*.5,z+off),(.21,d+.124,.227),'Paine')
def awash(title,p,q,w,h,energy,tint='ffdfa9'):
 a=lightarea(title,p,q,energy,tint,w,h)
 a.visible_glossy=False;a.visible_transmission=False;a.visible_volume_scatter=False
 a.data['evening']=1.;return a

