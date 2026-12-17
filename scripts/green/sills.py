import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""At an entrance, sample real collision height versus visible flooring at 5 to 25 cm increments."""
from threshold_survey import *
def cast(xy,v):
    det=v[:,1,:2]-v[:,0,:2];t=v[:,2,:2]-v[:,0,:2]
    d=det[:,0]*t[:,1]-det[:,1]*t[:,0]
    ok=abs(d)>.0000004
    v=v[ok];d=d[ok];t=t[ok];det=det[ok]
    out=[]
    for pt in xy:
        p=pt-v[:,0,:2]
        a=(p[:,0]*t[:,1]-p[:,1]*t[:,0])/d
        b=(p[:,1]*det[:,0]-p[:,0]*det[:,1])/d
        z=np.where((a>=-1.e-6)&(b>=-1.e-6)&(a+b<=1.00001),v[:,0,2]*(1.-a-b)+v[:,1,2]*a+v[:,2,2]*b,-9999.)
        out.append(max(np.max(np.where(z<.633,z,-9999.),initial=-9999.),-9.99))
    return np.array(out)
def read_sills(q,s):
    xs=[0.,-.33,.33];ys=[-1.7,-.8,-.4,-.25,-.1,.0,.1,.25,.47,.68,.94,1.21,1.7,2.17,2.76,3.32,4.,5.,6.]
    xy=np.array([(x,y)for x in xs for y in ys])
    heights={}
    for rec,d,a,ii in visible_boxes(s,q,[-.37,-1.71,-.85],[.37,6.04,.64]):
        if rec[1]not in ('Walk','Terraces','Monument','Street','Blocks','Detail'):continue
        u=cast(xy,a)
        if u.max()>-.98:heights[rec[4]]=u.reshape(3,-1)
    out=[]
    for na in [True,False]:
        a=[v for k,v in heights.items()if k.startswith('W_')==na]
        if a:out.append(np.max(a,axis=0))
        else:out.append(np.full((3,len(ys)),-9.99))
    return ys,out
if __name__=='__main__':
    q=StreetBook('skylark');a={}
    for s in green_shops():
        y,z=read_sills(q,s)
        a[s.idx]=np.round(np.array(z),4).tolist()
        print(s.idx,' '.join(str(j)if j!=-999 else '-'for j in np.round(z[0][0]*100).astype(int)))
    pk.write(ROOT/'build/green/sills.json',dict(y=y,h=a))
