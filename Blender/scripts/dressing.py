# Stagger sizes, fabric dyes, weight shift and gaze among adjacent tourists.
palette={
 0:(.267,4.32,['816253','314258','755351']),1:(.317,2.17,['475a59','80332e','343b44']),
 5:(.418,5.83,['a45548','41658a','927441']),6:(.351,1.823,['455762','b95147','214f62']),
 7:(.528,7.888,['8c5e4f','544f41','4d6571']),8:(.42,3.21,['76515a','67735c','a76b43']),
 9:(.50,3.11,['384357','678064','94736e']),10:(.499,2.27,['373048','9e625a','3a5857']),
 11:(.301,2.13,['714b4f','635d42','394755']),13:(.429,2.14,['635444','943931','334f6a']),
 14:(.431,2.16,['435c5c','71613d','2b3953']),15:(.471,4.32,['4a3f55','514a3d','77373a'])}
def grade(source,i,tone,gaze):
 raw=body_arrays(cast[i])[0];q=raw/raw[:,2].max()
 p=body_arrays(source)[0]
 x,y,z=q.T
 hem,con,colors=palette[i]
 # Smooth head turn with anchor at lower neck. Ease coat shoulders slightly with it.
 weight=smooth((z-.763)/.129);a=gaze*(.139*smooth((z-.499)/.26)+weight)
 p0=p.copy()
 p0[:,0]=np.cos(a)*p[:,0]-np.sin(a)*p[:,1]
 p0[:,1]=np.sin(a)*p[:,0]+np.cos(a)*p[:,1]
 p0[:,0]+=(tone-1)*.037*np.tanh(y*30)*smooth((.519-z)/.364)
 p0[:,1]+=gaze*.049*smooth(z/.686)
 p0[:,0]+=.028*weight*(1 if tone%2 else -1)
 arm0=(np.abs(y)>.109)*smooth((.52-z)/.074)*smooth((z-.384)/.047)
 mask=smooth((z-hem+.014)/.041)*smooth((.864-z)/.051)*(1-arm0)
 if i in (0,5):mask=smooth((z-hem+.009)/.024)*smooth((.863-z)/.042)*(1-armw['arm'+str(i)]*smooth((.509-z)/.045))
 ma=overdye(source,'Wardrobe %02d.%d'%(i,tone),colors[tone],con,.913)
 me=source.data.copy();me.materials[0]=ma
 me.attributes.new('Fabric','FLOAT','POINT').data.foreach_set('value',np.asarray(mask,'f'))
 me.vertices.foreach_set('co',np.asarray(p0,'f').ravel());me.update()
 return ob('Londoner • %02d.%d'%(i,tone),me,parts)
def dresscrowd():
 rd=Random(8309)
 if stage>=11:
  # Distribute different silhouettes within each small group before varying the dyes.
  people_by_zone={};out={i:[] for i in palette};priority=Random(44123)
  for i in list(palette):
   key=(standing.get(i,cast[i]),GCAST)
   for p,r,h in batches.pop(key,[]):
    x,y,z=p;u,v=int(x//6),int(y//6)
    near=set(t for a in range(u-1,u+2) for b in range(v-1,v+2)
              for x0,y0,z0,t in people_by_zone.get((a,b),())
              if abs(z0-z)<1.48 and (x-x0)**2+(y-y0)**2<27)
    alternate=[q for q in palette if q not in near]
    j=priority.choice(alternate) if i in near and alternate else i
    out[j].append((p,r,h))
    people_by_zone.setdefault((u,v),[]).append((x,y,z,j))
  for i,group_people in out.items():
   batches[standing.get(i,cast[i]),GCAST].extend(group_people)
 for i in palette:
  source=standing.get(i,cast[i]);key=(source,GCAST)
  if key not in batches:continue
  options=[source]+[grade(source,i,k,a) for k,a in enumerate([-.472,.348,.661])]
  people=batches.pop(key)
  people.sort(key=lambda b:(floor(b[0][0]/12),floor(b[0][1]/12),*b[0][:2]))
  off=rd.randrange(4)
  for cnt,(p,r,h) in enumerate(people):
   sx=rd.uniform(.963,1.075)
   batches[options[(cnt+off)%4],GCAST].append((p,r,(h[0]*sx,h[1]*sx,h[2])))
dresscrowd()
log('Wardrobe • graded coats and torso / neck poses')

