"""Copy-on-write. Withdraw old restaurant furniture and one fictitious shop fascia."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from surgery import *
from instances import attach
def trim(q,lo,hi,eps=.0001):
    return boxmask(q,np.array(lo)-eps,np.array(hi)+eps).all(axis=1)
def old_kitchen(m,q,c,drop):
    # All three instances of the invented name, a dining room and a projecting awning.
    # The shared tile straddles other restaurants, the floor and RC slab stay.
    name=(m['m']==material('Lemon'))|(m['m']==material('Vellum'))
    food=trim(q,[-5.938,.139,.129],[5.934,8.074,3.64])
    top=trim(q,[-6.057,-3.43,2.28],[6.057,.019,3.964])
    label=trim(q,[-5.94,-.47,2.536],[5.94,.047,3.923])&name
    clear=trim(q,[-6.124,-.346,-.035],[6.124,.739,3.723])
    desk=trim(q,[-5.93,.047,.089],[5.93,1.911,3.66])
    facia=trim(q,[-6.187,-.51,2.455],[6.187,.531,3.942])
    street=trim(q,[-5.94,-7.58,-.1],[5.94,-.231,2.338])
    # One cafe stanchion intrudes into the left leaf of the replacement entrance.
    post=trim(q,[-.554,.332,-.083],[-.066,.808,3.854]) & (m['m']==material('Cladding'))
    drop |= food|top|label|clear|desk|facia|street|post
def green_awning(m,q,c,drop):
    # Rebuild the left-hand bay up to the original springing cornice.
    bounds=trim(q,[-5.64,-1.271,-.889],[5.665,.93,3.987])
    drop |= bounds & ((abs(c[:,0])<5.447)|(m['m']==material('Table green')))
    drop |= trim(q,[-5.62,-1.2,-.889],[5.62,2.538,3.868])&(abs(c[:,0])<5.409)&(c[:,1]>.37)
def keys(*tags):return {k for k in query(tags)if k.startswith('T_')}
def refit(p):
    c=Refit()
    h=terrace[3]
    c.alter(h,keys('RIVERSIDE   KITCHEN','RIVERSIDE  KITCHEN','Riverside Terrace'),[[-6.1,-7.7,-.1],[6.1,8.19,3.96]],'Royal Festival Hall bookshop',old_kitchen)
    c.alter(DERBY,keys('Derby Gate'),[[-5.65,-1.26,-.912],[5.65,2.578,3.977]],'Parliament St frosted frontage',green_awning)
    c.save(p)
    gone=[]
    for a,comp,t,v,labels in placed(h,[-5.99,-7.69,-.11],[5.99,8.19,3.86]):
        if not any(s.startswith(('RIVERSIDE','Bistro setting','Fold •','Londoner • coffee','House pour','PUSH','COFFEE','MENU','LUNCH','DESSERTS','STAFF','HOUSE SPECIALS','Stowed shade','Trough •'))for s in labels):continue
        assert not comp['proxy']
        gone.append(dict(actor=a['label'],mesh=comp['mesh'],transform=t,reason='RFH bookshop'))
    assert 130<len(gone)<190,len(gone)
    attach(p,gone)
    print('retired restaurant placements',len(gone))
if __name__=='__main__':refit('Books')
