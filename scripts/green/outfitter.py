import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Shaped sleeves, soft calf gloves, tailored trousers and welted derby shoes."""
from mackintosh import *
def sleeve(m,s):
    # z, x, y, forward and lateral radius. The elbow sits a little behind the wrist.
    curve=[(.864,.018,.301,.046,.043),(.873,.018,.301,.051,.046),(.883,.017,.302,.053,.049),
           (.966,.001,.305,.051,.048),(1.01,-.009,.305,.059,.05),
           (1.051,-.019,.305,.054,.046),(1.097,-.031,.297,.061,.055),(1.122,-.037,.293,.065,.061),
           (1.14,-.038,.291,.061,.057),(1.177,-.037,.286,.068,.062),(1.208,-.033,.282,.069,.061),
           (1.297,-.006,.267,.066,.062),(1.374,.008,.245,.081,.067),
           (1.41,.019,.229,.079,.072),(1.45,.023,.209,.079,.068),(1.479,.029,.191,.059,.061),
           (1.492,.032,.164,.036,.046),(1.501,.035,.144,.012,.021)]
    def point(u,a,d=.0):
        z,x,y,w,r=u
        bend=.0051*cos(5*a+19*z)*sin(15*z)+.0026*cos(11*a-8*z)
        tension=.0037*sin(81*z+3.44*cos(a)+sin(1.75*a))*soft((1.402-z)/.23)
        elbow=.0042*sin(96*z+4.*sin(a+.8))*np.exp(-((z-1.133)**2)/.009)
        dr=d+bend+tension+elbow
        return np.array([x+(w+dr)*cos(a),s*(y+(r+dr)*sin(a)),z-.009*cos(a)*soft((.98-z)/.091)+.0093*sin(a)*soft((z-1.36)/.131)])
    with m.rig(arm(s)):
        t=loft_curve(curve,3)
        pts=[[point(u,a)for a in np.arange(31)*tau/31]for u in t]
        weave(m,pts,SHELL,flip=s<0)
        fac=PchipInterpolator([v[0]for v in curve],curve,axis=0)
        seam(m,pts[0],.0021,SEAM,True)
        seam(m,pts[1],.00076,THREAD,True)
        seam(m,[point(u,2.35,.0012)for u in t],.00146,SEAM)
        seam(m,[point(u,-1.367,.0013)for u in t[:-5]],.00112,SEAM)
        inner=[[point(u,a,-.005)for a in np.arange(31)*tau/31]for u in t[:8:3]]
        weave(m,inner,LINER,flip=s>0)
        weave(m,[inner[0],pts[0]],SEAM,flip=s<0)
        band=[[point(fac(z),a,.0043)for a in np.arange(27)*tau/27]for z in np.linspace(.904,.932,4)]
        drape(m,band,FRONT,s<0,True)
        tab=[[point(fac(z),a,.009)for a in np.linspace(.488+.11*abs(z-.916)/.011,2.53,18)]for z in np.linspace(.906,.932,4)]
        drape(m,tab,SHELL,s<0)
        button(m,point(fac(.918),1.114,.011),(.404,.895*s,.0),.008)
        for u in (1.685,1.99):
            v=point(fac(.918),u,.011)
            m.tube(v-[.004,0.,0.],v+[.004,0.,0.],.0016,HORN,7)
        gloves(m,s)
def gloves(m,s):
    def v(x,y,z):return np.array([x,y*s,z])
    def palm(rings):
        weave(m,[[v(x+w*cos(a),y+r*sin(a),z)for a in np.arange(19)*tau/19] for z,x,y,w,r in loft_curve(rings,2)],GLOVES,flip=s<0)
    palm([(.769,.043,.304,.022,.016),(.787,.042,.307,.036,.023),(.805,.034,.305,.042,.026),
        (.839,.031,.304,.04,.022),(.868,.021,.301,.032,.025),(.896,.018,.301,.033,.026)])
    for j in range(4):
        # A relaxed curled hand. Piped seams and overlapping knuckles interrupt the silhouette.
        x=.068-.0167*j;y=.302+.003*sin(j*1.05);z=.803-.0047*j
        ln=[.071,.076,.071,.055][j]
        r=[.0102,.0106,.01,.0086][j]
        pts=[v(x,y,z+.011),v(x+.002,y+.004,z-.01),v(x+.007,y+.003,z-.42*ln),v(x+.011,y-.008,z-.83*ln),v(x+.014,y-.021,z-ln)]
        line(m,pts,[r*.889,r*1.055,r,r*.91,r*.837],GLOVES,9,2)
        pearl(m,pts[-1],(.008,.008,.008),GLOVES,9,5)
        seam(m,[v[0:3]+[0,r*.959*s,0.]for v in pts],.00069,SOLEEDGE)
        seam(m,[v(x-.017,.328,.841),v(x-.009,.33,.82),v(x,.327,.801)],.0012,SOLEEDGE)
    thumb=[v(.047,.3,.849),v(.067,.296,.827),v(.084,.287,.808),v(.09,.27,.796),v(.087,.265,.783)]
    line(m,thumb,[.016,.015,.014,.0126,.0107],GLOVES,10,2)
    pearl(m,thumb[-1],(.01,.011,.011),GLOVES,10,6)
def trousers(m,s):
    guide=[
      (.118,-.014,.119,.05,.048),(.149,-.01,.117,.057,.048),(.157,-.007,.116,.061,.055),
      (.181,-.002,.115,.064,.052),(.199,-.016,.115,.056,.05),(.223,-.007,.115,.061,.056),
      (.284,-.014,.116,.064,.055),(.389,-.024,.115,.071,.063),(.46,-.011,.113,.069,.064),
      (.507,.001,.11,.073,.069),(.523,.006,.109,.075,.068),(.561,.003,.108,.077,.071),
      (.636,.003,.105,.081,.079),(.787,-.009,.102,.096,.089),(.871,-.011,.095,.102,.098),
      (.946,-.013,.089,.106,.093),(1.04,-.012,.081,.091,.087)]
    def leg(u,a,d=0.):
        z,x,y,w,r=u
        press=.0039*abs(cos(a))**24
        fold=.0042*cos(a*6.+sin(z*22.41))*sin(a*3.-z*6.1)
        creases=.0046*sin(z*97.+4.17*sin(a+.6))*np.exp(-((z-.491)/.08)**2)+.0056*sin(z*122.+3.21*cos(a))*np.exp(-((z-.197)/.055)**2)
        d+=press+fold+creases
        return [x+(w+d)*cos(a),s*(y+(r+d)*sin(a)),z+.013*cos(a)*soft((.286-z)/.116)]
    with m.rig(lower(s)):
        l=loft_curve(guide,3)
        rows=[[leg(u,a)for a in np.arange(26)*tau/26]for u in l]
        weave(m,rows,WOOL,flip=s<0)
        seam(m,rows[0],.0014,WOOL,True)
        seam(m,[leg(u,1.66,.0007)for u in l],.00115,INKSTITCH)
        seam(m,[leg(u,.01,.00035)for u in l],.00092,WOOL)
        weave(m,[[leg(u,a,-.012)for a in np.arange(26)*tau/26]for u in l[:8:2]],SOCK,flip=s>0)
        m.band(-.013,s*.118,.117,.045,.126,SOCK,18)
def derby(m,s):
    # A proper last. Profile has a toe spring, asymmetric ball and hollow waist.
    # stations x / lateral centre / halfwidth / sole / top.
    guide=[(-.109,.0,.008,.002,.071),(-.103,0.,.03,.001,.113),(-.076,0.,.046,.001,.125),
           (-.039,0.,.048,.002,.131),(-.012,0,.047,.012,.143),(.016,-.002,.044,.018,.15),
           (.06,-.005,.044,.013,.132),(.095,-.006,.051,.002,.095),(.134,-.006,.058,.001,.079),
           (.17,-.009,.053,.002,.07),(.197,-.014,.043,.006,.066),(.211,-.016,.029,.011,.056),(.216,-.017,.004,.016,.041)]
    stations=loft_curve(guide,3)
    def v(x,y,z):return np.array([x-.016,s*(y+.119),z])
    with m.rig(foot(s)):
        for layer,lowerLevel,upperLevel,fat,mat in [(0,0.,.014,.003,SOLE),(1,.013,.019,.004,SOLEEDGE),(2,.019,.023,.004,SOLELIGHT)]:
            def contour(u,fat=fat):
                x,c,w,z,_=u
                return [v(x,c+w+fat,z+upperLevel),v(x,c+w+fat,z+lowerLevel),v(x,c-w-fat,z+lowerLevel),v(x,c-w-fat,z+upperLevel)]
            q=[contour(u)for u in stations]
            weave(m,q,mat,flip=s>0,smooth=False)
            for j in (0,-1):weave(m,[[q[j][0],q[j][1]],[q[j][3],q[j][2]]],mat,False,(j==0)==(s>0))
        def upper(u,a,d=0.):
            x,c,w,z,t=u
            z+=.022
            return v(x,c+(w+d)*cos(a),z+(t-z+d)*max(0,sin(a))**.722)
        rows=[[upper(u,a)for a in np.linspace(0.,pi,20)]for u in stations]
        weave(m,rows,LEATHER,False,s<0)
        for j in [0,-1]:
            seam(m,[q[j]for q in rows],.0017,SOLELIGHT)
            seam(m,[q[j]+[0.,0.,-.0037] for q in rows],.00087,INKSTITCH)
        for j in [-1,0]:
            v0=np.array(rows[j])
            v1=v0.copy();v1[:,2]=.023+stations[j][3];v1[[0,-1],2]+=.0022
            weave(m,[v0,v1],LEATHER,False,(j==0)==(s>0))
        ax=PchipInterpolator([g[0]for g in guide],guide,axis=0)
        for x in [.126,.132]:
            seam(m,[upper(ax(x),a,.00083)for a in np.linspace(.13,pi-.13,23)],.0014,SOLEEDGE)
        for e in [-1,1]:
            for j in range(26):
                u=ax(-.094+j*.0026)
                q=upper(u,.135 if e>0 else pi-.135,.00076)
                pearl(m,q,(.00134,.00086,.00137),SOLE,5,3)
        for j in range(6):
            a=ax(.02+.012*j);b=ax(.032+.012*j)
            for t in [1.,-1.]:
                q=upper(a,pi/2+t*.453,.002)
                pearl(m,q,(.0034,.0034,.002),HORN,7,4)
                line(m,[q,upper((a+b)/2,pi/2,.004),upper(b,pi/2-t*.417,.002)],.00181,SOLELIGHT,5,2)
        for t in [-1.,1.]:
            seam(m,[upper(ax(x),pi/2+t*.492,.0024)for x in np.arange(.009,.105,.006)],.0022,SOLELIGHT)
        # A discreet pull loop and lace knot.
        seam(m,[v(-.102,0.,.103),v(-.111,.0,.126),v(-.096,0,.139),v(-.089,0.,.119)],.0028,SOLEEDGE)
        pearl(m,upper(ax(.03),pi/2,.006),(.009,.013,.005),SOLEEDGE,9,5)
def clothes(m):
    tailor(m)
    for s in (1,-1):
        sleeve(m,s);trousers(m,s);derby(m,s)
if __name__=='__main__':
    m=Suit();clothes(m)
    b,t,j=m.shapes()
    p=b['p'][b['f']]
    print('vertices, faces, degenerate',m.used,m.face,((np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])**2).sum(1)<1.e-20).sum(),np.bincount(j))
