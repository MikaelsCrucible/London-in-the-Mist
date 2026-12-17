import json
bad=json.load(open(ROOT/'logs/manualtest.json'))
for k,(name,rows) in enumerate(json.loads((ROOT/'build/tracks.json').read_text(encoding='utf8')).items(),1):
 for j,*_ in bad[str(k)]:
  s,x,y,z,dx,dy=rows[j][:6];p=V((x,y,z));d=V((dx,dy,0))
  found=[]
  for h in [.307,.709,1.077,1.682]:
   for off in (-.145,.145):
    q=p+V((-off*d.y,off*d.x,h))
    hit,normal,item,dist=ray(q,d,.315)
    if hit is not None:found.append((item,h,round(dist,2)))
  if found:print('PROBE',k,j,found[:1])
  else:print('PROBE',k,j,'not full')
