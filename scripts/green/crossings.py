import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Input and logging for traversing the actual cooked entrances in both directions.
All approach coordinates are documentary offsets in the doorway frame.
"""
from doorframe import *
import re,math
def tour(which,interval=8.85,photos=True):
    rows=[]
    def add(s,item):rows.append(f'{t+s:.3f} {item}')
    seats={i.i:i for i in profiles()}
    for ix,j in enumerate(which):
        t=ix*interval;e=seats[j]
        a=e.h.world(0,e.y-2.13,e.outside+.01)*100
        angle=-math.degrees(e.h.a)%360
        add(0,f'at {a[1]:.2f} {a[0]:.2f} {a[2]:.2f} {angle:.4f} -4.9')
        add(.16,f'log Front{j}')
        if photos:add(.24,'shot '+str(6000+j*3))
        add(.404,'down E');add(.502,'up E')
        add(1.212,'log Frame'+str(j))
        if photos:add(1.24,'shot '+str(6001+j*3))
        add(1.317,'down W')
        add(3.82,'up W');add(4.115,'log Room'+str(j))
        if photos:add(4.188,'shot '+str(6002+j*3))
        add(4.36,f'face {(angle+180.)%360:.4f} -7.')
        add(4.469,'down W');add(6.737,'up W')
        add(6.981,'log Exit'+str(j))
        add(7.008,f'face {angle:.4f} -6.')
        add(7.153,'down E');add(7.269,'up E')
        add(8.631,'log Shut'+str(j))
    add(8.792,'end')
    return '\n'.join(rows)+'\n'
def collect(run):
    f=ROOT/'captures'/run/'engine.log';txt=f.read_text(encoding='utf-8-sig',errors='ignore')
    rec={}
    for a in re.finditer(r'THAMES_UNIT (Front|Frame|Room|Exit|Shut)(\d+) shop=(\d+) x=(-?[\d.]+) y=(-?[\d.]+) z=(-?[\d.]+).*?target=(-?\d+) progress=([\d.]+) requested=(\d+)',txt):
        tag,j,index,x,y,z,t,progress,open=a.groups()
        rec.setdefault(int(j),{})[tag]=dict(index=int(index),x=float(x),y=float(y),z=float(z),target=int(t),amount=float(progress),open=int(open))
    failures=[]
    for i,a in rec.items():
        if len(a)!=5:print('partial',i,list(a));failures.append(i);continue
        ok=a['Frame']['index']==i and a['Frame']['amount']>.984 and a['Room']['x']>65 and a['Room']['index']==i and a['Exit']['x']<-55. and not a['Shut']['open'] and a['Shut']['amount']<.015
        if not ok:failures.append(i)
        print(i,'ok' if ok else '!',*(int(a[tag]['x'])for tag in ('Front','Room','Exit')),a['Front']['target'],a['Frame']['amount'],a['Shut']['open'], 'z',*(int(a[tag]['z'])for tag in ('Front','Room','Exit')))
    print(run,'test',len(rec),'fail',failures)
    pk.write(f.parent/'threshold_report.json',dict(events=rec,failed=failures),True)
if __name__=='__main__':
    if sys.argv[1]=='log':
        for run in sys.argv[2:]:collect(run)
    else:
        ids=[int(i)for i in sys.argv[2:]]
        (ROOT/'build/green'/(sys.argv[1]+'.qa')).write_text(tour(ids or range(20)),encoding='ascii')
