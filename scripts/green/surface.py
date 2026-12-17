import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Idempotent include expansion, so other frontage code stays frozen."""
from core import *
old=(ROOT/'stages/32-original-light/scripts/shaders/Architecture.hlsl').read_text(encoding='utf8')
slot='\n}\n#endif'
assert old.rstrip().endswith(slot)
out=old.rstrip()[:-len(slot)]+'\n'+(ROOT/'scripts/green/Waterfront.hlsl').read_text(encoding='utf8')+(ROOT/'scripts/green/Joinery.hlsl').read_text(encoding='utf8')+(ROOT/'scripts/green/RainGarden.hlsl').read_text(encoding='utf8')+slot+'\n'+(ROOT/'scripts/green/Ripple.hlsl').read_text(encoding='utf8')
if (ROOT/'scripts/green/Tailor.hlsl').is_file():out+=(ROOT/'scripts/green/Tailor.hlsl').read_text(encoding='utf8')
if (ROOT/'scripts/green/Motor.hlsl').is_file():out+=(ROOT/'scripts/green/Motor.hlsl').read_text(encoding='utf8')
def insert(text,mark,name):
    assert text.count(mark)==1,mark
    return text.replace(mark,(ROOT/('scripts/green/'+name+'.hlsl')).read_text(encoding='utf8'))
out=insert(out,'            // GREEN_MUSTER','Muster')
out=insert(out,'            // GARDEN_SETTS','GardenPath')
(ROOT/'scripts/shaders/Architecture.hlsl').write_text(out,encoding='utf8')
