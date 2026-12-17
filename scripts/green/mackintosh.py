import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Closely fitted raglan double-breasted everyday raincoat, open lapels, deep vent.
Coordinates in metres. Each garment is closed around the actual scanned collar."""
from wardrobe import *
# (elevation, forward centre, half-depth, width radius). Anterior and posterior
# lengths differ so the front naturally clears the knee.
LAYS=np.array([
(.555,.003,.176,.264),(.604,.002,.174,.258),(.742,.003,.17,.238),
(.873,.004,.168,.224),(.963,.009,.154,.207),(1.034,.014,.141,.181),
(1.086,.012,.142,.181),(1.154,.01,.146,.194),(1.27,.019,.149,.204),
(1.345,.023,.149,.215),(1.407,.023,.134,.218),(1.458,.031,.105,.204),
(1.483,.035,.089,.163),(1.505,.039,.08,.127),(1.526,.041,.071,.093)])
PROFILE=PchipInterpolator(LAYS[:,0],LAYS[:,1:],axis=0)
def base(z,a,d=0.):
    b,u,v=PROFILE(z)
    c=cos(a);s=sin(a)
    def cut(x):return x*abs(x+.0000001)**(-.164)
    ripple=(.0069*cos(10*a+.61*sin(13*z))+.0034*cos(21*a-1.2*z)+.009*sin(5*a+z*3.1))*soft((1.09-z)/.418)
    ripple+=.0038*cos(a*8.31+z*18.56)*soft((1.52-z)/.09)*soft((z-.737)/.183)
    ripple+=.0053*sin(z*86.7+4.1*sin(a*2.33))*np.exp(-((z-1.058)*10.)**2)
    ripple+=.0031*sin(z*51.+16.*cos(a))*np.exp(-((z-1.326)*11.)**2)
    if z<.92:ripple+=.0082*(.45*sin(17*a+z*.81)+.51*sin(12*a+z*.41))
    w=z+(.0151*c-.008+.004*sin(8.*a+1.4))*soft((.856-z)/.31)
    return np.array([b+cut(c)*(u+ripple+d),cut(s)*(v+ripple+d),w])
def fromside(z,y,d=.012):
    b,u,v=PROFILE(z)
    a=asin(float(np.clip(np.sign(y)*(abs(y)/v)**(1./.836),-.998,.998)))
    q=base(z,a,d)
    q[1]=y
    return q
def shell(m):
    z0=np.unique(np.r_[np.arange(.555,.974,.027),np.arange(.972,1.184,.013),np.arange(1.185,1.518,.016),1.526])
    rows=[];coords=[]
    for z in z0:
        # Coat fronts overlap below the break, separating into a V higher up.
        lap=.172*(1.-soft((z-1.238)/.075))
        front=.49*soft((z-1.271)/.243)-lap+.17*soft((.766-z)/.211)
        vent=.132*soft((.859-z)/.304)
        row=[]
        for s in [-1,1]:
            a=np.linspace(front,pi-vent,39)
            if s<0:a=a[::-1]
            row.append([base(z,s*t,(.005 if s==1 else -.002)*soft((.24-t)/.201))for t in a])
        rows.append(row)
    rows=np.array(rows)
    for i in [0,1]:
        part=rows[:,i]
        weave(m,part,SHELL,False)
        # Contrast lining is only present inside the skirt, front and neck.
        u=part[:-12:2].copy()
        u[:,:,0]=.956*u[:,:,0]+.001
        u[:,:,1]*=.965
        weave(m,u,LINER,False,True)
        weave(m,[part[0],u[0]],SEAM,False)
        seam(m,part[0],.0024,SEAM)
        seam(m,part[1],.00071,THREAD)
        for j in (0,-1):
            edge=part[:,j]
            b=edge.copy()
            b[:,0]*=.958;b[:,1]*=.96
            weave(m,[edge,b],SEAM,False,j==0)
            seam(m,edge,.00148,SEAM)
    for s in [-1,1]:
        seam(m,[base(z,s*(1.703+.05*sin(z*4.85)),.0017)for z in z0 if z<1.407],.00159,SEAM)
        seam(m,[base(z,s*(2.56-.08*cos(z*7.61)),.0024)for z in z0 if z<1.396],.00086,THREAD)
    # Storm shield follows the shoulders without a raised cape silhouette.
    rows=[]
    for t in np.linspace(0.,1.,9):
        row=[]
        for a in np.linspace(1.621,4.661,39):
            z=1.334+.164*t+.025*abs(sin(a))-.031*cos(2.*a)*(1.-t)
            row.append(base(z,a,.0065+.003*sin(t*pi)))
        rows.append(row)
    drape(m,rows,SHELL,close=False,hem=False)
    seam(m,rows[0],.00232,SEAM)
    seam(m,rows[1],.00081,THREAD)
    button(m,rows[1][19],[-1,0,.1],.0085)
    seam(m,[base(z,pi,.003)for z in np.arange(.871,1.325,.012)],.00137,SEAM)
def shirt(m):
    # Ribbed cashmere standing collar, visible in the open V.
    pts=[(1.224,.029,.105,.132),(1.32,.037,.12,.157),(1.402,.031,.128,.155),(1.486,.041,.096,.129),
         (1.519,.043,.082,.105),(1.552,.044,.083,.093),(1.566,.044,.084,.089),(1.582,.045,.081,.087),
         (1.588,.046,.078,.086),(1.591,.046,.074,.081),(1.584,.046,.067,.074)]
    def form(t,a,d=.0):
        z,b,r,w=t
        return [b+(r+d)*cos(a),(w+d)*sin(a),z+.003*sin(5*a+38.*z)-.007*cos(a)]
    weave(m,[[form(t,a)for a in np.arange(39)*tau/39]for t in loft_curve(pts,2)],KNIT)
    for i in range(-18,19):
        seam(m,[form(t,i*.11,.00043)for t in pts[3:-1]],.00087,INKSTITCH,sides=4)
    # Cover rear neckline over the shoulder fold.
    parts=[]
    for s in np.linspace(0,1,7):
        row=[]
        for a in np.linspace(.592,2*pi-.592,35):
            z=1.484+s*.094-.028*max(cos(a),.0)-.013*(1.+cos(a))
            x=.039+(.092+.021*(1.-s))*cos(a)
            y=(.115+.027*(1-s))*sin(a)
            row.append((x,y,z))
        parts.append(row)
    drape(m,parts,SHELL,False,False)
    for s in (-1,1):
        # A structured notched lapel, with a turned-under collar tip.
        pieces=[
           [(1.254,.033,.046,.018,.014),(1.289,.022,.076,.014,.021),(1.346,.041,.139,.021,.016),
            (1.391,.059,.161,.024,.017),(1.436,.073,.169,.022,.021),(1.465,.083,.143,.018,.018)],
           [(1.41,.12,.151,.044,.045),(1.462,.081,.133,.041,.04),
            (1.493,.08,.117,.038,.03),(1.531,.058,.109,.027,.025),(1.548,.057,.092,.019,.015)]]
        for num,guide in enumerate(pieces):
            v=[]
            for z,a,b,d,e in loft_curve(guide,3):
                row=[]
                for t in np.linspace(0.,1.,6):
                    q=fromside(min(z,1.523),s*(a+t*(b-a)),d*(1.-t)+t*e+.0047*sin(t*pi))
                    q[0]-=max(0.,z-1.47)*(.42+.277*t)
                    q[2]=z
                    if num==0:q[2]-=t*.022*soft((z-1.417)/.048)
                    row.append(q)
                v.append(row)
            drape(m,v,SHELL,flip=s<0)
            seam(m,[np.asarray(x[-2])+[.001,0.,0.]for x in v],.00066,THREAD)
    # Cloth below the V, facing away from camera if the fronts open up.
    v=[[fromside(z,y,-.028)for y in np.linspace(-.143,.143,14)]for z in np.linspace(1.215,1.46,10)]
    weave(m,v,KNIT,False)
def belt(m):
    # Low contrast tonal belt and leather covered rectangular buckle.
    def skin(a,d=0.,z=0.):
        return base(1.054+z+.0041*sin(2.*a-.25),a,.014+d)
    v=[[skin(a,0,z)for a in np.arange(63)*tau/63]for z in np.linspace(-.026,.026,6)]
    drape(m,v,FRONT,close=True)
    for z in [-.021,.021]:seam(m,[skin(a,.001,z)for a in np.arange(63)*tau/63],.00068,THREAD,True)
    for a in [-2.44,-1.36,-.601,.667,1.432,2.51]:
        v=[[skin(a+u,d,z)for u in np.linspace(-.042,.042,4)]for d,z in [(-.013,-.041),(.002,-.034),(.005,-.029),(.005,.029),(.002,.033),(-.013,.042)]]
        drape(m,v,SHELL,hem=False)
    q=skin(.0,.009)
    # Filleted frame, bar and tongue. The short end sits over the right hip.
    def rect(ry,rz,r):
        return [q+[0.,s*(ry-r)+r*cos(a),t*(rz-r)+r*sin(a)]for s,t,a0 in [(1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)]for a in np.linspace(a0,a0+pi/2,5)]
    seam(m,rect(.047,.032,.007),.0041,BUCKLE,True,7)
    m.tube(q+[0.,.009,-.029],q+[0.,.009,.029],.0039,BUCKLE,9)
    m.tube(q+[.002,.009,0],q+[.006,-.046,.002],.0024,BUCKLE,7)
    v=[[skin(a,.007,z)for a in np.linspace(.056,.92+.12*(1.-abs(z)/.02),18)]for z in np.linspace(-.019,.019,5)]
    drape(m,v,SHELL,hem=True)
    for a in [.349,.456,.563]:
        q=skin(a,.009,.0)
        pearl(m,q,(.002,.0029,.0027),HORN,8,4)
def hardware(m):
    for s in [-1,1]:
        for z in [.806,.959,1.145,1.292]:
            y=s*(.09+.042*(z-1.04))
            b=fromside(z,y,.005)
            button(m,b,(.891,.421*s,.061),.0117)
            # Buttonhole lies below the actual button on the fly.
            line(m,[fromside(z-.001,s*(abs(y)+t),.002)for t in (-.01,.0,.018)],.0012,INKSTITCH,k=2)
        pocket=[]
        for t in np.linspace(0,1,12):
            y=.126+.063*t;z=.848+.149*t
            # Inclined welt openings avoid an artificial rectangular patch.
            pocket.append([fromside(z-.009*u,s*(y+.015*u),.008+.004*cos(u*pi/2))for u in np.linspace(-1.,1.,5)])
        drape(m,pocket,FRONT,s<0,hem=False)
        seam(m,[q[0] for q in pocket],.0023,INKSTITCH)
        seam(m,[q[-1] for q in pocket],.00145,SEAM)
        # Raglan from collar to underarm.
        for a in [1.01,2.19]:
            seam(m,[base(z,s*(a+.1*sin(17*z)),.003)for z in np.linspace(1.364,1.506,19)],.00182,SEAM)
def tailor(m):
    shell(m);shirt(m);belt(m);hardware(m)
