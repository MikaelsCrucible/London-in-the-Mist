import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""The former Middlesex Guildhall. Street fronts seen from Parliament Square."""
from gothic import *
def pointed(m,x,b,w,h,arch=1.28,n=3,depth=-.179,glass=IRON):
    a=b+h
    with basis(m,x,depth,0):
        glow(m,0,0,b,w,h,int(173*b),n,4,T,2,.139,True)
        pts=point(0,-.073,a,w,arch,24)
        m.poly(pts,np.array([[0,i+1,i]for i in range(1,len(pts)-1)],'i'),glass)
        for i in range(n):
            u=(i+.5-n*.5)*w/n
            height=arch*(1.-abs(u)/(w*.5))**.717
            hood(m,u,-.113,a-.122,w/n-.083,height*.683,.077,T,14)
            loop(m,u,-.127,a+.806*height-.126,min(.124,w*.091),.131,.027,T,16,6)
        for s in [-1,1]:
            for shift in [0,.165]:
                m.box((s*(w*.5+.064+shift),-.125,b+.5*h),(.148,.267,h+.063),T,.007)
            m.box((s*(w*.5+.172),-.181,a),(.394,.349,.166),P,.007)
            m.box((s*(w*.5+.17),-.137,b-.051),(.369,.329,.213),T,.008)
        for k in range(3):
            hood(m,0,-.147-.066*k,a+.025,w+.081+.235*k,arch+.114*k,.157-.023*k,P if k==2 else T,28)
def parapet(m,x,y,z,w,h):
    n=round(w/.63)
    for e in (0,h):
        m.box((x,y,z+e),(w+.086,.293,.126),P,.013)
        m.box((x,y-.041,z+e-.081),(w+.114,.344,.041),T,.005)
    for j,u in enumerate(split(x,n,w)):
        m.box((u-w/n*.5,y,z+.5*h),(.068,.177,h),T,.007)
        quatre(m,u,y-.041,z+h*.543,.219,T,.038)
        if not j%4:
            m.box((u-w/n*.5,y,z+.5*h),(.143,.272,h+.146),T,.015)
            sphere(m,u-w/n*.5,y,z+h+.107,.069,.081,.103,T,8,5)
def crest(m,x,y,z,w=1,c=T):
    with basis(m,x,y,z,scale=(w,w,w)):
        cap(m,[(-.295,-.161),(0,-.46),(.295,-.161),(.367,.344),(-.367,.344)],0,.163,c)
        for b in [-.127,.054,.235]:m.box((0,-.027,b),(.507,.069,.057),P,.008)
        for a in np.linspace(-1,1,5):sphere(m,.219*a,-.041,.451+.153*(1.-abs(a)),.077,.067,.119,c)
        for s in (-1,1):
            thread(m,[(s*.064,-.028,-.466),(s*.344,-.049,-.367),(s*.466,-.036,-.127),(s*.513,-.061,.069),(s*.433,-.063,.322)],.056,c,8)
            for u in range(5):sphere(m,s*(.492+.037*sin(u)),0.,-.291+.146*u,.103,.133,.091,c)
def figure(m,x,y,z,s,mat=T):
    with basis(m,x,y,z,scale=(s,s,s)):
        lathe(m,0,0,[(.203,0),(.229,.134),(.181,.295),(.122,.648),(.144,.81),(.16,1.014),(.102,1.131)],mat,10,smooth=True)
        sphere(m,0,-.016,1.221,.136,.153,.168,mat,12,8)
        for sign in [-1,1]:
            thread(m,[(sign*.119,0,1.073),(sign*.201,-.093,.878),(sign*.169,-.144,.693),(sign*.021,-.166,.74)],.059,mat,8)
            for j in range(3):thread(m,[(0,-.112,.838),(sign*(.049*j+.014),-.141,.489),(sign*(.069*j+.012),-.16,.057)],.023,P,6)
def base(m,w,h):
    m.box((0,-.009,h*.5-.067),(w+.057,.197,h+.298),T,.022)
    for z,d,b,col in [(.154,.294,.475,'Granite'),(.463,.352,.118,T),(.69,.154,.336,'Stone'),(.882,.304,.149,P),(4.61,.21,.126,P),(15.317,.414,.169,T),(19.777,.323,.206,P)]:
        m.box((0,-d*.425,z),(w+.091,d,b),col,.004)
    for z in [4.725,15.481,19.68]:cornice(m,0,-.124,z,w,P,False,.684)
    for z in np.arange(1.04,15.,.463):
        m.box((0,-.111,z),(w+.009,.021,.009),'Stone',shade=.17)
def dormer(m,x,z,width,y=-.263):
    with basis(m,x,y,z,scale=(width/3.88,1,1)):
        m.box((0,.469,1.664),(2.636,1.117,3.389),P,.021)
        for s in [-1,1]:pier(m,s*1.27,-.108,.029,3.634,.242,P)
        glow(m,0,-.142,.213,1.848,2.266,41,2,3,T,2,.13,True,.409)
        for d,c in [(.0,T),(.162,P)]:
            arc(m,0,-.321,2.818,2.151+d,.577+d,.131,c,22,.224,False)
        crest(m,0,-.303,3.74,.598,P)
        for sign in [-1,1]:
            thread(m,[(0,-.152,4.15),(sign*.33,-.157,3.703),(sign*.738,-.178,3.539),(sign*1.201,-.202,3.387)],.071,T)
def high(m,w,n=3):
    for u in split(0,n,w):
        dormer(m,u,15.628,w/n)
        if w/n>4.41:
            for s in (-1,1):crest(m,u+s*w/n*.374,-.23,17.778,.568,P)
    angle=radians(51.)
    m.box((0,1.859,19.308),(w,.158,5.983),SH,.003,rotate(-angle*.784,'x'))
    m.box((0,3.7,21.592),(w,.236,.238),'Granite',.016)
def south(p):
    h=frame(7335);m=Surface();w=h.w
    base(m,w,19.778)
    for sign in [-1,1]:
        x=sign*11.674
        with basis(m,x,0,0):
            # Deep paired windows and carved projecting oriels at the corners
            for z in (1.15,5.439,10.698):
                glow(m,0,-.138,z,3.088,2.776 if z<3 else 3.298,137,3 if z>5 else 2,4,T,2,.169,True,z>5 and .374 or 0)
            for d in (-2.273,2.273):
                pier(m,d,-.187,.68,14.843,.341,T,False)
                m.box((d,-.199,16.793),(.318,.51,2.537),P,.007)
            m.box((0,-.321,15.467),(5.078,.72,.258),P,.012)
            cornice(m,0,-.34,15.467,5.11,T,True,.872)
            glow(m,0,-.242,16.027,2.26,2.331,187,2,3,T,2,.176,True,.435)
            parapet(m,0,-.304,19.101,4.818,.603)
        pointed(m,sign*8.042,1.202,1.143,2.339,.784,1)
        for z in [5.443,10.744]:glow(m,sign*8.042,-.157,z,1.216,3.594,636,2,4,T,2,.164,True,.353)
        chimney(m,sign*9.966,2.581,18.946,1.817,4.12,'Dressed')
    for x in [-4.317,0,4.317]:
        pointed(m,x,1.07,3.031,2.147,1.232)
        pointed(m,x,6.373,3.138,2.897,1.093)
        glow(m,x,-.136,11.147,2.831,3.315,127,3,4,T,2,.137,True,.35)
    for u in np.linspace(-6.43,6.43,4):
        pier(m,u,-.37,.75,4.192,.431,T,False)
        for z,w1 in [(4.778,.683),(4.951,.887),(5.131,1.06)]:m.box((u,-.344,z),(w1,w1*.921,.177),P,.027)
        crest(m,u,-.783,4.673,.493,T)
    m.box((0,-.56,5.226),(13.765,1.122,.178),P,.015)
    cornice(m,0,-.781,5.203,13.761,T,True,.773)
    parapet(m,0,-1.017,5.431,13.711,.774)
    high(m,16.04)
    railing(m,0,-.979,.043,w-.882,1.118)
    h.add(p,m,'Blocks')
    clip=Module();clip.box((0,-.516,1.191),(w,1.094,2.79),JET)
    collision(p,clip,h.p,h.a,h.name)
    return h
def wing(p,j):
    h=frame(j);m=Surface();w=h.w
    base(m,w,faces()[j]['height'])
    for x in split(0,3,w):
        for v,b in enumerate([1.119,5.443,10.635]):
            glow(m,x,-.132,b,2.266 if v else 2.48,[2.976,3.396,3.358][v],int(131+x),2,3,T,3,.126,True)
            for s in [-1,1]:
                u=x+s*1.268
                for k in range(3):m.box((u+(k-1)*.081,-.257,b-.237),(.032,.107,.049+.071*(k%2)),T)
        crest(m,x,-.261,14.925,.302)
    high(m,w)
    chimney(m,(-1.1 if j==7337 else 1.1),2.517,18.988,2.113,4.283,T)
    railing(m,0,-.936,.041,w,1.225)
    h.add(p,m,'Blocks')
    clip=Module();clip.box((0,-.544,1.043),(w,1.052,2.407),JET)
    collision(p,clip,h.p,h.a,h.name)
    return h
def portal(p):
    h=frame(7341);m=Surface();w=h.w
    base(m,w,19.55)
    # Recessed doors and two linked tiers of carved figures
    paneldoor(m,0,-.127,.139,3.242,3.241,'Old oak',IRON)
    for d in range(3):
        hood(m,0,-.311-.203*d,3.274,4.367+d*.27,1.011+d*.162,.272,T,30,.89)
    m.box((0,-.418,4.956),(5.011,.862,.751),T,.014)
    for k in range(7):
        figure(m,(k-3)*.694,-.986,4.276,.781,T)
        if k<6:pier(m,(k-2.5)*.694,-.949,4.32,.967,.054,T,False)
    crest(m,0,-1.29,5.316,1.161,T)
    parapet(m,0,-.934,5.732,4.667,.833)
    for z in (6.111,10.511):
        glow(m,0,-.144,z,3.812,2.657,508,5,3,T,1,.173,True,.565 if z>10 else 0)
    crest(m,0,-.388,9.523,1.32,'Black bronze')
    # Paired jambs and the much taller ceremonial arch
    for s in [-1,1]:
        for j in range(4):pier(m,s*(2.46+.187*j),-.287-.183*j,.072,14.738,.191,T)
        for z in [1.754,11.311]:
            with basis(m,s*2.759,-.924,z):
                m.box((0,.048,1.136),(.741,.386,2.942),T,.04)
                for u in [-.392,.392]:pier(m,u,-.081,-.344,3.04,.082,T)
                m.box((0,-.229,0),(.784,.528,.211),P,.016)
                figure(m,0,-.337,.166,1.35,P)
                for z1 in [2.247,2.373,2.671]:m.box((0,-.19,z1),(.81,.699,.109),T,.013)
                for u in [-.302,0,.302]:pier(m,u,-.421,2.389,.871,.131,T)
        for k in range(3):
            hood(m,0,-.351-.267*k,13.047,4.688+.229*k,1.438+k*.212,.218,T,30,.845)
    for i in range(9):
        x=(i-4)*.517;b=14.69+1.099*(1.-abs(x)/2.5)
        m.box((x,-.552,b+.331),(.536,.87,1.016),T,.015)
        figure(m,x,-1.036,b,.582)
        for u in [-.236,.236]:pier(m,x+u,-.959,b,1.161,.082,T)
    for s in [-1,1]:
        m.box((s*1.412,-.491,16.419),(3.283,1.09,.181),P,.021,rotate(.397*s,'y'))
    # High octagonal corner piers and a recessed screened belfry.
    m.box((0,1.826,23.948),(6.24,3.774,11.08),T,.011)
    for j in range(19):
        m.box((0,-.076,19.617+j*.522),(6.312,.037,.009),'Stone')
    for s in [-1,1]:
        x=s*2.511
        with basis(m,x,.096,0):
            m.band(0,0,22.752,.844,14.907,P,8)
            for z in (16.206,18.451,26.28,27.695,28.118,29.188,30.188):
                m.band(0,0,z,.941,.143,T,8)
                m.band(0,0,z+.112,.901,.077,P,8)
            for u in np.linspace(0,tau,9)[:-1]:
                pier(m,.771*sin(u),.771*cos(u),29.176,1.732,.191,T)
    pointed(m,0,20.428,2.146,5.633,1.995,3)
    for b in np.arange(20.612,26.079,.242):m.box((0,-.424,b),(1.996,.071,.081),IRON,rot=rotate(.268,'x'))
    m.box((0,-.711,20.366),(2.041,1.359,.296),P,.029)
    figure(m,0,-.987,20.536,1.916,T)
    m.box((0,.946,28.699),(6.344,2.21,.362),P,.012)
    parapet(m,0,-.213,29.086,5.824,1.49)
    for x in [-2.96,-1.291,0,1.291,2.96]:pier(m,x,-.396,28.823,2.624 if x else 3.449,.219,P)
    m.band(0,.342,33.075,.061,6.074,'Nickel',11,.027)
    flag(m,0,.31,35.684,1.843,.977)
    h.add(p,m,'Blocks')
    clip=Module();clip.box((0,-.579,1.225),(w,1.245,2.773),JET)
    collision(p,clip,h.p,h.a,h.name)
    return h
def flag(m,x,y,z,w,h):
    # billowed fabric and narrow saltire elements
    def q(u,v,d=.0):return x-u*w,y+.193*sin(u*pi*3.15-v*.383)*u-.031*v+d,z-h*v-.117*sin(u*pi)-.128*u+.102*u*sin(5.4*u+v)
    for side in [-1,1]:
        def patch(u,v,s,t,c,dy):
            rows=[]
            for j in range(3):
                rows.append([q(u[0]+(s[0]-u[0])*k/12.,(u[1]+(s[1]-u[1])*k/12.)*(1-j/2)+(v[1]+(t[1]-v[1])*k/12.)*j/2,side*dy)for k in range(13)])
            weave(m,rows,c,False,side>0)
        def cross(a,b,c,d,c0,dy):patch((a,b),(a,d),(c,b),(c,d),c0,dy)
        cross(0,0,1,1,'Tube',.001)
        for d,col,r in [(.081,IV,.009),(.032,'Red cloth',.016)]:
            for u,v in [(0,1),(1,0)]:patch((0,u),(0,np.clip(u+(.17 if u==0 else -.17)*d/.081,0,1)),(1,np.clip(v+(-.17 if v==1 else .17)*d/.081,0,1)),(1,v),col,r)
            cross(0,.5-2*d,1,.5+2*d,col,r+.006)
            cross(.5-d,0,.5+d,1,col,r+.012)
def bay(p,j):
    h=frame(j);w=h.w;m=Surface()
    base(m,w,19.793)
    for v,b in enumerate([1.069,6.071,10.665,16.181]):
        glow(m,0,-.13,b,3.469 if v<2 else 2.116,[2.127,2.669,3.329,2.346][v],61+j,3 if v<2 else 2,3,T,2,.161,True,.394 if v==3 else 0)
    m.box((0,-.23,4.32),(w+.119,.43,1.679),T,.012)
    for u in split(0,7,w-.669):figure(m,u,-.488,3.709,.896,P)
    cornice(m,0,-.331,5.348,w,P,False,.714)
    for s in [-1,1]:
        pier(m,s*(w*.5-.158),-.204,.29,19.941,.269,T,False)
    m.box((0,.926,19.664),(w,2.471,.236),P,.007)
    for i in range(4):
        m.box((w*((i+.5)/4-.5),-.064,20.047),(.642,.502,.578),P,.009)
    h.add(p,m,'Blocks')
def run():
    p=Package('Guildhall',['https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5004301%2C-0.1275598&heading=265','July 2025 eastern facade, July 2024 Broad Sanctuary. Hand-built Neo-Gothic stonework; low relief symbolism indicative.'])
    gone=[]
    strip(gone,range(7335,7346),'Middlesex Guildhall')
    s=south(p);a=wing(p,7337);b=wing(p,7345);bay(p,7339);bay(p,7343);centre=portal(p)
    # Small splayed wall faces link the five different planes.
    for j in [7334,7336,7338,7340,7342,7344]:
        h=frame(j);m=Surface();base(m,h.w,19.706)
        pier(m,0,-.09,.646,18.951,.23,P,False)
        h.add(p,m,'Blocks')
    shots=[]
    for h,eye,to in [(s,(-4.2,-42.2,1.644),(0,0,7.65)),(s,(5.62,-16.53,1.629),(-.96,0,6.281)),(a,(-4,-19.74,1.628),(6.279,0,8.863)),(centre,(-1.53,-33.889,1.639),(0,0,13.399)),(centre,(4.69,-11.71,1.617),(0,0,6.722)),(centre,(-.71,-4.94,1.64),(.3,0,2.741)),(b,(3.594,-14.686,1.661),(-6.526,0,9.51))]:
        shots.append(h.view(3520+len(shots),eye,to,81.))
    csv_view(shots,'SquareView')
    p.notes=['South front and Parliament Square east wing, two oriels and a higher pierced tower. Conjectural on the carved figures and glazing detail.']
    keep(p,gone)
if __name__=='__main__':run()
