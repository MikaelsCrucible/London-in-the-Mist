"""St Thomas’ Hospital. Ward0/1 and Environment Agency DSM in the rotated outline of way 822377409.
Two heights over the setback roof ring and the central plant enclosure are measured separately.
"""
def st_thomas():
 gh='60   SOUTH BANK/69   St Thomas'
 g=orient(buildings[822377409][1].simplify(.5))
 m=Mesh();rd=Random(7304)
 m.prism(g,4.113,51.949,'Dark glass','Slate')
 m.prism(g.buffer(.227,join_style=2),51.767,52.559,'Cladding','Rail')
 material('Ward • fluorescent','abbbc8',.38,.135,.628,'fff2d9')
 sides=list(g.exterior.coords)
 for aa,bb in chain(sides):
  v=vec(bb)-vec(aa);L=v.length;a=angle(v);p=vec(aa);m.reset(p,a)
  m.box((L*.5,-.163,5.492),(L+.37,.458,1.802),'Granite')
  for k in range(11):
   z=8.722+4.021*k
   m.box((L*.5,-.168,z-1.959),(L+.558,.536,1.536),'Cladding')
   m.box((L*.5,-.382,z-1.237),(L+.737,.241,.075),'Dressed')
   m.box((L*.5,-.233,z+1.236),(L+.379,.289,.073),'Mullion')
   # Windows turn the corner. Joints in the precast fascia follow the same rhythm.
   pitch=L/10
   for j in range(10):
    x=(j+.5)*pitch
    if j>0:m.box((x-pitch*.5,-.184,z),(.533,.393,2.749),'Cladding')
    m.box((x,-.063,z),(pitch-.45,.147,2.319),'Inky')
    if j>0:m.box((x-pitch*.5,-.437,z-1.966),(.026,.022,1.357),'Patinated')
    lighted=rd.random()<.224
    for n in range(4):
     step=(pitch-.517)*.25;u=x+(n-1.5)*step
     kind=(rd.choice(['Ward • fluorescent','Lamp bay','Desk','Ward • fluorescent']) if lighted else rd.choice(['Reflect','Dark glass','Office','Window','Half blind','Glints']))
     m.box((u,-.15,z),(step-.054,.067,2.191),kind if kind in mats else 'Office')
     m.box((u-step*.5,-.177,z),(.053,.118,2.278),'Inky')
     if rd.random()<.358:
      h=rd.choice([.32,.437,1.156,1.715])
      m.box((u,-.194,z+1.086-h/2),(step-.07,.021,h),'Bay shade' if lighted and 'Bay shade' in mats else 'Mullion')
      m.box((u,-.206,z+1.104-h),(step-.069,.017,.035),'Alloy')
    if lighted:m.box((x,-.207,z+.876),(pitch*.532,.017,.041),'Ward • fluorescent')
  m.box((L*.5,-.113,51.548),(L+.628,.568,2.581),'Cladding')
  m.box((L*.5,-.284,52.779),(L+.839,.342,.121),'Dressed')
  for x in grid(0,L,20)[:-1]:m.box((x,-.406,51.62),(.019,.039,2.271),'Concrete')
  if cos(a)<-.64 or sin(a)<-.64:
   label('St. Thomas\' Hospital',local(p,a,L/2,-.481,51.569),1.796,'Marine',gh,rot=(pi/2,0,a),depth=.062)
  m.cyl((.537,.741,53.239),.079,1.617,'Steel',9)
  m.ell((.537,.741,54.094),(.114,.114,.122),'Tail light',8,6)
 # Central service deck and intake screens, suggested by 2022 DSM +57.4 m AOD.
 m.reset((105.038,-447.401,0),-.09104)
 m.box((31.361,-32.22,54.836),(47.14,31.73,5.121),'Concrete')
 m.box((31.361,-32.22,57.424),(47.563,32.073,.197),'Slate')
 for sg in [-1,1]:
  for j in range(10):
   x=11.153+j*4.481
   m.box((x,-32.22+sg*15.906,54.981),(4.073,.196,3.567),'Service')
   for z in grid(53.237,56.714,12):m.box((x,-32.22+sg*16.014,z),(4.108,.069,.081),'Alloy')
  for j in range(8):
   x=31.29+sg*23.545;y=-46.28+j*4.023
   m.box((x,y,54.76),(.205,3.657,3.659),'Vent')
   for z in grid(53.16,56.651,11):m.box((x+sg*.151,y,z),(.123,3.661,.072),'Alloy')
 for x,y in [(13,-26),(39,-35),(54,-32),(46,-42)]:
  m.box((x,y,58.278),(2.411,2.461,1.731),'Alloy')
  m.cyl((x,y,59.211),.977,.357,'Inky',14)
  for t in ring(5):m.box((x+.53*cos(t),y+.53*sin(t),59.42),(.724,.217,.05),'Steel',t)
  m.hoop((x,y,59.483),.94,.016,'Alloy',Z)
 m.finish('North Wing • ten ribbon bays, roof plant and joints',gh)
st_thomas()
