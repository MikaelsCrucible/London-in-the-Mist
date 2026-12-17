"""Whitehall Court and the National Liberal Club. OGL first and multiple returns in modellers' axes.
Flat XY projection and two depth-filtered orthographic sections. Units on both axes are metres.
"""
from pathlib import Path
import os,json,math,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
O=(-203.263,109.691);a=math.pi/2-.2221
def world(u,v):return O[0]+u*math.cos(a)-v*math.sin(a),O[1]+u*math.sin(a)+v*math.cos(a)
def loc(x,y):return (x-O[0])*math.cos(a)+(y-O[1])*math.sin(a),-(x-O[0])*math.sin(a)+(y-O[1])*math.cos(a)
def get_data():
 res=[]
 for year in (2018,2020):
  p=np.load('build/north_%d.npz'%year)['points'];u,v=loc(p[:,0],p[:,1])
  take=(u>=-4)&(u<=173)&(v>=-7)&(v<=50)&(p[:,2]>1.37)
  res.append(np.column_stack((u[take],v[take],p[take,2],np.full(take.sum(),year))))
 return np.vstack(res)
def plot(p):
 W=1456;H=1104;u,v,z,yr=p.T;im=Image.new('RGB',(W,H),'#102127');d=ImageDraw.Draw(im)
 ft=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',13);bold=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',15)
 def scatter(top,vert,low,high,mask,title,colors=False):
  xx=lambda x:52+(x+2.5)*8
  yy=lambda y:top+8*(high-y)
  d.text((52,top-32),title,font=bold,fill='#deeee7')
  for x in range(0,171,5):
   d.line((xx(x),top,xx(x),yy(low)),fill='#2d4044' if not x%10 else '#203339')
   if not x%10:d.text((xx(x)-6,yy(low)+2),str(x),fill='#aabec2',font=ft)
  for y in range(0,high+1,5):
   if y<low:continue
   d.line((xx(-2),yy(y),xx(173),yy(y)),fill='#2d4044')
   d.text((27,yy(y)-8),str(y),font=ft,fill='#aabec2')
  ok=(u>=-2)&(u<173)&(vert>=low)&(vert<high)&mask
  for m,col in ([(z>=i,c) for i,c in zip([1,26,32,37,40,44,48,52],['#2d454b','#467886','#639bab','#93c9d0','#e5d4af','#faba68','#ed842e','#fff6d0'])] if colors else [(yr==2018,'#67b5cb'),(yr==2020,'#eab470')]):
   good=m&ok;d.point(list(zip(xx(u[good]),yy(vert[good]))),fill=col)
 scatter(41,v,-4,48,z>5.,'01   /   Roof plan     ·     Elevation AOD  (metres)',True)
 for j,c in enumerate(['#467886','#639bab','#93c9d0','#e5d4af','#faba68','#ed842e','#fff6d0']):d.rectangle([768+j*88,14,803+j*88,27],fill=c);d.text((806+j*88,12),'> '+str([26,32,37,40,44,48,52][j]),font=ft,fill='#deeee7')
 scatter(523,z,0,64,(v<23.12),'02   /   River front   ·   section v < 23.12 m   /   2018   +   2020')
 d.text((53,1072),'         Whitehall Court     /     National Liberal Club        ·        TQ3080      /      © Environment Agency copyright and/or database right 2018, 2020. All rights reserved.    OGL v3',fill='#aabec2',font=ft)
 im.save('docs/atlas/court.png')
def table(p):
 u,v,z,yr=p.T
 marks=[]
 q=p[(z>=34)&(v<46.1)&(v>-.66)&(u>0.)&(u<171.)]
 for t in q[np.argsort(-q[:,2])]:
  if all(math.hypot(t[0]-l[0],t[1]-l[1])>7.4 for l in marks):marks.append(t.tolist())
 out=dict(origin=O,yaw=a,rows=len(p),peaks=marks,provenance='National LIDAR Programme, TQ3080, 2018/2020. Highest readings, suppressed within 7.4 m.')
 Path('logs/court-survey.json').write_text(json.dumps(out,indent=1),encoding='utf8')
 for x,y,h,year in marks[:25]:print('%5.1f %4.1f %5.2f %d'%(x,y,h,year))
if __name__=='__main__':
 p=get_data();plot(p);table(p)
