import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Generate the guide from UTF-8 JSON without changing the first 32 location IDs.
A row stores the landing and camera. The visual pin has separate coordinates in waybill.py.
Check by default. Pass --write to publish before building Game and Editor."""
import json, math
from urllib.parse import urlsplit
def text(x):
    assert isinstance(x,str) and x.strip() and '\n' not in x
    return 'TEXT('+json.dumps(x,ensure_ascii=False)+')'
def row(a):
    assert len(a)==14 and (not a[7] or (urlsplit(a[7]).scheme=='https' and urlsplit(a[7]).hostname))
    assert all(math.isfinite(v)for v in a[8:]) and isinstance(a[8],int)
    assert permitted(np.array([a[9:11]])).all(),a[0]
    return ('        {'+','.join(map(text,a[:6]))+',\n            '+
            ','.join([text(a[6].replace(' ','%20')),(text(a[7]) if a[7] else 'TEXT("")'),*map(str,a[8:])])+'}')
def main(publish=False):
    home=Path(__file__).parent
    places=home/'places.json'
    rows=json.loads(places.read_text(encoding='utf8'))
    assert len(set(r[1]for r in rows))==len(rows)
    template=(home/'ThamesLocalGuide.h.in').read_text(encoding='utf8')
    header=template.replace('{ENTRIES}',',\n'.join(row(a)for a in rows))
    f=ROOT/'Thames/Source/Thames/ThamesLocalGuide.h'
    g=ROOT/'build/green/Nearby.json'
    if publish:
        f.write_text(header,encoding='utf8')
        g.write_bytes(places.read_bytes())
    assert header==f.read_text(encoding='utf8')
    assert rows==json.loads(g.read_text(encoding='utf8'))
    print(len(rows),'guide entries verified. First ID 32, last ID',31+len(rows))
if __name__=='__main__':main('--write'in sys.argv)
