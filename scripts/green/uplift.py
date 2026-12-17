import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
"""Step-free route at the upstream Jubilee Bridge landing.
Unlike the downstream lift it has two landings, on opposite sides. The
independent mechanisms can be summoned after a player travels via the stairs."""
from liftwork import *
from ironbridge import J
from kit import warm
UP=J.child('Jubilee Bridge • upstream lift',326.320,.032,5.113)
VIEW=["https://www.google.com/maps/@51.5052514,-0.1184819,10a,75y,66.65h,90t/data=!3m7!1e1!3m5!1sNY5EZNMcozFIYzkRfMFuzw!2e0","https://www.google.com/maps/@51.5051089,-0.1185172,7a,75y,282.49h,90t/data=!3m7!1e1!3m5!1s8qWS4neL98wb9YYQ2ppptw!2e0","https://www.google.com/maps/@51.5051089,-0.1185172,7a,75y,19.98h,90t/data=!3m7!1e1!3m5!1s8qWS4neL98wb9YYQ2ppptw!2e0"]
def lift(w,p,at,idbase,levels):
    m=Surface();c=Module()
    for i,(name,z,a,k) in sorted(levels.items()):
        with basis(m,.0,.0,.0,a):screen(m,i,name,levels)
        h=at.child(name,z=z,angle=a)
        warm(w.p,h,.0,-1.642,2.696,(0.,-2.363,1.207),83,65,(.798,.939,1.0))
    for a in [0.,pi]:
        with basis(m,.0,.0,.0,a):
            screen(m,-1,'spandrel')
            for x in [-1.151,1.151]:
                for z in [.498,4.176,7.596]:
                    m.box((x,-1.369,z),(.173,.115,.231),N,.012)
    for z,h,wide,metal in [(-.037,.14,2.806,STEEL),(9.862,.151,2.837,STEEL),(9.99,.112,2.92,N),(10.101,.1,2.817,IRON)]:
        m.box((0.,0.,z),(wide,wide,h),metal,.023)
    for x in [-1.26,1.26]:
        for y in [-1.263,1.263]:
            m.band(x,y,10.111,.082,.154,STEEL,10)
    c.box((.0,.0,4.979),(2.814,2.814,10.394),N)
    w.add(at,m,c)
    m=Surface();cabin(m,True)
    p.define('Express car',m)
    p.place('Express car',at,idbase,108)
    for inner in range(2):
        m=Surface();door(m,inner==1)
        title='Lift • '+('inner'if inner else 'outer')
        p.define(title,m)
        for i,(name,z,a,code) in sorted(levels.items()):
            h=at.child(name,z=.0 if inner else z,angle=a)
            for k in range(2):
                p.place(title,h.child(name+' panel',x=(k-.5)*.558),idbase+1+6*inner+2*i+k,108)
