"""Banqueting House. Seven-window front and east return, Wyatt's later recessed stair wing, Soane dressings."""
BH=V((-344.334,65.084,5.12));BAH=.19343
def bh(x,y,z=0):return local(BH,BAH,x,y,z)
def whitehallplaque(m,x,z,p,a,group):
 # Westminster enamel street plates
 m.box((x,-.196,z),(1.106,.061,.62),'Ivory')
 for dx in [-.491,.491]:
  for h in [z-.237,z+.238]:m.rod((x+dx,-.216,h),(x+dx,-.243,h),.019,'Tarred iron',6)
 label('WHITEHALL',local(p,a,x,-.233,z+.107),.153,'Quayside blue',group,rot=(pi/2,0,a))
 label('SW1',local(p,a,x,-.236,z-.06),.143,'Bordeaux',group,rot=(pi/2,0,a))
 label('CITY OF WESTMINSTER',local(p,a,x,-.239,z-.193),.068,'Bordeaux',group,rot=(pi/2,0,a))
def carvedgarland(m,x,y,z,w,rd):
 for s in [-1,1]:
  path=[(x+s*w*.422*t,y,z-.393+.424*t*t) for t in seq(22)]
  m.path(path,.084,'Paine',6)
  for k,u in enumerate(path[1::2]):
   q=V(u)
   m.ell(q-Y*.049,(.109,.112,.094),'Jones',6,3)
   for d in (-1,1):
    m.rod(q,q+V((s*rd.uniform(.043,.202),-.124,d*rd.uniform(.11,.169))),.061,'Jones',5,.037)
  rosette(m,x+s*w*.414,y,z+.064,.187,6,'Jones')
 m.ell((x,y-.071,z-.29),(.175,.134,.229),'Paine',8,4)
 m.ell((x,y-.214,z-.282),(.114,.097,.154),'Jones',8,4)
