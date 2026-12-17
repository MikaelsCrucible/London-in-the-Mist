import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Upstream Golden Jubilee footbridge, South Bank. Measurements match the 39
existing treads. Keep both authored centrelines and the route below the stair."""
from ornament import *
from kit import words,pane
import math
A=atan2(14.37350941,6.69498792)
H=Facing('Golden Jubilee south stair',(176.959,153.236,5.143),A)
RUN=15.8562491131
HIGH=6.703
R=HIGH/RUN
S='Nickel';F='Steel tubes';B='Black bronze';AQUA='Balcony glass';E='Dressed'
REF=['https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5052266%2C-0.1185767&heading=11',
     'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5052266%2C-0.1185767&heading=98',
     'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5052266%2C-0.1185767&heading=163',
     'June 2026 public panorama selected in the image history. South Bank landing. Contemporary rail details interpreted on existing survey treads.']
def glazing(m):
    for s in [-1,1]:
        y=s*2.026
        for k in range(13):
            x0=RUN*k/13+.011;x1=RUN*(k+1)/13-.011
            # Independent laminated panels extending below the stringers.
            def panel(lo,hi,off,mat):
                pts=[(x,y+s*off,x*R+z) for x,z in [(x0,lo),(x1,lo),(x1,hi),(x0,hi)]]
                tri=np.array([(0,1,2),(0,2,3)],'i')
                m.poly(pts,tri if s<0 else tri[:,::-1],mat)
            panel(-.193,.962,0.,AQUA)
            with m.coat('729b96'):
                for x in [x0,x1]:
                    m.tube((x,y,R*x-.194),(x,y,R*x+.958),.007,E,6)
                for z in [-.175,.938]:
                    m.tube((x0,y,R*x0+z),(x1,y,R*x1+z),.011,E,7)
            for x in [x0+.118,x1-.118]:
                for z in [.099,.835]:
                    u=x*R+z
                    m.tube((x,y-.124*s,u),(x,y+.023*s,u),.026,S,8)
                    m.tube((x,y-.006*s,u),(x,y+.009*s,u),.052,B,12)
                    m.tube((x,y+.01*s,u),(x,y+.024*s,u),.042,S,12,.036)
                    m.tube((x,y+.024*s,u),(x,y+.028*s,u),.012,B,7)
            if k%3==1:
                for j in range(9):
                    x=x0+.119+j*.119
                    m.tube((x,y-.004*s,R*x+.712),(x,y+.004*s,R*x+.712),.017,'Ivory',7)
        for z in [-.381,-.309,-.227]:
            m.tube((0.,y,z),(RUN,y,HIGH+z),.037,S,8)
        for z in [.806,1.084]:
            t=s*1.779
            thread(m,[(-.377,t,z-.249),(-.371,t,z-.036),(-.329,t,z),(.009,t,z),(RUN,t,HIGH+z),(RUN+.173,t,HIGH+z),(RUN+.222,t,HIGH+z-.044),(RUN+.222,t,HIGH+z-.207)],.033,S,10)
            for x in np.linspace(.1,RUN-.103,14):
                m.tube((x,t,x*R+z-.038),(x,s*1.938,x*R+z-.081),.017,S,7)
def divider(m,nav):
    # Centre rail set just off the old camera path. It splits a wide climbing
    # lane from a second descending lane. The full collision is separately swept.
    y=-.543
    for z in [.723,1.046]:
        thread(m,[(-.44,y,z-.222),(-.44,y,z-.061),(-.403,y,z-.011),(-.35,y,z),(.078,y,z+.029),(RUN,y,HIGH+z),(RUN+.336,y,HIGH+z),(RUN+.38,y,HIGH+z-.038),(RUN+.38,y,HIGH+z-.24)],.031,S,12)
    for j in range(0,39,3):
        x=RUN*(j+.511)/39;z=HIGH*(j+1)/39
        m.tube((x,y,z),(x,y,x*R+1.041),.036,S,11)
        m.band(x,y,z+.019,.089,.039,F,12,.071)
        for t in range(3):
            a=t*tau/3
            m.band(x+.066*cos(a),y+.066*sin(a),z+.039,.012,.008,S,6)
        if j%9==0:
            for dx in [-.051,.051]:
                m.tube((x+dx-.011,y,R*(x+dx-.011)+1.049),(x+dx+.011,y,R*(x+dx+.011)+1.049),.033,B,8)
    for x,z in [(-.44,0.),(RUN+.38,HIGH)]:
        m.tube((x,y,z),(x,y,z+.826),.031,S,10)
        m.band(x,y,z+.026,.078,.051,F,10)
    for j in range(-1,40):
        x=RUN*(j+.5)/39;z=max(0.,min(HIGH, x*R))
        nav.box((x,y,z+.46),(RUN/39+.001,.079,1.117),'Granite')
def warning(m):
    # Contrasting tactile bars on the approach and recessed anti-slip inlays.
    for j in range(39):
        x=RUN*j/39;z=(j+1)*HIGH/39
        for y in [.011,.032,.053]:
            m.box((x+y,0,z+.014),(.006,3.803,.005),B,.0014,shade=.115)
        if j in [0,1,37,38]:
            m.box((x+.078,.0,z+.012),(.033,3.83,.007),'Signal',.002)
    for z,x0 in [(-.009,-1.347),(HIGH-.007,RUN+.678)]:
        for j in range(9):
            x=x0+.04+.084*j
            for k in range(-4,5):
                y=.421*k
                with m.coat(['ac9e84','bca88a','ae9982'][(k+j//5)%3]):
                    m.box((x,y,z+.005),(.082,.417,.012),E,.003,shade=.026)
                    m.box((x,y,z+.011),(.049,.387,.018),E,.008)
def build(w):
    w.p.credit.extend(REF)
    w.p.notes.append('Golden Jubilee footbridge, upstream south approach. Glass fins with stainless point fixings and tactile bands. Optional dividing rail is 54.3 cm off the existing centreline to leave both original camera routes open.')
    m=Surface();nav=Module();glazing(m);divider(m,nav);warning(m)
    w.add(H,m,nav)
    for j,(eye,at,deg)in enumerate([((-5.918,1.273,1.691),(1.546,-.716,1.913),83),((-2.783,.546,1.673),(3.57,0.,2.671),77),((6.12,.037,4.316),(14.,.061,7.38),76),((14.376,.432,7.822),(2.,.154,1.966),81),((6.731,4.,1.627),(1.763,2.,1.664),67),((-.839,1.015,1.583),(.89,1.896,.845),63),((3.54,-3.81,1.63),(6.09,-2.06,3.181),68)]):
        for sky in [1,3] if j in [0,4] else [1]:w.cameras.append(H.view(7300+j,eye,at,deg,sky))
