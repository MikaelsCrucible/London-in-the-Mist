"""The six tenancies below the Riverside Terrace. Furniture plans are artistic interpretations."""
def supper():
 rd=Random(372784)
 tables=[B.objects['Bistro setting %d'%k] for k in [0,1,2]]
 chairs=[B.objects['Fold • '+n] for n in ['Waxed wood','Cayenne','Table green','Lemon','Ivory']]
 cast0=[B.objects.get('Londoner • coffee %02d'%k) for k in [7,9,10]]
 for k,tone in [(0,1),(5,2),(14,2),(13,1),(11,1),(1,0),(6,2)]:
  o=grade(seat(k),k,tone,rd.uniform(-.137,.354))
  o.name='Londoner • coffee variation '+str(k)
  cast0.append(o)
 for i,(p,a,L,H,title,trim,sign,board,deep) in enumerate(shoprooms):
  group=GCAFE+'/65d   '+title
  m=Mesh();m.reset(p,a)
  red=i==1
  def pos(x,y,z=0):return local(p,a,x,y,z)
  # Oak or coloured tile floor. Tile band is laid up to the display edge.
  for j in range(23):
   y=.209+.361*j
   m.box((0,y,.077),(L-.273,.356,.033),rd.choice(['Teak','Varnish','Old oak']) if i in (0,3,4) else 'Granite')
  for s in [-1,1]:
   x=s*(L*.5-.144)
   m.box((x,4.403,.51),(.097,7.892,.881),'Teak')
   for z in [.246,.985,2.951]:m.box((x,4.302,z),(.162,7.971,.114),'Tarnished copper')
   m.box((x,4.302,1.942),(.062,7.977,1.946),'Fired tile' if red else 'Teak' if i%2 else 'Hearth')
   for j in range(4):
    y=1.561+j*1.671
    m.box((x-.052*s,y,2.09),(.049,1.116,1.412),'Black label')
    m.box((x-.086*s,y,2.09),(.038,1.028,1.291),'Canopy light')
    for k in range(4):
     m.box((x-.111*s,y-.27+k*.18,1.923),(.018,.163,rd.uniform(.454,.882)),rd.choice(['Lantern red','Cayenne','Fired tile','Spruce','Hearth','Rattan']))
  # The opening of the service counter is kept clear of the doorway centreline.
  x0,x1=-L*.5+.867,min(1.332,L*.5-1.443)
  counter_top(m,p,a,rd,x0,x1,5.63,.097,.826,red)
  for q in range(2 if x1-x0>4 else 1):
   cw=(x1-x0)/(2 if x1-x0>4 else 1)
   rack(m,p,a,x0+cw*q,x0+cw*(q+1),7.996,1.204,rd,red)
  m.box(((x0+x1)*.5,7.875,.619),(x1-x0,.653,1.079),'Old oak')
  m.box(((x0+x1)*.5,7.883,1.124),(x1-x0+.092,.696,.095),'Steel')
  for xx in grid(x0+.207,x1-.211,max(2,int((x1-x0)/.232))):
   if red or xx<x0+.721 or xx>x1-1.58:continue
   if rd.random()>.493:bottles.set(pos(xx,5.719,1.154),a+rd.uniform(-.72,.68),rd.randrange(8),rd.uniform(.72,1.13))
  if red:
   bar_details(m,p,a,x0,x1,5.63,.097,rd,group)
   scatter(cast[14],pos(x0+1.868,6.722,.088),a-pi/2+.328,1,GCAST)
  # Local practical pools, copper shades and strip above the backbar.
  if L>7.1:
   menuprint(m,p,a,x1+1.281,7.797,2.162,1.583,'TAPAS' if red else title.replace('  ',' '),['PAN   CON   TOMATE','ACEITUNAS','GAMBAS','TORTILLA'] if red else ['LUNCH','HOUSE SPECIALS','COFFEE','DESSERTS'],group,rd)
   m.box((L*.5-.747,8.027,1.256),(1.109,.106,2.36),'Chalkboard')
   m.box((L*.5-.747,7.958,1.951),(.691,.048,.192),'Fired tile')
   cafelabel('STAFF',p,a,L*.5-.746,7.926,1.949,.109,'Canopy light',group)
  for x in grid(x0+.326,x1-.422,max(2,round((x1-x0)/1.523))):
   pendant(m,x,5.369,3.592,2.322,red or i%2)
  for j in [-1,1]:m.box((0,4.356+j*1.826,3.413),(L-.219,.226,.216),'Varnish')
  for x in grid(-L*.5+.799,L*.5-.761,max(2,round(L/1.866))):
   m.box((x,4.131,3.525),(.106,8.099,.124),'Teak')
   m.cyl((x,2.121,3.309),.086,.143,'Black label',8)
   m.cyl((x,2.12,3.226),.079,.026,'Streetlamp',9)
  practical('bar • '+str(i),pos((x0+x1)*.5,5.617,3.211),pos((x0+x1)*.5,6.655,1.267),x1-x0,1.231,893 if red else 421)
  practical('street • '+str(i),pos(0,1.449,3.108),pos(0,1.796,.526),L*.886,.863,694 if red else 426)
  # Four places at La Gamba near glass, open double doorway and accessible aisle.
  if red:
   for d0 in [-1,1]:
    practical('pendants',pos(3.362*d0,1.85,2.803),pos(3.473*d0,2.078,.817),2.791,1.088,212)
   practical('backbar',pos(-1.867,7.229,3.041),pos(-1.716,7.998,1.821),4.776,.184,95)
  index=0
  for side0 in [-1,1]:
   num=max(1,int((L*.5-1.023)/2.156))
   for x in grid(2.637,L*.5-1.239,num-1) if num>1 else [(L*.5+1.281)*.5]:
    x=x*side0
    for y in [1.221,3.625]:
     index+=1;ang=a+rd.uniform(-.144,.133)
     if y<2:pendant(m,x,y,3.613,2.104,i%2)
     scatter(rd.choice(tables[1:]),pos(x,y,.091),ang,1,group)
     for n0 in [-1,1]:
      q=local(pos(x,y,.091),ang,n0*.653,rd.uniform(-.063,.047))
      t=ang+(pi if n0==1 else 0)+rd.uniform(-.137,.157)
      scatter(chairs[[1,0,2,3,4,0][i]],q,t,1,group)
      if ((i+index)%3==0 or red and index in (1,3)) and (i!=1 or index!=2):
       actor=cast0[(i*3+index*2+(1 if n0>0 else 0))%len(cast0)]
       if actor:scatter(actor,q,t,1,GCAST)
     m.cyl((x-.147,y+.086,.946),.048,.148,'Fired tile' if not red else 'Bone china',9,.036)
     for t in range(7):
      q=V((x-.147,y+.086,1.001));u=unit(2.391*t)
      m.rod(q,q+.067*u+Z*.133,.004,'Spruce',5)
      m.ell(q+.069*u+Z*.149,(.038,.037,.029),'Cayenne' if t%3 else 'Lemon',6,4)
      leaf(m,q+.022*u+Z*.061,u*.082+Z*.03,Z.cross(u)*.057,'Garden shade',False)
  # Reception lectern, menu and queue mat.
  m.box((.06,.878,.104),(2.114,1.821,.022),'Grip')
  for u in grid(-.857,.877,22):m.box((u,.831,.116),(.011,1.669,.006),'Rail')
  if red:
   menuprint(m,p,a,-1.878,.177,1.447,.663,'LA GAMBA',['CAVA    ROSADO','ENSALADA','GAMBAS','CHURROS'],group,rd,True)
   m.box((-1.879,.256,.641),(.069,.074,1.129),'Bronze')
   m.cyl((-1.879,.256,.125),.199,.073,'Tarred iron' if 'Tarred iron' in mats else 'Black label',14)
  m.finish('River dining room • '+title,group)
supper()
