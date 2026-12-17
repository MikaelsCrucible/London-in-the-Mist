# Suppress direct images of the area fixtures. Retain reflected spill from lit geometry.
import bpy
for lumi in bpy.data.objects:
 if lumi.type!='LIGHT' or lumi.data.type!='AREA':continue
 d=lumi.data;n=d.name
 if n.startswith(('Arch •','Undercroft','Wheel •','Terrace •','Clock','County Hall')):
  lumi.visible_glossy=False;lumi.visible_transmission=False;lumi.visible_volume_scatter=False
 if n.startswith('Arch •'):
  d['watts']=528 if 'green' in n else 255
  d.color=(.416,.905,.644)
 elif n.startswith('County Hall'):d['watts']=6261
 elif n.startswith('Clock chamber'):
  d['watts']=1238;d.size_y=11.1
 elif n.startswith('Clock & Palace'):
  d['watts']=4050
 elif n.startswith('Wheel • radial'):
  d['watts']=17101

