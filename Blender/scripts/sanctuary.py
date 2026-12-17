"""The Sanctuary, Westminster. Gate aligned to Dean's Yard. Heights are fitted to the composite surface model."""
def sanctuary():
 group=GW+'/56   Westminster Abbey/56d   Broad Sanctuary'
 m=Mesh();p=V((-500,-503,5.12));a=-.0664;rd=Random(160296)
 def pt(x,y,z=0):return local(p,a,x,y,z)
 def cut(l,b,r,t):return Polygon([pt(x,y)[:2] for x,y in [(l,b),(r,b),(r,t),(l,t)]])
 # King's lodging and the Jerusalem Chamber
 g=buildings[364238694][1]
 m.prism(g,2.161,12.156,'Limestone grey','Dull lead')
 m.prism(g.buffer(.133,join_style=2),11.901,12.273,'Weather bed')
 m.prism(g,12.25,12.591,'Relief','Roof lead')
 m.reset(p,a);pyramid(m,-2.571,-26.883,7.23,8.501,10.284,38.731,.235,33.141,'Dull lead')
 pyramid(m,4.19,-46.052,7.21,9.042,18.522,7.322,16.543,.491,'Slate')
 m.reset(pt(-4.851,-5.339),a+pi)
 lancet_lead(m,0,-.154,2.327,3.934,4.391,4)
 for j in [-1,1]:
  m.box((j*2.652,-.021,3.62),(.626,.744,7.831),'Limestone grey')
  for z in [.826,2.376,5.91,7.412]:m.box((j*2.652,-.04,z),(.817,.851,.195),'Relief')
  sash(m,j*1.081,-.09,1.178,1.068,.819,'Old oak','Hood mould',2,0)
 for x in grid(-2.852,2.968,6):m.box((x,-.032,7.781),(.593,.474,.678),'Weather bed')
 for x,s in [(-7.78,-1),(2.977,1)]:
  m.reset(pt(x,-27.004),a+pi*.5*s)
  for j,y in enumerate(grid(-17.353,15.993,8)):
   lancet_lead(m,y*s,-.169,3.37,2.022,3.251,2,False)
   if s==1 or y<-10:sash(m,y*s,-.102,1.529,1.243,1.278,'Sapphire','Relief',2,1)
   m.box((y*s-1.516,-.132,5.407),(.397,.417,3.943),'Weather bed')
   for v in [-.924,.338,1.639]:
    m.box((y*s+v,-.084,7.771),(.754,.459,.688),'Limestone grey')
 m.reset(pt(0,-50.465),a)
 for x in grid(-6.584,7.618,5):
  for z in (1.558,4.977):sash(m,x,-.134,z,1.317,1.989,'Half blind','Relief',1,2)
 m.finish('Jerusalem Chamber • College Hall',group)
 m=Mesh();g=buildings[1149973675][1]
 # Leave depth for the shop's lit display. The fascia is the contemporary layer.
 m.prism(g-cut(-17,-23.717,-14.218,-11.235),2.941,8.176,'Limestone grey','Slate')
 m.prism(g.buffer(.114,join_style=2),8.125,8.412,'Weather bed','Roof lead')
 m.prism(g,8.411,8.672,'Repoint','Dull lead')
 m.reset(pt(-12.501,-6.689),a+pi)
 lancet_lead(m,0,-.177,.868,3.29,2.24,4,False)
 for x in (-2.116,2.107):
  m.box((x,0,1.641),(.525,.914,3.619),'Weather bed')
  m.box((x,-.054,3.316),(.683,1.042,.216),'Repoint')
 for x in grid(-2.172,2.181,4):m.box((x,0,3.779),(.693,.369,.534),'Repoint')
 shop(m,pt(-15.491,-17.499,.025),a-pi/2,12.108,3.237,'WESTMINSTER ABBEY SHOP','Marine','Vellum','Mullion',1.17,.461,gd=group)
 for y in [-9.11,-30.012]:
  m.reset(pt(-15.192,y),a-pi/2)
  lancet_lead(m,0,-.107,.717,2.915,2.263,3,False)
 m.finish('No. 21 • Abbey Shop and fanlights',group)
 # Scott. Suppress the lower shell only inside the carriageway.
 m=Mesh();g=buildings[1149973677][1];c=-44.559
 m.prism(g-cut(c-2.552,-40,c+2.552,-22),1.84,10.712,'Bath')
 m.prism(g,10.709,20.374,'Bath','Dull lead')
 m.prism(g.buffer(.16,join_style=2),20.324,20.676,'Repoint','Roof lead')
 m.prism(g.intersection(cut(c-5.716,-39.516,c+5.712,-21.288)),20.65,23.963,'Bath','Roof lead')
 floorpatch(m,cut(c-2.652,-39.612,c+2.652,-23.427),4.828,5.182,'Granite')
 m.reset(p,a)
 for x,w,ey in [(-61.319,25.671,19.882),(-28.395,26.128,19.274)]:
  pyramid(m,x,-30.331,15.495,ey,w,12.171,w-3.021,1.78,'Slate')
  for dx in grid(-11.09,10.031,4):
   m.box((x+dx,-30.684,18.273),(.973,1.92,4.214),'Weather bed')
   m.box((x+dx,-30.684,20.4),(1.185,2.126,.317),'Relief')
   for k in [-.59,0,.586]:
    m.cyl((x+dx,-30.684+k,20.894),.173,.782,'Brick',8,.164)
    m.cyl((x+dx,-30.684+k,21.21),.209,.108,'Brick',8)
 # Quarter-elliptical ribs, recessed soffit and open gate leaves
 m.reset(pt(c,-23.881),a+pi)
 def archline(y):
  return [(2.551*cos(t),y,3.174+1.984*sin(t)) for t in grid(0,pi,24)]
 path=archline(0)
 for u,v in chain(path):
  x,y,z=u;d,e,f=v
  m.add([(xx,w,zz) for w in (-.098,15.491) for xx,zz in [(x,z),(d,f),(d,5.712),(x,5.712)]],cube,'Tournai')
 for y in [-.293,2.531,6.262,9.623,13.032,15.697]:
  m.path(archline(y),.216,'Hood mould' if y>0 else 'Repoint')
  for s in (-1,1):
   m.cyl((2.513*s,y,1.474),.21,3.514,'Relief',10)
   m.cyl((2.513*s,y,3.014),.278,.312,'Repoint',10)
   m.cyl((2.513*s,y,.33),.317,.686,'Limestone grey',10)
 for s in (-1,1):
  for y in grid(.249,2.947,17):m.cyl((2.221*s,y,1.772),.033,3.37,'Black bronze')
  for z in [.41,1.069,2.937,3.23]:m.box((2.221*s,1.606,z),(.092,2.68,.091),'Black bronze')
 for h in [7.271,11.544,15.629]:
  for j in (-1,1):lancet_lead(m,j*1.241,-.334,h-1.442,2.044,3.102,3,False)
  m.box((0,-.212,h-1.683),(8.13,.596,.218),'Relief')
 for s in (-1,1):
  x=s*4.057
  m.cyl((x,-.591,10.928),1.701,22.68,'Bath',8,s=False,phase=pi/8)
  for z,r,h in [(.487,1.921,1.031),(1.102,1.842,.173),(4.111,1.831,.262),(8.284,1.803,.212),(12.182,1.792,.198),(16.136,1.797,.239),(19.038,1.86,.32),(20.361,1.904,.231),(21.237,1.976,.218),(22.097,1.995,.36)]:
   m.cyl((x,-.591,z),r,h,'Hood mould' if z<1 else 'Relief',8,s=False,phase=pi/8)
  for b in ring(8):
   m.box((x+1.59*cos(b),-.591+1.59*sin(b),22.642),(.513,.941,.963),'Relief',b)
  for h in [5.291,9.792,17.661]:
   m.cyl((x,-.591,h),1.822,.565,'Tournai',8,s=False,phase=pi/8)
   m.cyl((x,-.591,h+.309),1.864,.113,'Relief',8,s=False,phase=pi/8)
   for b in ring(8):
    m.reset(pt(c,-23.881),a+pi)
    pts=[(x+1.729*cos(b+u*.233),-.591+1.729*sin(b+u*.233),h+.222*v) for u,v in [(-1,1),(-.751,-.17),(0,-1),(.751,-.17),(1,1)]]
    m.path(pts,.051,'Repoint',5)
  effigy(m,x,-2.449,5.617,.964,0,'Hood mould')
  for ss in [-1,1]:
   m.cyl((x+ss*.484,-2.423,6.526),.092,1.869,'Relief',7)
   m.beam((x+ss*.619,-2.443,7.423),(x,-2.431,8.63),.181,.217,'Relief')
  m.box((x,-2.263,5.567),(1.191,.838,.224),'Repoint')
  for z in [3.127,10.254,14.023,17.964,20.298]:
   lancet(m,x,-2.211,z-1,.641,1.846,'Sapphire','Repoint',1,.071)
  for j in range(2):
    m.box((s*(1.121+j*1.535),-.212,19.132),(.831,.751,.783),'Repoint')
  spire(m,(x,-.501,22.713),.369,1.726,'Dull lead',8,'Bronze',0)
 for y,s in [(-23.763,1),(-36.995,-1)]:
  for i,(cx,w) in enumerate([(-70.566,6.712),(-63.867,6.511),(-57.692,5.985),(-52.691,4.106),(-36.11,5.041),(-29.927,6.859),(-23.364,6.118),(-17.984,4.84)]):
   rear=y<-30;bay=i in (1,3,5,6);wall=rd.choice(['Bath','Relief','Bath','Repoint'])
   off=0 if not rear else [-.059,1.196,.009,2.324,2.314,2.529,2.918,.948][i]
   m.reset(pt(cx,y-off),a+(pi if s>0 else 0))
   m.box((0,.206,7.933),(w,.517,15.37),wall if not rear else 'Stock')
   for z in [.681,4.18,8.271,12.241,15.438]:
    m.box((0,-.111,z),(w+.125,.433,.181),'Hood mould' if z<2 else 'Relief')
   for x in [-w*.5,w*.5]:
    m.box((x,.096,7.884),(.476,.839,15.883),'Bath')
    if not rear:spire(m,(x,-.137,15.321),.371,1.78,'Relief',8,'Weather bed',0)
   wt=min(1.804,.319*w)
   for j,z in enumerate([2.319,6.235,10.221,13.897]):
    if bay and j in (1,2):
     m.box((0,-.361,z),(w-.749,.901,4.003),'Relief')
     m.box((0,-.431,z-1.791),(w-.464,1.081,.22),'Repoint')
     if j==2:m.box((0,-.443,z+2.036),(w-.468,1.086,.265),'Weather bed')
    q=-.85 if bay and j in (1,2) else -.122
    for k in [-1,1]:
     x=k*w*.209
     if not j and k==(1 if i%2 else -1) and not rear:
      lancet(m,x,q-.119,.091,wt,3.659,'Old oak','Relief',0,.163,1)
      for zz in [.748,1.525,2.378]:m.box((x,q-.16,zz),(wt*.862,.114,.121),'Black bronze')
      m.ell((x+.358,q-.256,1.191),(.063,.082,.069),'Gilt',8,5)
     else:
      glass=rd.choice(['Window','Window','Office','Desk','Curtain','Half blind','Reflect','Window'])
      if i in (1,4,6) and not rear and j in (1,2):
       lancet(m,x,q-.082,z-1.419,wt,2.923,glass,'Repoint',2,.088,1)
       m.box((x,q-.226,z-1.421),(wt+.37,.441,.148),'Repoint')
      else:sash(m,x,q,z,wt,2.457 if j<3 else 1.995,glass,'Relief',2,1)
   if i in (0,2,5,7):
    for j in range(4):
     m.box((0,.328,15.958+j*.594),(w*(1-.234*j),1.384,.63),'Bath')
     m.box((0,.332,16.268+j*.594),(w*(1-.234*j)+.157,1.47,.139),'Repoint')
    sash(m,0,-.401,16.642,1.116,1.401,'Window','Relief',1,1)
   else:
    for k in [-1,1]:dormer(m,k*w*.224,.738,16.694,1.244,1.675)
   if not rear:
    m.cyl((w*.414,-.391,7.414),.066,14.831,'Dull lead')
    for x in grid(-w*.5,w*.5,7):m.box((x,-.112,15.897),(.482,.634,.68),'Relief')
 m.reset(pt(c,-23.881),a+pi)
 higharch(m,0,-.49,.029,5.274,5.348,.115,'Repoint',3)
 for h,w in [(5.346,5.282),(9.649,2.563)]:
  m.box((0,-.321,h),(w+1,1.419,.219),'Hood mould')
  m.box((0,-.632,h+.49),(w+.426,.866,.721),'Acanthus')
  for j in grid(-w*.491,w*.491,round(w/.137)):
   m.ell((j,-1.017,h+.788+rd.uniform(-.11,.197)),(.132,.176,.17),'Acanthus',6,4)
   m.ell((j,-1.16,h+.803+rd.uniform(-.21,.148)),(.096,.091,.098),rd.choice(['Poppy','White','Lavender','Garnet']),6,3)
  for x in grid(-w*.5,w*.5,round(w/.166)):
   m.box((x,-1.191,h+.41),(.041,.048,.733),'Black bronze')
  for z in [.219,.651]:m.box((0,-1.192,h+z),(w+.055,.046,.043),'Black bronze')
 for s in [-1,1]:
  x=4.871*s
  m.box((x,-2.348,2.016),(.838,.044,.477),'Repoint')
  label('DEAN’S  YARD',m.at((x,-2.375,2.032)),.102,'Recess dark',group,rot=(pi/2,0,a+pi),depth=.004)
  q=pt(c, -23.872);m.reset(q,a+pi)
  for k in range(27):
   v=s*(6.304+k*.832)
   m.cyl((v,-1.487,.694),.028,1.44,'Black bronze',6)
   m.ell((v,-1.487,1.471),(.053,.053,.092),'Black bronze',7,4)
   for dx in [.186,.387,.592]:m.cyl((v+s*dx,-1.484,.631),.02,1.26,'Black bronze',6)
   for h in [.208,1.171]:m.box((v+s*.41,-1.486,h),(.892,.052,.051),'Black bronze')
   m.hoop((v+s*.415,-1.486,1.068),.173,.023,'Black bronze',Y,10,4)
 m.finish('The Sanctuary • eight houses and vaulted passage',group)
 log("Broad Sanctuary • gate at OSM way 4259617 to 118705201")
sanctuary()

