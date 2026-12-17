import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Contact driven gait. All lengths in metres. Store displacements in the existing
motion atlas without changing any of the walkers in the base population."""
from outfitter import *
from math import hypot
def spin(v,centre,t):
    w=np.array(v,'d')-centre
    x=w[:,0];z=w[:,2]
    w[:,0],w[:,2]=x*cos(t)+z*sin(t),-x*sin(t)+z*cos(t)
    return w+centre
def splat(p,w):
    return np.array(w)[:,None]*p
def torso(p,g,t,dz,dy):
    a=t*tau
    low=soft((1.458-p[:,2])/.521)
    yaw=np.cos(a)*(.095-.168*low)
    yaw*=1.-.693*soft((p[:,2]-1.5)/.126)
    # Contrapposto. The upper arm swing is independent of the body's small counterturn.
    x=p[:,0]*np.cos(yaw)-p[:,1]*np.sin(yaw)
    y=p[:,1]*np.cos(yaw)+p[:,0]*np.sin(yaw)
    z=p[:,2]
    v=np.stack((x,y,z),axis=1)
    v[:,0]+=soft((z-.941)/.649)*.019
    v[:,1]+=dy*(.72+.28*low)
    v[:,2]+=dz+.006*(1.-low)+.014*sin(a)*p[:,1]
    return v
def shoe(t):
    # Shoe angles are measured in the XZ plane from the ankle.
    # Constant horizontal speed throughout the planted phase, followed by a fast swing.
    if t<=.5:
        x=(.25-t)*(14./12.*1.27)
        pitch=-.162*soft((.127-t)/.127)+.421*soft((t-.347)/.153)
        clear=0.
    else:
        u=(t-.5)*2.
        x=-.37042+.74084*soft(u)-.096*sin(tau*u)
        pitch=.421*(1.-soft((u-.177)/.443))-.181*soft((u-.372)/.35)+.019*soft((u-.829)/.171)
        clear=(sin(pi*u)**1.6)*.077
    return x,pitch,clear
H0=.939;K0=.51;A0=.097
def leg(s,t,dz,dy,shoes,report):
    g=(t+(0 if s>0 else .5))%1
    a=tau*g
    x,pitch,lift=shoe(g)
    ankle0=np.array([-.016,s*.119,A0])
    v=spin(shoes,ankle0,pitch)
    ground=v[:,2].min()
    # Toe/heel rolling and a small arc outward to clear the standing foot.
    side=dy*.085+s*.011*max(0.,-sin(a))
    delta=np.array([x,side,.0015-ground+lift])
    ankle=ankle0+delta
    hip0=np.array([-.013,s*.095,H0])
    hip=hip0+np.array([.021*cos(a),dy,.006*sin(a)+dz])
    axis=ankle-hip;length=hypot(axis[0],axis[2])
    u=H0-K0;w=K0-A0
    mid=(u*u-w*w+length*length)/(2.*length)
    bend=sqrt(max(.00009,u*u-mid*mid))
    knee=hip+axis*(mid/length)+np.array([-axis[2],0.,axis[0]])*(bend/length)
    knee[1]+=s*.007
    top=atan2(hip[0]-knee[0],hip[2]-knee[2])
    bottom=atan2(knee[0]-ankle[0],knee[2]-ankle[2])
    report.append([g,s,length,bend,lift,x,pitch,knee[0],ankle[0],hip[2]])
    def bones(p):
        z=p[:,2]
        f=soft((z-K0+.074)/.148)
        u=spin(p,hip0,top)+(hip-hip0)
        k=spin(p,ankle0,bottom)+delta
        k+=splat(np.array([(knee-np.r_[ankle[0]+sin(bottom)*(K0-A0),ankle[1],ankle[2]+cos(bottom)*(K0-A0)])]*len(p)),np.clip((z-A0)/(K0-A0),0,1.))
        u[:,1]+=(knee[1]-hip[1]-.016*s)*(1.-soft((z-K0)/.438))
        return splat(u,f)+splat(k,1.-f)
    return v+delta,bones,knee,hip
def pose(p,j,t,report):
    a=t*tau
    dz=-.061+.037*(sin(a)**2)
    dy=.029*sin(a-.24)
    v=torso(p,j,t,dz,dy)
    knees={}
    for s in [1,-1]:
        k=j==arm(s);w=p[k]
        shoulder=np.array([.012,s*.215,1.414])
        arm1=spin(w,shoulder,s*.268*cos(a-.144))
        elbow=np.array([-.037,.289*s,1.129])
        wrist=spin(spin(w,elbow,-.093*(1.-s*cos(a-.16))*.5),shoulder,s*.268*cos(a-.144))
        arm1+=splat(wrist-arm1,soft((1.201-w[:,2])/.142))
        v[k]+=splat(arm1-w,soft((1.477-w[:,2])/.173))
        v[k,1]+=s*(.002+.008*(cos(a)**2))*soft((1.419-w[:,2])/.467)
        h=j==foot(s);q=j==lower(s)
        v[h],bones,knee,hip=leg(s,t,dz,dy,p[h],report)
        weight=soft((1.022-p[q,2])/.14)
        v[q]=splat(bones(p[q]),weight)+splat(v[q],1-weight)
        knees[s]=knee
    # Cloth follows each knee independently, with a soft transition across the
    # centre pleat. The back has a weaker pull and a second, delayed hem wave.
    q=(j==COAT)&(p[:,2]<1.023)
    w=p[q];x,y,z=w.T
    f=soft((y+.105)/.21)
    front=soft((x+.168)/.304)
    level=soft((1.023-z)/.514)
    for s,side in [(1,f),(-1,1.-f)]:
        shift=knees[s][0]
        strength=np.where(shift>=0,.78+.227*front,.381+.56*(1.-front))
        v[q,0]+=shift*side*strength*level
    v[q,0]+=(.037+.019*front)*level*(.66-.31*np.cos(2*a))
    v[q,1]+=(.038*np.sin(a*2.-9*y+16*z)-.022*np.sin(a))*level*level+.052*np.sign(y)*level*abs(cos(a))
    v[q,2]+=level**2*(.037+.028*np.cos(a*2.)+.015*np.sin(a-8*y))
    return v
def encode(p,j):
    report=[];plates=[];poses=14
    for k in range(poses):
        v=pose(p,j,k/poses,report)
        plates.append(v-p)
    print('legs hip-ankle m',np.round(np.percentile(np.asarray(report)[:,2],[0,50,100]),4))
    shifts=np.stack(plates,axis=1)
    assert np.isfinite(shifts).all()
    print('pose maximum excursion',np.round(np.max(np.abs(shifts),axis=(0,1)),3))
    return shifts[:,:,[1,0,2]]*100.
