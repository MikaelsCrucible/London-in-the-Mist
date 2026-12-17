"""Southbank Place • building-part splits at York / Belvedere Road.
Tier information from OSM, 2022 EA DSM, Shell1 and the architects' public project pages.
"""
def southbank_place():
 from shapely.geometry import shape
 raw=json.loads((ROOT/'build/southbank_parts.json').read_text(encoding='utf8'))
 parts0={int(i):shape(g).simplify(.24) for i,(t,g) in raw.items()}
 gp='60   SOUTH BANK/68   Southbank Place'
 for key,h,r,met in [('Star bronzes','74614e',.35,.64),('Terrace fins','a19a8a',.39,.55),('Frit','49545a',.23,.46),('PPC dark','322e2a',.37,.33)]:
  material(key,h,r,met)
 glass('Balcony glass','687473',.308)
 def roof(m,g,h,rd):
  m.prism(g.buffer(.127,join_style=2),h-.312,h+.089,'Concrete','Roof lead')
  g0=g.buffer(-3.41,join_style=2)
  if g0.is_empty:return
  m.prism(g0,h,h+1.686,'Patinated','Steel')
  x,y=centre(g0)[:2]
  for a in [-4.,0.,4.]:
   for b in [-2.2,2.2]:
    if not g0.contains(Point(x+a,y+b)):continue
    m.box((x+a,y+b,h+2.117),(3.1,3.386,.987),'Alloy')
    for c in [-.699,.699]:
     m.cyl((x+a+c,y+b,h+2.657),.615,.193,'Vent',10)
     m.box((x+a+c,y+b,h+2.786),(1.058,.165,.091),'Steel',rd.random()*3.14)
 def bayglass(m,x,z,w,h,rd,occupied=False):
  ma=rd.choices(['Reflect','Glints','Office','Half blind','Frit','Window','Dark glass'],[3,1.2,4.5,1,1.3,1,2])[0]
  if occupied:ma=rd.choice(['Bay shade','Lamp bay','Desk','Curtain','Desk'])
  if ma not in mats:ma='Window'
  m.box((x,-.078,z),(w,.193,h),ma)
  if rd.random()<.31:
   v=rd.uniform(.24,h*.72)
   m.box((x,-.183,z+h*.5-v*.5),(w-.069,.038,v),rd.choice(['Mullion','Bronze fins','Frit','Concrete']))
  m.box((x-w/2,-.192,z),(.079,.192,h+.171),'PPC dark')
  m.box((x,-.197,z-.5*h),(w,.232,.104),'PPC dark')
 def apartment(i,g,n,top,kind):
  m=Mesh();rd=Random(i);m.prism(g,4.61,top,'Dark glass','Roof lead')
  roof(m,g,top,rd)
  # Taller two-storey stone frame at Belvedere Gardens, shallow silver balconies at SEVEN.
  z0=12.442 if kind==1 else 9.84;step=(top-z0)/(n-2 if kind==1 else n-1)
  for aa,bb in chain(list(orient(g).exterior.coords)):
   v=vec(bb)-vec(aa);a=angle(v);L=v.length
   if L<1.028:continue
   m.reset(vec(aa),a)
   bays=max(1,round(L/(4.875 if kind==1 else 4.173)));span=L/bays
   for j in range(bays):
    x=(j+.5)*span
    m.box((j*span,-.516,(5.055+z0)/2),(.932,1.183,z0-4.972),'Dressed')
    m.box((x,-.221,(5.397+z0)*.5),(span-.46,.529,z0-5.41),rd.choice(['Office','Window','Dark glass']))
    for u in [-.26,0,.26]:m.box((x+u*span,-.464,(5.3+z0)*.5),(.091,.221,z0-5.076),'Star bronzes')
    if j%3==1:
     m.box((x,-.713,8.722),(span,.935,.189),'Star bronzes')
     m.box((x,-1.107,8.577),(span-.617,.142,.051),'Pod LED')
   for k in range(n-(2 if kind==1 else 1)):
    z=z0+step*k
    m.box((L/2,-.248,z),(L+.341,.712,.42 if kind==1 else .537),'Cladding')
    m.box((L/2,-.527,z+.21),(L+.316,.218,.078),'Star bronzes' if kind==1 else 'Concrete')
    for j in range(bays):
     x=(j+.5)*span;lit=rd.random()<.164
     bal=(j in (0,bays-1) or (kind==2 and (k//3+j)%3!=0)) and span>2.6
     for t in range(3):bayglass(m,x+(t-1)*span/3,z+step*.515,span/3-.03,step-.483,rd,lit and (rd.random()<.71))
     w=.552 if kind==1 else .263
     m.box((j*span,-.307,z+step*.5),(w,.611,step-.032),'Cladding' if kind==1 else 'Terrace fins')
     if kind==1:
      # Alternating folded bronze spandrels. Eight triangular facets catch river light.
      x0=x+.184*span
      m.box((x0,-.304,z+step*.5),(.758,.311,step-.54),'Star bronzes')
      for h in [.834,1.604,2.374]:
       for j1 in range(8):
        def corner(a):return (x0+.354*cos(a),-.473,z+h+.354*sin(a))
        m.face([corner(j1*pi*.25),corner((j1+1)*pi*.25),(x0,-.587 if j1%2 else -.501,z+h)],'Star bronzes')
     if bal:
      m.box((x,-.757,z+.053),(span-.458,1.226,.224),'Cladding')
      m.box((x,-1.348,z+.706),(span-.515,.041,1.129),'Balcony glass')
      m.box((x,-1.356,z+1.311),(span-.395,.072,.061),'Alloy')
      for t in [-.433,0,.433]:m.box((x+t*span,-1.348,z+.752),(.042,.084,1.112),'Steel')
      if k%4==1 and j==0:
       m.box((x+.242*span,-.923,z+.411),(.784,.519,.558),'PPC dark')
       m.ell((x+.242*span,-.91,z+.857),(.411,.288,.314),'Moss',9,5)
   m.box((L/2,-.176,top-.148),(L+.17,.432,.281),'Dressed')
   m.box((L/2,-.163,top+.487),(L+.072,.066,.952),'Balcony glass')
   m.box((L/2,-.174,top+.987),(L+.072,.082,.076),'Steel')
  m.finish(('Belvedere Gardens • ' if kind==1 else 'SEVEN • ')+str(n)+' storeys',gp)
 apartment(535308526,parts0[535308526],21,73.124,1)
 apartment(716813206,parts0[716813206],11,41.152,1)
 apartment(535308528,buildings[535308528][1].simplify(.52),13,51.18,2)
 # York Road: adjoining stepped plates. Only perimeter glazing exposed to the street.
 gs=[parts0[i] for i in [535308537,717129420,717129421,717129422,717129423]]
 heights=[34.6,43.271,47.65,51.881,56.717];m=Mesh();rd=Random(1447)
 for index,(g,h) in enumerate(zip(gs,heights)):
  m.reset();m.prism(g,4.118,h,'Dark glass','Roof lead')
  roof(m,g,h,rd)
  for aa,bb in chain(list(orient(g).exterior.coords)):
   v=vec(bb)-vec(aa);a=angle(v);L=v.length
   if L<1.27:continue
   mid=vec(aa)+v*.5-Z.cross(v.normalized())*.219
   low=max([h2 for g2,h2 in zip(gs,heights) if g2.contains(Point(*mid[:2]))]+[5.103])
   if low>h-.9:continue
   m.reset(vec(aa),a)
   count=max(1,round(L/4.918));pitch=L/count
   nf=max(1,round((h-low)/4.172));level=(h-low)/nf
   for j in range(count):
    x=(j+.5)*pitch
    m.box((j*pitch,-.357,(low+h)*.5),(.494,.54,h-low),'Cladding')
    m.box((j*pitch+.265,-.471,(low+h)*.5),(.066,.412,h-low),'Terrace fins')
    for k in range(nf):
     z=low+(k+.5)*level
     lit=rd.random()<.119
     for d in [-1,0,1]:
      bayglass(m,x+d*pitch/3,z,pitch/3,level-.38,rd,lit)
     m.box((x,-.23,z-level*.5),(pitch,.526,.932 if k%3==0 else .313),'Portland' if k%3==0 else 'Mullion')
 m.finish('One Southbank Place • five terraces',gp)
southbank_place()
