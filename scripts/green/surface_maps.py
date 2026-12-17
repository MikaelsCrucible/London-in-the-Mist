import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Assemble independently generated texture inventories without changing the base blender sources."""
from core import *
from hashlib import sha256
def register(*sets):
    base=read(ROOT/'build/textures.json')
    for name in sets:
        for k,v in read(ROOT/('build/green/'+name+'.json')).items():
            path=Path(v['file'])
            if not path.resolve().is_relative_to((ROOT/'build/textures').resolve()):raise ValueError(k)
            assert sha256(path.read_bytes()).hexdigest()==v['sha'],k
            print('Texture',k,v['mode'],v['sha'][:10])
            base[k]=v
    pk.write(ROOT/'build/textures.json',base,True)
if __name__=='__main__':register('GroundImages','SurveySite','TailorImages')
