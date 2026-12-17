import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Near-ground relief and matching swept-floor collision. Terrain mounds only above a verified exposed surface."""
from micrograde import *
from exterior import *
from finish import dress
from film_add import Package
from scout import geo
from math import atan2
def rise():
    d=np.load(GRID);t=np.load(HILLS)
    h=d['height'];ground=d['ground'];hills=t['rise'];green=t['border']
    p=Package('Commons',['Existing public realm survey, local elevations and the London.osm.pbf snapshot (OpenStreetMap contributors, ODbL).',
        'https://www.royalparks.org.uk/visit/parks/st-jamess-park/horse-guards-parade',
        'https://commons.wikimedia.org/wiki/File:Horse_Guards_Parade_2026-04-22.jpg',
        'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.505377%2C-0.12953&heading=99',
        'https://jubileegardens.org.uk/gallery/'])
    field=np.zeros_like(h)
    counts=[]
    for name,tag,mat,mark in [('garden','garden','Grass',0.),('parade','parade','Grass',88.)]:
        keep=t[tag]&(green>=.749)
        r=hills*keep
        # Constrain slopes on the small resolved ground cover. Sink the last row just below the old plane.
        u=minimum_filter(keep,3)
        s=keep&((r>.00009)|maximum_filter(r>.00009,3))
        s&=(maximum_filter(h,3)-minimum_filter(h,3))<.089
        v=s&(minimum_filter(s,3))
        dz=np.where(v,np.maximum(-.004,r-.0029),-.0041)
        for _ in range(3):dz=np.minimum(dz,minimum_filter(dz,3)+.025)
        i,j=np.nonzero(s)
        n=len(i)
        if not n:continue
        lookup=np.full(h.shape,-1,dtype='i')
        lookup[i,j]=np.arange(n,dtype='i')
        use=np.stack([lookup[i,j],lookup[i,j+1],lookup[i+1,j+1],lookup[i+1,j]],axis=1)
        flip=(i+j)%2!=0
        use[flip]=np.roll(use[flip],1,axis=1)
        f=use[:,[0,1,2,2,3,0]].reshape(-1,3)
        f=f[(f>=0).all(1)]
        pts=np.column_stack([AX[j],AX[i],h[i,j]+dz[i,j]]).astype('d')
        f=f[(np.max(dz[i,j][f],axis=1)>.0001)&(np.ptp(pts[f,2],axis=1)<.109)]
        ids,ip=np.unique(f,return_inverse=True)
        pts=pts[ids];f=ip.reshape(-1,3).astype('i');i=i[ids];j=j[ids]
        a=pts[f[:,1]]-pts[f[:,0]];b=pts[f[:,2]]-pts[f[:,0]]
        normals=np.zeros_like(pts)
        norm=np.cross(a,b)
        assert (norm[:,2]>0).all()
        for axis in range(3):np.add.at(normals,f[:,axis],norm)
        normals/=np.maximum(1.e-10,np.linalg.norm(normals,axis=1,keepdims=True))
        # Continuous UVs for the unchanged source grass tile + weathered matter in the new surface shader.
        uv=pts[:,[1,0]].copy()
        empty={'p':pts,'f':f,'nav':False,'m':np.full(len(f),(pk.palette[mat]['id']+.5)/512,'f'),
               'id':np.full(len(f),pk.groups['Fabric'],'u1'),'uv':uv[f].astype('f'),
               'n':np.rint(normals[f]*32767).astype('<i2'),'fabric':np.full(len(i),mark,'f')}
        title='Jubilee and west lawns' if tag=='garden' else 'Horse Guards compacted gravel'
        p.block(empty,np.zeros(3),0.,title,'Street',False)
        # A shared, indexed collision copy of the exact displaced surface.
        nav=dict(p=pts,f=f,nav=True,id=np.full(len(f),pk.groups['Walk'],'u1'))
        p.block(nav,np.zeros(3),0.,title+' top', 'Walk',False)
        field[i,j]=np.maximum(field[i,j],dz[i,j])
        info=(title,len(pts),len(f),np.round(np.percentile(dz[i,j],[2,50,98]),3).tolist(),round(float(np.min(normals[:,2])),3))
        counts.append(info);print(info)
    np.save(ROOT/'build/green/rising.npy',field)
    p.notes=['Quarter-metre resampling with an inward seam. Height changes are an interpretation of the observed wear, not LiDAR.',str(counts)]
    p.save()
if __name__=='__main__':rise()
