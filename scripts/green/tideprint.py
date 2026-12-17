import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Small graphics drafted from shapes on layered vinyl behind the windows.
The dark shop itself is closed. No product is offered and there is no warp inside."""
from fascia import *
def waves(m,y,z,r,seed):
    g=Random(seed)
    for k in range(6):
        v=z-.118*k
        with m.coat(['647a84','536e7b','32515e','778787','3e5960','293e4a'][k]):
            q=[(-r+2*r*j/12,v+g.uniform(-.049,.051))for j in range(13)]
            pierce(m,q+[(r,v-.221),(-r,v-.221)],y-k*.001,.0,T)
    with m.coat('bcbdad'):
        for k in range(56):
            a=g.uniform(-r+.055,r-.06);h=g.uniform(z-.59,z+.015)
            m.box((a,y-.009,h),(g.uniform(.009,.079),.001,g.uniform(.002,.007)),T)
def cooler(m,y):
    with m.coat('294451'):
        pierce(m,[(-.29,.363),(-.257,.13),(.196,.163),(.28,.383)],y,.02,T)
    with basis(m,-.01,y-.014,.281,-.102,'y'):
        vertical(m,0.,0.,.11,.593,.029,.061,'eceddd',.009)
        sign(m,'YETI',.001,-.021,-.009,.243,.091,'d4e0da',0)
    with m.coat('cf532d'):
        pierce(m,[(-.31,.524),(-.29,.394),(.186,.472),(.255,.542)],y,.007,T)
def ketch(m,y,c):
    with m.coat(c):
        pierce(m,[(-.221,.792),(.247,.886),(.22,.792),(.086,.767),(-.192,.729)],y,.001,T)
    with m.coat('e2e4da'):
        m.tube((-.055,y,.778),(.09,y,1.641),.006,T,6)
        pierce(m,[(.086,1.62),(-.051,.899),(-.266,.832)],y-.001,.0,T)
        pierce(m,[(.096,1.58),(-.033,.883),(.259,.948)],y-.001,.0,T)
    with m.coat(c):
        pierce(m,[(.067,1.473),(.048,1.347),(.175,1.323),(.151,1.417)],y-.003,.0,T)
def snorkel(m,y):
    # A half-tone mask with a separate neoprene hood, tube and regulator.
    with m.coat('30353a'):
        disk(m,.02,y,1.34,.211,.265,T,24)
        pierce(m,[(-.249,1.206),(-.11,1.442),(.117,1.459),(.248,1.172),(.253,.404),(-.241,.492)],y,.0,T)
    with m.coat('cc4024'):
        for s in [-1,1]:
            pierce(m,[(s*.221,.63),(s*.209,1.209),(s*.135,1.153),(s*.159,.611)],y-.002,0.,T)
        thread(m,[(.21,y,1.39),(.233,y,1.71),(.197,y,1.82)],.013,T,6)
    with m.coat('bf9074'):disk(m,.017,y-.002,1.358,.145,.17,T)
    with m.coat('182e32'):
        for s in (-1,1):disk(m,.003+s*.072,y-.005,1.391,.098,.071,T)
        disk(m,-.001,y-.004,1.259,.056,.043,T)
    with m.coat('7fa6ac'):
        for s in (-1,1):disk(m,.003+s*.069,y-.008,1.398,.072,.049,T)
def transfer(m,cx,y,r,h,i,seed):
    with basis(m,cx,y,.025,scale=(r/.34,1,h/2.31)):
        if i in [0,5]:
            vertical(m,0.,0.,1.136,.69,.015,2.293,'283b4a' if i==0 else 'b64130')
            with basis(m,0.,-.021,1.171,pi*.5 if not i else -pi*.5,axis='y'):
                sign(m,'YETI' if not i else 'SAIL',0.,0.,0.,1.76,.503,'e3e8e1',0)
            return
        vertical(m,0.,0.,1.126,.694,.017,2.326,['86a2ac','bab0a7','ceccc6','425265','8f9e9c'][i%5])
        waves(m,-.016,.809,.338,seed)
        if i%4==1:
            snorkel(m,-.029);cooler(m,-.044)
        elif i%4==2:ketch(m,-.042,'df4722')
        elif i%4==3:cooler(m,-.038);ketch(m,-.036,'253044')
        else:
            snorkel(m,-.031)
            vertical(m,0.,-.049,.432,.676,.017,.212,'aa3226')
            sign(m,'DIVE',0.,-.061,.438,.451,.13,'eff1e2',0)
        sign(m,['OCEAN','YETI','MARINE','SAILING'][i%4],.0,-.05,1.983,.508,.094,'f4eee0',0)
        sign(m,'LONDON',.0,-.05,1.86,.298,.041,'f9eee0',1)
