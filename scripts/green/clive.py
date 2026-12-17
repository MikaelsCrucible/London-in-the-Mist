import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Public museum portal at the foot of Clive Steps, green survey."""
from exterior import *
from trim import clipping
BR='Tarnished copper'
def build():
    p=Package('Clive',['https://www.clasharchitects.co.uk/assets/Uploads/CWRPeter-Clashlo.pdf','https://www.iwm.org.uk/visits/churchill-war-rooms'])
    h=frame(2950)
    gone=[]
    strip(gone,[2947,2948,2949,2950,2951],'Remove the 6.3 m brick house mistaken for a bronze vestibule')
    # Restrict to vertices of the tiny entrance extrusion and recessed doorway.
    def own(g,F):
        p=np.array([[-2.86,3.21],[-2.85,0],[2.84,3.22],[2.85,0],[3.99,2.09],[3.43,1.05],[3.98,2.06],[2.80,1.39],[3.35,2.4]])
        return (np.linalg.norm(F[:,:,None,:2]-p[None,None,:,:],axis=3).min(2)<.031).all(1)
    cuts=list(clipping(h,'T_a75099',[-2.885,-.03,-2.636],[4.022,3.246,6.298],'Museum shell',None,own))
    m=Surface()
    clip=Module()
    m.box((.071,2.757,1.367),(5.842,.839,3.203),INK)
    m.box((0,1.562,-.062),(5.672,3.426,.267),'Scott granite',.011)
    m.box((.046,1.111,2.905),(5.47,2.68,.392),BR,.019)
    for x in [-2.276,-1.137,0,1.137,2.276]:
        m.panel(x,2.278,1.477,1.097,2.61,'Window',1660+int(x*7))
        m.box((x,1.206,2.692),(.059,2.232,.042),'Interior light')
    for s in [-1,1]:
        m.box((s*2.531,1.304,1.286),(.184,2.411,3.052),TEAK,.015)
        m.box((s*2.65,.916,1.403),(.096,1.763,2.873),BR,.014)
        for u in [1.594,2.107]:
            m.band(u*s,1.458,.606,.048,1.173,STEEL,11)
            m.band(u*s,1.458,1.172,.057,.06,BR,11)
    words(m,'MUSEUM',0,2.197,1.957,1.334,.193,PAPER)
    for i,x in enumerate([-1.974,-.657,.657,1.974]):
        y=-.206 if i in (0,3)else -.276
        pane(m,x,y,1.351,1.301,2.59,'Canopy panes')
        rim(m,x,y,1.351,1.325,2.598,.031,.042,INK)
        m.box((x,y, .068),(1.299,.063,.124),BR,.007)
        for s in (-1,1):
            for k in range(11):
                m.box((x+(k-5)*.113,y-.011,1.127+s*.186),(.034,.009,.034),PAPER)
    for x in [-.148,.148]:m.tube((x,-.331,.795),(x,-.331,1.447),.013,BR,10)
    # The cladding is folded around a deep chamfer. A gently asymmetric ridge
    # catches the overcast sky separately from the vertical burnished panels.
    def field(v,dye):
        with m.coat(dye):
            m.poly(v,np.array([[0,1,2],[0,2,3]],'i'),'Bridge blue')
    for s in (-1,1):
        u=[(2.53,-.354,-.241),(2.978,-.156,-.24),(3.066,.813,-.24),(3.834 if s==1 else 2.956,2.091,-.245),(2.939,3.183,-.24)]
        v=[(2.56,-.458,2.683),(2.885,-.253,3.24),(3.134,.836,3.406),(3.86 if s==1 else 2.922,2.108,3.53),(2.939,3.183,3.72)]
        u=np.array(u)*[s,1,1];v=np.array(v)*[s,1,1]
        for j in range(4):
            q=[u[j],u[j+1],v[j+1],v[j]]
            field(q if s>0 else q[::-1],['745443','634433','79543a','825a43'][j])
            m.tube(u[j],v[j],.013,BR,7);m.tube(v[j],v[j+1],.022,BR,8)
            m.tube(u[j]*.921+v[j]*.079,u[j+1]*.921+v[j+1]*.079,.046,BR,8)
            if j>0:
                clip.tube(u[j]+[0,0,.954],u[j+1]+[0,0,.954],.143,JET,7)
        field([(0,-.411,3.611),v[1],v[2],(0,1.23,3.793)][::s],'825c46')
        field([(0,1.23,3.793),v[2],v[3],(0,2.087,3.914)][::s],'886a51')
        field([(0,2.087,3.914),v[3],v[4],(0,3.188,3.731)][::s],'91674a')
        field([v[0],v[1],(0,-.411,3.611),(0,-.47,2.68)][::s],'6c4733')
    m.box((0,-.227,2.991),(5.676,.402,.723),BR,.011)
    with m.coat('574338'):m.box((0,-.554,2.974),(5.352,.262,.66),'Bridge blue',.017)
    words(m,'CHURCHILL WAR ROOMS',0,-.697,2.989,4.781,.254,IV,2)
    m.box((0,-.577,2.631),(5.087,.042,.013),'Interior light')
    for j in range(19):
        m.box(((j-9)*.266,-.556,2.679),(.005,.253,.064),BR)
    # Freestanding sign boards and accessible queuing space.
    for x,txt in [(-2.257,'TICKETS'),(2.268,'ENTRANCE')]:
        z=-x*.025
        m.box((x,-.91,z+.055),(.585,.443,.163),INK,.017)
        m.box((x,-.914,z+.786),(.146,.111,1.441),BR,.009)
        card(m,x,-1.042,z+1.344,.676,.944,[txt,'MUSEUM','CLIVE STEPS','LONDON'],Random(28),BR,INK,IV)
        clip.box((x,-.939,z+.832),(.635,.339,1.798),JET)
    clip.box((0,-.139,1.413),(5.765,.346,3.393),JET)
    for j in range(5):
        x=2.56+1.232*j;y=-1.652;z=-x*.023
        m.band(x,y,z+.031,.168,.157,INK,15,.106)
        m.band(x,y,z+.463,.026,.887,INK,10)
        m.band(x,y,z+.881,.053,.155,INK,12)
        m.band(x,y,z+.964,.046,.029,BR,11)
        if j:m.box((x-.616,y,z+.881),(1.216,.019,.058),INK,.006,rot=rotate(.023,'y'))
    clip.box((5.024,-1.65,.336),(4.947,.087,1.063),JET)
    h.add(p,m,'Blocks')
    collision(p,clip,h.p,h.a,h.name)
    warm(p,h,.017,.344,2.512,(0,1.973,1.12),118,62)
    for i in [-1,1]:warm(p,h,i*1.52,-.785,2.697,(i*2.15,-1.075,.938),44,45)
    p.notes=['Museum exterior only. Contemporary public glass vestibule, faceted bronze shell and visor. Dimensions approximate. Rear building not altered.']
    keep(p,gone);rc.attach(LAYER/'Clive.json',cuts)
if __name__=='__main__':build()
