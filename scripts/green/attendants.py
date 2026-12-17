import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Little movements at staffed counters cut from the existing London cast.
A spare negative range in UV2 signals a serving idle. All previous frame
references on the moving crowds stay positive and unchanged.
"""
from moving import MotionPack,transform
from scalpel import buf,mat
from cruise import trackdata
from cocinita import H,MKT
from courtlights import BAR
from undercroft import COFFEE,MIX,DOGS,BURGER,POP
def scanned(index,phase):
    data,_=trackdata()
    old=data['instances'][index]
    assert old['family']=='74'
    faces=buf(old['id'])
    p=faces['p'];f=faces['f']
    faces['id']=np.full(len(f),pk.groups['March'],'u1')
    nx,ny=np.rint((p[:,:2]+.5)*2048.).astype('i').T
    assert nx.min()>=0 and ny.min()>=0 and max(nx.max(),ny.max())<2048
    h=round((p[:,2].max()-1.55)*200)
    z=np.rint(p[:,2]*4095/(1.55+.005*h)).astype('i')
    assert 0<h<64 and min(z)>=0 and max(z)<4106 and 0<phase<16
    uv=np.asarray([nx*2048+ny,-(np.minimum(z,4095)*1024+h*16+phase+1)],'f').T
    assert (uv==np.rint(uv)).all()
    faces['motion']=uv/4194304.
    # The service smocks follow the projected scan. Transfer the folds and normals,
    # with an independent bib and two straps. Skin and hair never take a tint.
    x,y,z=(p/p[:,2].max()).T;y=np.abs(y)
    def soft(q,s=.009):return np.clip(.5+q/s,0.,1.)
    # Allow the original collar and shawl to extend through the seam. The
    # front pocket narrows above the waist and follows the underlying scan.
    shoulder=.814-np.clip(y-.076,0.,.064)*.235
    notch=np.clip(.057-y,0,.057)*(.87 if phase==12 else .526)
    shirt=soft(shoulder-notch-z,.044)*soft(z-.487,.054)
    shirt*=np.where((y>.086)&(z<.548),soft(z-.535,.063),1.)
    ztop=.742 if phase!=12 else .706
    line=.111-np.clip((z-.576)*.255,0,.042)
    bib=soft(z-.376)*soft(ztop-z)*soft(x-.011,.023)*soft(line-y,.018)
    strap=soft(z-.692)*soft(.816-z)*soft(x-.019,.022)*soft(.012-abs(y-(.051+.162*(z-ztop))),.017)
    tie=soft(.013-abs(z-.564))*soft(x+.041)*soft(.101-y)
    garment=shirt+(2.-shirt)*np.maximum(np.maximum(bib,strap),tie)
    # Store phase and garment material in a range excluded from walker dye masks.
    faces['fabric']=(-16.-phase-.25*garment).astype('f')
    g=pk.binary(faces,'Proto',False,False)
    assert g and not pk.dropped,pk.dropped
    print(index,phase,g,old['name'].split(' • ')[-1],int(round(p[:,2].max()*100)),len(f))
    return g,p
def staff():
    p=MotionPack('Shift',MKT+POP)
    for serial,(at,part,title,x,y,dz,ang,ph) in enumerate([
        (H,758,'Serving the food hatch',-.202,-.097,.267,-pi/2+.057,1),
        (BAR,763,'Left bar window',-2.117,-.164,.268,-pi/2+.224,8),
        (BAR,766,'Right bar window',2.532,-.221,.268,-pi/2-.243,5),
        (MIX,791,'Shaking drinks',-.124,-.155,.239,-pi/2-.165,9),
        (BURGER,771,'Truffle griddle',.813,-.067,.239,-pi/2-.057,2),
        (COFFEE,765,'Coffee window',-.019,-.151,.239,-pi/2+.108,12),
        (DOGS,763,'Hot dogs',-.371,-.143,.239,-pi/2+.203,6)]):
        h=at.child(title,x,y,dz,ang)
        g,points=scanned(part,ph)
        p.meshes[g]=pk.all_meshes[g]
        p.titles[g]=title
        p.protos[title]=([g],points)
        p.place(title,h,640+serial,66)
    p.notes.append('Seven staff behind real counters only. Shoulder and forearm motion, shifts of weight, head tilt and reaction to the visitor. No change to pedestrian routing.')
    p.write()
if __name__=='__main__':staff()