def banqueting():
 group=WH+'/59b   Whitehall Palace'
 rd=Random(1619);m=Mesh();g=buildings[140470549][1]
 m.prism(g.buffer(-.671,join_style=2),2.125,25.424,'Soane','Slate')
 m.reset(BH,BAH)
 # Hipped metal roof. The actual front wall and parapet conceal the eaves at pavement level.
 pyramid(m,10.481,.071,20.062,24.732,20.528,37.519,.832,24.117,'Roof lead')
 m.box((10.492,.068,24.74),(1.079,24.41,.113),'Dull lead')
 for s in [-1,1]:
  for y in grid(-12.108,12.103,34):
   m.rod((10.462,y,24.74),(10.473+10.153*s,y,20.161),.032,'Steel',5)
 for s in (-1,1):
  angle0=BAH+pi*.5*s;u=bh(-.233 if s<0 else 21.192,0);m.reset(u,angle0)
  for j in range(-3,4):
   x=j*5.25;y=-.236 if abs(j)<2 else .026
   # Rusticated basement below two giant orders with lanterns behind some of the upper sashes.
   streetbay(m,x,y,-.391,5.251,3.671,1.926,1.43,1.443,'Rustication','Stone sash',3,1,rd,'flat',moulding=0,courses=.497)
   for k in [-1,0,1]:m.cyl((x+k*.433,y-.024,1.794),.021,1.498,'Tarred iron',5)
   streetbay(m,x,y,3.267,5.251,8.361,2.312,4.243,1.36,'Soane','Stone sash',5,7,rd,'flat',moulding=2 if j%2==0 else 3,courses=.471,light='Office' if j%3==1 else 'Parlour')
   streetbay(m,x,y,11.612,5.251,8.401,2.258,4.342,.939,'Jones','Stone sash',5,7,rd,'flat',moulding=1,light='Parlour' if j%3 else 'Half blind')
   for u0 in [-1,1]:
    m.box((x+u0*1.24,y-.141,6.762),(.173,.343,4.324),'Paine')
    m.box((x+u0*1.289,y-.174,14.721),(.151,.334,4.45),'Soane')
    m.box((x+u0*1.102,y-.144,17.149),(.219,.367,.456),'Paine')
    m.rod((x+u0*1.143,y-.373,17.185),(x+u0*1.142,y-.151,17.185),.115,'Jones',8)
   for z0,w0,h0 in [(4.237,3.115,.339),(8.981,3.033,.196),(12.417,3.114,.347),(17.507,3.189,.41)]:band(m,x,y-.136,z0,w0,h0,.421)
   carvedgarland(m,x,y-.227,18.886,4.461,rd)
   for h,bw,d in [(2.846,.371,.68),(3.153,.097,.802),(3.399,.333,.699),(10.567,.677,.779),(10.942,.268,.927),(11.484,.467,.996),(11.907,.232,.826),(19.361,.463,.786),(19.707,.291,.934),(20.123,.601,1.114)]:
    band(m,x,y-.093,h,5.248,bw,d,'Jones','Paine',0)
   # Console blocks below the top cornice and a balustrade built with individual turned piers
   for f in grid(-2.419,2.419,12):m.box((x+f,y-.643,19.657),(.199,.281,.29),'Paine')
   decorated_rail(m,x,y-.179,20.588,5.142,.867,'Jones',1)
  for i in range(8):
   x=(i-3.5)*5.25;y=-.298 if 2<=i<=5 else -.071
   m.box((x,y,1.344),(.813,1.464,3.633),'Rustication')
   for v in grid(.079,3.089,6):m.box((x,y-.36,v),(1.072,.876,.421),'Paine')
   for z,h,mode in [(3.263,7.062,1),(11.786,7.401,2)]:
    if i in (0,1,6,7):
     m.box((x,y-.169,z+h*.5),(.875,.728,h),'Soane')
     m.box((x,y-.224,z+.186),(1.088,.821,.326),'Paine')
     m.box((x,y-.161,z+h-.344),(1.073,.874,.597),'Paine')
     for dx in [-.397,.397]:
      m.ell((x+dx,y-.587,z+h-.301),(.161,.171,.152),'Jones',9,5)
    else:order(m,x,y-.24,z,h,.472,'Jones',mode)
   m.box((x,y-.129,20.951),(.791,.713,1.217),'Jones')
   m.box((x,y-.151,21.559),(.895,.785,.172),'Paine')
  for x in (-18.876,18.881):pipe(m,x,.171,19.924,y=-.338)
 # North stair link. Front in ochre stucco with a single recessed entry from Whitehall.
 p=bh(5.241,20.967);a=BAH-pi/2;m.reset(p,a)
 for z,h,w,base,sx in [(-.286,4.839,2.57,.618,2.906),(4.543,7.341,2.601,1.419,3.582),(11.872,7.269,2.518,1.298,3.651)]:
  if z>0:
   m.box((0,.351,z+.5*h),(4.902,.837,h),'Wyatt')
  else:
   streetbay(m,0,-.183,z,4.898,h,w,sx,base,'Wyatt','Tarred iron',rd=rd,doors=True)
   for dx in (-1.921,1.94):walllamp(m,dx,-.159,3.241,.816)
   for dx in [-1.354,1.354]:m.box((dx,-.238,1.611),(.228,.422,3.585),'Jones')
   m.box((0,-.266,3.378),(2.91,.336,.183),'Jones')
   for j in range(2):m.box((0,-.812+j*.331,.087+.134*j),(3.044,.376,.177),'Granite')
  band(m,0,-.063,z+h,4.91,.253,.362,'Jones','Wyatt')
 m.box((0,-.068,4.049),(.856,.211,.207),'Bronze')
 m.hoop((0,-.196,4.973),.646,.081,'Jones',Y,24)
 m.ell((0,-.211,5.011),(.237,.166,.318),'Black bronze',10,6)
 m.ell((0,-.209,4.788),(.381,.179,.151),'Black bronze',10,4)
 whitehallplaque(m,1.704,4.125,p,a,group)
 label('BANQUETING HOUSE',local(p,a,0,-.183,4.051),.074,'Ivory',group,rot=(pi/2,0,a))
 # Corner return and three-window stair annexe.
 m.reset(bh(2.67,18.661),BAH+pi)
 m.box((0,.351,9.48),(5.476,.959,19.433),'Wyatt')
 for h in [2.913,4.613,11.361,19.392]:band(m,0,-.071,h,5.588,.246,.374,'Jones','Wyatt')
 m.reset(bh(13.304,23.44),BAH+pi)
 for x in [-5.226,0,5.226]:
  for h,t,w,hh,k in [(-.352,4.961,1.242,1.386,1.398),(4.608,7.117,1.925,3.324,1.319),(11.718,7.431,1.842,3.76,1.168)]:
   streetbay(m,x,0,h,5.242,t,w,hh,k,'Wyatt','Stone sash',3,5,rd)
 for z in [2.881,4.61,11.993,19.411]:band(m,0,-.021,z,15.764,.26,.417)
 m.reset(bh(21.038,20.967),BAH+pi/2)
 m.box((0,.383,9.715),(4.827,.828,19.622),'Wyatt')
 for z in [2.893,4.61,11.887,19.398]:band(m,0,-.078,z,4.889,.327,.409)
 m.reset(BH,BAH);m.box((13.119,21.031,19.577),(16.395,5.423,.576),'Slate')
 for s in [-1,1]:
  y=18.572*s
  m.reset(bh(10.535,y),BAH+(pi if s>0 else 0))
  m.box((0,.382,10.011),(21.172,.758,20.323),'Jones')
  for z in [2.958,11.628,19.733]:band(m,0,-.21,z,21.46,.518,.546)
  decorated_rail(m,0,-.051,20.39,20.841,1.078,'Jones',0)
 m.finish('Inigo Jones • seven bays and stair gallery',group)
 m=Mesh()
 m.reset(bh(-1.134,0),a)
 fineiron(m,0,-.103,0,37.164,1.858,True,True)
 m.box((0,-.167,.162),(37.263,.482,.386),'Limestone grey')
 m.reset(bh(1.527,18.919),BAH+pi)
 fineiron(m,0,-.139,.041,5.167,1.87,True,True)
 m.finish('Portland wall • gilt finials',group)
 awash('Inigo Jones • façade',bh(-13.987,-2.841,4.813),bh(0,0,12.431),16,7.19,1192)
banqueting()
