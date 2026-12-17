# Clip the civil surfaces into matching TIN triangles. No dependence on camera, render or displacement resolution.
if stage>=11:
 sys.path.insert(0,str(ROOT/'scripts'))
 import levels
 civil_bounds=rect(levels.west[0],levels.north[0],levels.west[-1],levels.north[-1])
def floorpatch(m,g,lo,hi,ma,cap=None):
 if stage<11 or g.is_empty or not g.intersects(civil_bounds):
  m.prism(g,lo,hi,ma,cap);return
 if not g.is_valid:g=sh.make_valid(g)
 outside=g.difference(civil_bounds);m.prism(outside,lo,hi,ma,cap)
 west=levels.west;north=levels.north
 for x0,x1 in zip(west,west[1:]):
  strip=sh.clip_by_rect(g,x0,north[0],x1,north[-1])
  if strip.is_empty:continue
  if not sh.is_valid(strip):strip=strip.buffer(0)
  if strip.is_empty:continue
  tiles=[]
  for y0,y1 in zip(north,north[1:]):
   a=(x0,y0);b=(x1,y0);c=(x1,y1);d=(x0,y1)
   tiles.extend(([a,b,c,a],[a,c,d,a]))
  cells=sh.polygons(tiles)
  bits=sh.intersection(cells,strip)
  for fragment in bits[sh.area(bits)>.0002]:
   m.prism(fragment,None if lo==-6 else lo,hi,ma,cap)

def bridge_causeway(x,y):
 # AOD at the north edge of Bridge St, starting at the west abutment.
 u=(x+37)*cos(-.0184)+(y+338.32)*sin(-.0184)
 return 5.296+(10.57-1.82*(124.36/124.5)**2-5.161)*clamp((297.41+u)/(297.41-124.36))
def shop_grade(x,y):
 z=bridge_causeway(x,y)
 return (z-5.141)*clamp((-y-304.166)/11.263)*clamp((x+333.861)/8.279)

