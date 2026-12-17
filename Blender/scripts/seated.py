"""Passengers in the public transport fleet. Low-cost seated rig built in each local seat frame.
Window-facing silhouettes have a neck, jaw and profiled hair. Drivers look forward.
"""
for name,h in [('Commuter • russet','994b33'),('Commuter • trench','82755d'),('Commuter • teal','31525c'),('Skin 1','b78064'),('Skin 2','76503a'),('Skin 3','cb9476'),('Skin 4','594039'),('Hair • chestnut','492e24'),('Hair • silver','9b9389')]:
 material(name,h,.595)
def traveller(m,p,sign=1):
 x,y,z=p
 seat=m.at(p)
 rd=Random(round(61*seat.x+139*seat.y-99*seat.z)+47288)
 driver=(.17<x<.24 and -.44<y<-.39) or x>4.51
 jacket='Coat collar' if driver else rd.choice(['Coat collar','Coat collar','Leather hide','Commuter • teal','Commuter • trench','Commuter • russet'])
 skin=rd.choice(['Skin 1','Skin 2','Skin 3','Skin 4','Skin 3'])
 hair=rd.choice(['Inky','Blackout','Hair • chestnut','Leather hide','Hair • silver'])
 scale=rd.uniform(.955,1.024)
 yaw=0 if driver else rd.choice([.17,-.27,.46,-.68,.08,.019])
 forward=unit(yaw);left=Z.cross(forward);body=V((x,y,z))
 v=body+Z*(.709*scale)+X*(.047 if driver else rd.uniform(.022,.067))
 def q(dx,dy,dz):return v+forward*dx+left*dy+Z*dz
 m.ell(body+Z*.319,(.127,.188,.291),jacket,10,6)
 m.ell(body+Z*.514,(.126,.206,.102),jacket,9,4)
 m.rod(body+Z*.517,q(-.022,0,-.04),.064,skin,8,.061)
 m.ell(body+Z*.575,(.119,.142,.057),'Coat collar' if hair=='Blackout' else jacket,8,4)
 # Vary jaw line, brow, temples and the part over the forehead.
 sections=[(-.109,.038,.04,.046),(-.089,.033,.059,.062),(-.038,.007,.093,.073),(.028,0,.098,.079),(.076,-.009,.082,.072),(.117,-.012,.031,.034)]
 vs=[q(cx+rx*cos(a),ry*sin(a),hh) for hh,cx,rx,ry in sections for a in ring(12)]
 m.add(vs,[tuple(ii+j*12 for ii in face) for j in range(len(sections)-1) for face in side(12)]+[tuple(range(11,-1,-1))],skin,True)
 m.ell(q(-.025,0,.062),(.106,.09,.076),hair,10,5)
 m.ell(q(-.073,0,.018),(.052,.082,.104 if sign<0 else .079),hair,9,5)
 if sign<0:m.ell(q(-.103,.013,-.059),(.047,.061,.113),hair,8,5)
 m.rod(q(.095,0,.021),q(.114,0,-.029),.01,skin,6,.017)
 m.rod(q(.092,-.023,-.059),q(.092,.018,-.059),.0038,'Occupant',5)
 for s in (-1,1):
  m.ell(q(-.022,.077*s,-.014),(.015,.013,.026),skin,7,4)
  m.rod(q(.088,.02*s,.009),q(.075,.048*s,.012),.0042,'Occupant',5)
  m.rod(q(.091,.023*s,-.002),q(.083,.041*s,-.002),.0031,'Blackout',5)
  shoulder=body+V((-.009,.159*s,.517))
  elbow=body+V((.063,.162*s,.238+rd.uniform(-.029,.019)))
  wrist=body+V((.334 if driver else .287,.126*s if driver else .077*s,.391 if driver else .239))
  m.rod(shoulder,elbow,.068,jacket,7,.054)
  m.ell(elbow,(.054,.056,.052),jacket,7,4)
  m.rod(elbow,wrist,.053,jacket,7,.042)
  m.ell(wrist+X*.027,(.051,.034,.033),skin,7,4)
  if not driver and z>.31:
   m.rod(body+V((-.026,s*.086,.08)),body+V((.321,s*.091,.076)),.073,'Inky',7)
   m.rod(body+V((.321,s*.091,.076)),body+V((.346,s*.103,-.362)),.056,'Inky',6)
 if not driver and rd.random()<.294:m.box(body+V((.329,0,.289)),(.018,.135,.194),'Blackout')
