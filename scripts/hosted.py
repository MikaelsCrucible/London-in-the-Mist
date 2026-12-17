"""Map tenancies digitised inside a larger building to the exterior wall.
A measured commercial polygon may be a unit in a shopping block. In that
case the overlapping volume cannot be allowed to fill the display recess or
cut off a door. These registrations are reviewed against projected extents
and the input feature is retained in the unit ledger. Metres, EPSG:27700.
"""
from pathlib import Path
import sys,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from address_book import R,A,load
import pack as pk
D=R/'build/fabric'
# Only the visually coincident nested footprints. Exclude the modelled
# inner courts, landmarks and the distinctly taller overbuilds.
LINK={1504:1496,2918:2919,3164:3098,3165:3098,3166:3098,3167:3098,
      3168:3098,3169:3098,3176:3103,3217:3173,3218:3162,3219:3102,
      3222:3117,4139:4126,4147:4148,4668:4666,4895:4894,4896:4894,
      4941:4527,5034:5006,5035:4978,5144:5098,5145:5140,5803:5809,
      5979:5832,6156:5822,6163:5822,6909:6761,7033:7435,7139:7141,
      7145:7147,7189:7076,7497:7498,7544:7545,7561:7372,7854:7657,
      8109:7961,8266:8270,8271:8245,8822:8784,8948:8910,8990:8956,
      9195:9196,10024:9196}
# The footprint of the pub crosses a chamfered corner. The main door of
# the real unit is on that chamfer. The marked node corroborates the fit.
MOUNT={10384:10330,23019:22408,23088:22442,23378:23038,23382:22975,23390:22439,23415:22569,23419:22577,
       29660:29566,29707:29717,34762:34757,34766:34757,35053:32305,35791:35576,
       36449:36161,36450:36162,36453:36429,40686:40732,41801:40917,42824:40811,42830:40818,
       42880:40818,49255:51791,49991:50004,50022:50031,50261:49515,52283:52289,52604:52612,
       54263:53300,56946:56964,56974:56792,60267:60059,60268:60060,60924:60733,61187:60980,
       62339:62351,66723:62351}
PUB='https://westminster.moderngov.co.uk/mgAi.aspx?ID=13748'
def protected():
    import shapely as sh
    Q=load(A/'subjects.json')
    walls=np.load(D/'walls.npy')
    def ring(k):
        a=Q[k];assert a['closed'] and not a['central']
        return sh.Polygon(walls[a['first']:a['end'],:2]).buffer(0.)
    count=0
    for k,g in LINK.items():
        u=ring(k);v=ring(g)
        pct=u.intersection(v).area/u.area
        assert pct>.915,(k,g,pct)
        count+=1
    return count
def hide():
    # Face indices are in the unchanged exported structural mesh.
    # Abide by the same decision in rendered, HLOD and collision pieces.
    Q=load(A/'subjects.json')
    walls=np.load(D/'walls.npy')
    masks=collections.defaultdict(set)
    for k in LINK:
        q=Q[k]
        assert not q['central'] and q['closed']
        for j in range(q['first'],q['end']):
            masks[int(walls[j,6])].add(int(walls[j,8]))
    return masks
def omit(groups,faces,rows):
    if not rows:return np.zeros(len(faces),bool)
    take=groups[faces[list(rows),0]]
    assert min(take)>=0
    return np.isin(groups[faces[:,0]],take)
def reconcile(w,x):
    import csv
    protected()
    for k in LINK:
        q=w.Q[k]
        x.active[q['first']:q['end']]=False
    def project(i,j,u):
        return float(np.dot(x.p[i]+x.t[i]*u-x.p[j],x.t[j]))
    records=[]
    doors=collections.defaultdict(list)
    for key,nodes in w.data['portals'].items():
        i=int(key);src=int(x.wing[i])
        if src not in LINK:doors[key].extend(nodes);continue
        j=MOUNT[i];assert x.wing[j]==LINK[src]
        for row in nodes:
            before=row['u']
            row['u']=round(min(x.L[j]-.069,max(.069,project(i,j,row['u']))),4)
            row['projection']=row['u']
            row['i']=j;doors[str(j)].append(row)
            records.append([row['id'],i,before,'',j,row['u'],'','projected entrance node'])
    w.data['portals']=dict(doors)
    edited=[]
    # The earlier bank polygon at 10 Berkeley Square is the restaurant
    # location. 8 and 10 are different tenancies, with distinct doors.
    former=w.unit['w211547724']
    for row in w.data['entries']:
        key=row['id'];i=row['i'];g=row['wing'];j=i
        l,r=row['s'],row['e'];reason=''
        if key=='w211547724':
            records.append([key,i,l,r,i,'','','earlier tenant at 10. '+PUB])
            continue
        if g in LINK:
            j=MOUNT[i];target=LINK[g]
            assert x.wing[j]==target,(g,i,j)
            l2=round(max(0.,project(i,j,l)),3)
            r2=round(min(x.L[j],project(i,j,r)),3)
            if i==23415:
                l2=0.;r2=round(float(x.L[j]),3)
                row['door']='n7617785706';row['du']=1.733
                row['links'].append('https://www.openstreetmap.org/node/7617785706')
            elif row['du']is not None:
                row['du']=round(max(l2+.021,min(r2-.021,project(i,j,row['du']))),4)
            assert r2-l2>1.51,(i,j,key,l2,r2)
            row.update(s=float(l2),e=float(r2),wing=target,i=j,primary=w.Q[target]['osm'])
            row['evidence'].append('nested shop in same outer shell')
            reason='shop area on host building'
            if g==7033:
                row['links'].append('https://senturion.world/contact')
                row['sign']='Senturion'
            if g==7145:row['links'].append('https://www.chestnutbakery.com/')
        elif key=='n7787387486':
            row.update(s=former['s'],e=former['e'],sign='Amazónico',shape='unit_edge')
            row['links'].extend(['https://www.amazonicorestaurant.com/london/contact/',PUB,'https://www.squaremeal.co.uk/restaurants/amazonico_13625'])
            row['evidence'].append('address and previous bank footprint at 10')
            reason='Amazónico, 10 Berkeley Square'
        for a in ('du','s','e'):
            if row[a] is not None:row[a]=float(row[a])
        if reason:
            row['u']=round((row['s']+row['e'])*.5,4)
            records.append([key,i,l,r,j,row['s'],row['e'],reason])
        edited.append(row)
    edited.sort(key=lambda r:(r['i'],r['s']))
    for v,r in zip(edited,edited[1:]):
        if r['i']!=v['i'] or r['s']>=v['e']:continue
        assert v['e']-r['s']<.52,(r['i'],v['id'],r['id'],v['e'],r['s'])
        # Keep the independently measured boundary; constrain the fitted POI.
        line=r['s'] if r['shape']=='unit_edge' and v['shape']!='unit_edge' else v['e']
        v['e']=r['s']=line
    w.data['entries']=edited
    w.unit={v['id']:v for v in edited}
    w.hosted=set(LINK)
    w.stats['nestedCommercialShells']=len(LINK)
    w.stats['nestedMatches']=len(records)
    with (pk.root/'unit_corrections.csv').open('w',newline='',encoding='utf-8-sig')as fd:
        m=csv.writer(fd)
        m.writerow(('input id','previous wall','start','end','new wall','start','end','review'))
        m.writerows(records)
if __name__=='__main__':print('Overlaps verified',protected())