def shade(m,c):
    # Slim rolled edge and transverse I-beams at the upper stop. Four sides
    # are open, no end panel over the outermost step or across a cycle hoop.
    for y in [-2.413,2.285]:
        m.box((322.731,y,11.367),(4.741,.169,.726),WHITE,.029)
        m.box((322.737,y,11.734),(4.768,.201,.085),N,.009)
        for j,x in enumerate([321.171,324.541]):
            if y<0 and j:continue
            m.band(x,y,13.137,.067,2.932,WHITE,12)
            m.band(x,y,11.856,.145,.243,STEEL,10,.091)
            m.band(x,y,14.46,.107,.16,N,12)
            c.band(x,y,13.17,.076,2.948,N,10)
        m.box((322.841,y,14.602),(5.789,.127,.203),WHITE,.019)
        for z in [14.492,14.719]:m.box((322.834,y,z),(5.79,.191,.044),N,.006)
    for j in range(6):
        x=319.985+j*1.127
        # Pitched laminated blue-green glass with a ridge and open gutter.
        def curve(t):
            return -.063+2.52*t,14.68+.33*(1.-t*t)
        for s in [-1,1]:
            samples=[curve(i*s/7)for i in range(8)]
            line=[(x,y,z)for y,z in samples]
            thread(m,line,.063,WHITE,8)
            if j==5:continue
            for k in range(7):
                a,z=samples[k];b,u=samples[k+1]
                pts=[(x+.016,a,z),(x+1.111,a,z),(x+1.111,b,u),(x+.016,b,u)]
                ix=np.array([[0,1,2],[0,2,3]],'i')
                m.poly(pts,ix if s>0 else ix[:,::-1],'Atrium glass')
                if k==0:
                    for d in [-.097,.097]:
                        m.box((x+.563,a+d,z-.071),(1.121,.022,.063),N,.004)
            if j%2==0:
                m.box((x+.564,s*1.769,14.637),(.951,.098,.069),STEEL,.012)
                m.box((x+.564,s*1.769,14.591),(.866,.066,.023),'Canopy light',.004)
    for x in [320.419,324.923]:
        m.box((x,-.037,11.021),(.234,4.903,.241),WHITE,.021)
        for s in [-1,1]:
            m.tube((x,.023,10.33),(x,s*2.319,11.04),.093,WHITE,9,.137)
        m.box((x,-.031,10.384),(.253,.515,.323),STEEL,.021)
    # Existing wall beneath the deck has the cycle stands. Place the
    # end supports beyond their full length and keep the path between them.
    for x,y in [(324.712,-1.221),(320.714,1.717)]:
        m.band(x,y,8.106,.168,5.966,'Cladding',16,.197)
        m.band(x,y,5.331,.281,.478,'Granite',13,.25)
        c.band(x,y,8.04,.206,6.204,STEEL,10)
        for s in [-1,1]:
            m.tube((x,y,9.846),(x,y+.62*s,10.996),.091,WHITE,9,.108)
        for z in [5.583,10.898]:m.band(x,y,z,.21,.083,N,12)
    # Extra glass return along the eastern and north edges. Preserve the
    # public exit facing down the long axis of the bridge.
    for x,y,a,length in [(324.88,1.839,pi*.5,1.119),(324.88,-1.812,pi*.5,.986),(322.759,2.279,.0,4.167)]:
        with basis(m,x,y,11.83,a),basis(c,x,y,11.83,a):
            s=length*.5
            m.box((.0,0.,1.112),(length+.035,.083,.067),N,.014)
            m.box((.0,0.,.049),(length+.019,.083,.151),STEEL,.009)
            for v in np.linspace(-s,s,max(2,round(length/.891)+1)):
                m.box((v,0.,.557),(.047,.067,1.116),STEEL,.009)
            pane(m,-s,s,.0,.113,1.104,'Balcony glass')
            c.box((.0,.0,.551),(length,.071,1.104),N)
def build(w):
    w.p.credit+=VIEW
    m=Surface();c=Module();shade(m,c)
    w.add(J,m,c)
    p=MotionPack('UpperLift',VIEW)
    levels={0:("QUEEN'S WALK",.0,pi*.5,'G'),2:('JUBILEE BRIDGE',6.725,-pi*.5,'2')}
    lift(w,p,UP,720,levels)
    p.notes.append('The London Eye side serves the bridge and the Queen’s Walk only, no terrace stop. Two-sided lobby and cabin leaves track actual car height.')
    p.write()
    for j,(xyz,aim,f) in enumerate([((333.561,-3.553,6.724),(324.3,-.066,9.777),78),((326.331,-12.239,6.724),(324.,-.457,10.117),75),((321.403,.35,13.493),(325.131,.17,13.381),78),((328.992,.342,6.753),(327.411,-.186,6.47),75),((314.827,.786,13.488),(326.207,1.03,13.5),74),((320.733,-4.811,12.52),(323.,-.173,13.057),73)]):
        for sky in ([1,3,5] if j==0 else [1]):w.cameras.append(J.view(8090+j,xyz,aim,f,sky))
