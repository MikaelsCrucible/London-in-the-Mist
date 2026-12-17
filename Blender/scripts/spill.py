"""Bounded façade and passenger lighting. Architectural washes use hidden sources and leave all reflections of their subjects."""
def shield(li):
 li.visible_glossy=False;li.visible_transmission=False;li.visible_volume_scatter=False
 li.data['evening']=1.
 return li
def fittedlight(title,p,q,power,hue,w,h):
 li=shield(lightarea(title,p,q,power,hue,w,h));li.data.spread=2.27;return li
def evening():
 # Fill the north return without turning the river front into a uniformly lit rectangle.
 for name,p,q,power,colr,r,b in [
 ('Court east',(-270,-376,9),(-233,-390,22),2961,'ffc580',10,6),
 ('Court door',(-276,-387,7),(-279,-414,14),2544,'ffdcad',13,5),
 ('Bridge Street',(-192,-348,7.166),(-190,-377,18.543),7674,'ffd394',18.1,5.9),
 ('Elizabeth • base',(-201.23,-353.71,11.245),(-230,-359,32.131),3256,'ffd698',8,4),
 ('Elizabeth • foot',(-221.76,-333.42,7.47),(-230,-359,23.957),2312,'ffce89',6,3),
 ('Elizabeth • roof',(-217.29,-356.3,75.45),(-230.3,-358.7,81.84),1112,'ffd491',6,3),
 ('Lantern • east',(-211.17,-507,37),(-237,-505,51.431),5617,'ffcd89',12,6),
 ('Victoria • east',(-251.6,-625.55,41.01),(-277.7,-626,68.734),9348,'ffd195',13,6),
 ('Victoria • north',(-283.061,-585.91,36.75),(-278.77,-623.81,55.34),5795,'ffe2a9',12,4),
 ('Barry • below terrace',(-159.98,-433.15,8.703),(-179.53,-429,21.03),3527,'ffdc9b',14,5),
 ('Sanctuary • gate',(-546,-509,9.014),(-546,-526,13.461),552,'ffcf8d',8.43,4.072),
 ('Sanctuary • arcade',(-546.38,-526,8.014),(-546,-523,4.573),113,'ffcd8b',2.123,1.815),
 ('Abbey • east',(-311,-515,8),(-359,-516,19),4479,'ffe4bb',21,6),
 ('Abbey • rose',(-420,-447,9.45),(-419,-487,23),6159,'ffe8cd',18,8),
 ('Abbey • nave',(-453,-460,8),(-457,-498,19),5113,'ffdfa3',18,6),
 ('Abbey • west',(-531,-492,7.217),(-496,-504,22.721),5296,'fff0cf',15,5),
 ('Hawksmoor • upper',(-527,-503,34),(-493,-505,53),4868,'ffebd7',15,6),
 ('Margaret',(-382,-411,8.692),(-384,-455,13.31),2423,'fff0d6',11,4),
 ('Portcullis • arcade',(-247,-333,9.427),(-247,-310,12.23),1636,'ffdaa0',16,2.64),
 ('Portcullis • river',(-167,-291,6.796),(-196,-290,17.65),3318,'ffe6b7',26,6),
 ('County • hemicycle',ch(-9.31,112.254,5.83),ch(19.241,112.323,19.64),5224,'ffdfab',15.14,7),
 ('County • copper cap',ch(1.453,112.311,32),ch(24.876 if stage>=13 else 22.718,112.354,45.992 if stage>=13 else 40.327),4467,'c1e1da',13,6),
 ('North range',ch(-10.04,183.219,4.66),ch(5.215,182.635,10.634),1183,'fff0d6',11,4),
 ('Festival Hall • volume',rfh(39,-40,27),rfh(39,7,29),6868,'c8ddf7',26.6,6.1),
 ('Waterloo deck',ez(6.711 if stage>=13 else 3.544,0,-63.495 if stage>=13 else -60.15),ez(7.811,0,-66.507 if stage>=13 else -64.075),364,'ffe2bb',16,4)]:
  fittedlight('Flood • '+name,p,q,power,colr,r,b)
 for li in B.lights:
  if li.name.startswith('County Hall'):li['watts']=3689
  if li.name.startswith('Wheel • radial'):li['watts']=14822
  if li.name.startswith('Road • dipped'):li['watts']=179
  if li.name.startswith('Sturgeon • gas'):li['watts']=161
 # Driver and upper deck. Fade with weather, disappear with the actual bus.
 for car in list(col(GM).objects):
  if car.type!='MESH' or not car.name.startswith('New London'):continue
  active=car.animation_data.action.fcurves.find('scale',index=0)
  for x,z in [(.054,2.064),(-.095,4.053)]:
   lamp=shield(light('Saloon • ceiling','AREA',(x,0,z),68,'ffe3b6' if z>3 else 'ffeed6',GM))
   lamp.data.shape='RECTANGLE';lamp.data.size=8.621;lamp.data.size_y=.426
   lamp.data['watts']=82 if z>3 else 53;lamp.parent=car
   lamp.rotation_euler[1]=.031
   tween(lamp,'hide_render',[(int(k.co[0]),k.co[1]<.01) for k in active.keyframe_points])
   for k in lamp.animation_data.action.fcurves[0].keyframe_points:k.interpolation='CONSTANT'
evening()
weather(1)

