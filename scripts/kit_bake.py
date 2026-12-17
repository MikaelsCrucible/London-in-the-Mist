"""Pre-bake reproducible TMS4 kits while district modelling continues."""
import sys,itertools,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pack as pk
from workshop import *
import retail
def build(arr):
    for g in arr:
        if isinstance(g,tuple):build(g)
        else:pk.binary(g,'Proto',True,False)
def public():
    for fn,n in [(office_entry,4),(doorstep,8),(gutter,3),(rainhead,3),(shoe,1),(coping,8),(corbel,2),(plinth,8),(stack,4),(juliet,2),(retail.shop,24),(retail.canopy,24),(retail.pendant,24)]:
        build(fn(k)for k in range(n))
    build(address(str(i))for i in range(1,101))
def finish():
    g=pk.R/'build'/'grid';g.mkdir(exist_ok=True)
    meshes=[dict(m,ordinal=i)for i,m in enumerate(pk.all_meshes.values())]
    pk.write(g/'geometry.json',dict(meshes=meshes))
    print(len(meshes),'meshes',sum(m['triangles']for m in meshes),'unique triangles',flush=True)
if __name__=='__main__':
    if 'units'in sys.argv:
        import bricks
        bricks.bake()
    elif 'borough'in sys.argv:
        from terraces import borough_kits
        borough_kits()
    else:public()
    finish()
