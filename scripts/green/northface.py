import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Charing Cross, west landing. Ground floor before the old shop was completely stripped.
The small crew of bicycle racks at the north end shares a mesh with the imported
bridge, so the predicate must select the old concrete drums only, never the racks."""
from ironbridge import J
from ornament import *
from kit import pane,warm,rim
from cocinita import vertical,sign
from importlib import import_module
REFS=["https://www.google.com/maps/@51.5066751,-0.1223408,6a,90y,334.91h,94.87t/data=!3m7!1e1!3m5!1s8NY4puOEkA4ZZy0p-veF4A!2e0","https://www.google.com/maps/@51.5066751,-0.1223408,6a,90y,40.35h,94.38t/data=!3m7!1e1!3m5!1s8NY4puOEkA4ZZy0p-veF4A!2e0","https://www.google.com/maps/@51.5066642,-0.1227206,18a,90y,345h,93t/data=!3m7!1e1!3m5!1s_9-no5muIvGPcqj4B-HBvQ!2e0","https://www.google.com/maps/@51.5068082,-0.1231292,8a,75y,25.05h,85.86t/data=!3m7!1e1!3m5!1sb9zNm6tq_WzEWBdxTbuEEw!2e0","https://divernet.com/scuba-news/londons-ocean-leisure-store-closes/","https://www.allinlondon.co.uk/directory/sports-shops/113818-ocean-leisure"]
G=5.112
SOUTH=J.child('Station front • Northumberland Avenue',-34.32,7.877,G,angle=.014)
RIVER=J.child('Victoria Embankment • former Ocean Leisure',4.637,10.713,G,angle=pi*.5)
WEST=J.child('Embankment Place • east pavement',-34.42,42.417,G,angle=-pi*.5)
FORGE='Black bronze'; P='Portland'; T='Dressed'; V='Plate • shop'; L='Limestone grey'; F='Black label'
GREEN='153a37';OPAQUE='172322';DYE='363936';GLAZE='556061'
def drums(w):
    for ix,y in [(6,11.678),(6,39.71),(-42,12.77)]:
        def ispost(x,d,attrs,x0=ix,y0=y):
            r=np.linalg.norm(x[:,:,:2]-[x0,y0],axis=2)
            ok=np.min(np.abs(r[:,:,None]-np.array([1.874,2.33,2.469])),axis=2)<.012
            zz=np.array([-3.485,3.518,3.802,4.998,5.282,7.518,7.802,8.908,9.192,9.545])
            aligned=np.min(np.abs(x[:,:,2,None]-zz),axis=2)<.012
            return ok.all(1)&aligned.all(1)
        hit=0
        for rec,d,a,ii in w.each(J,[ix-2.66,y-2.68,2.],[ix+2.66,y+2.65,9.62],{'Monument','Walk'}):
            got=ispost(a,d,None)
            if not got.any():continue
            assert got.sum()==286,(ix,y,rec[4],got.sum())
            hit+=1
            w.c.cut(rec,J,[ix-2.55,y-2.55,-3.66],[ix+2.55,y+2.55,9.711],'Return three river drums to their land abutments',only=ispost)
        assert hit==2,(ix,y,hit)
    w.p.notes.append('Only the three former in-river drum meshes at the dry road/arcade landing have been exchanged for masonry and fluted piers. Matching both end radii and height protects adjacent cycle racks and the original deck.')
def build():
    w=Repair('Embankment','arcades')
    w.p.credit=REFS.copy();drums(w)
    for a in sys.argv[1:]:
        print(a,flush=True);import_module(a).build(w)
    w.save('LandingSurvey')
if __name__=='__main__':build()
