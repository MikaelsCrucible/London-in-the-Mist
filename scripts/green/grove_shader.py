import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
back=ROOT/'stages/37-trees'
sur=Path('scripts/shaders/Surface.hlsl')
s=(back/sur).read_text(encoding='utf-8')
mark='// @Architecture'
assert s.count(mark)==1
(ROOT/sur).write_text(s.replace(mark,(ROOT/'scripts/green/Grove.hlsl').read_text(encoding='utf-8')+mark),encoding='utf-8')
forge=ROOT/'Thames/Source/ThamesForge/ForgeSurface.cpp'
q=forge.read_text(encoding='utf-8')
old='if(Is(TEXT("Solid")) || Is(TEXT("Fabric")) || Is(TEXT("Sash")) || Is(TEXT("Glass")))'
new=old[:-1]+' || Is(TEXT("Leaf")) || Is(TEXT("Bark")))'
assert q.count(old)+q.count(new)==1
forge.write_text(q.replace(old,new),encoding='utf-8')
