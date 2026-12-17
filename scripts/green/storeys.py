import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Broad Sanctuary. Current public survey, architectural returns only inside
the approved green boundary. All original exterior beyond it stays untouched."""
from scalpel import *
from gothic import P,T,CH,IRON,SH,M,glow
SOURCES=[
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.4998283%2C-0.1296374&heading=69&pitch=-10',
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.4998499%2C-0.128592&heading=352&pitch=14',
 'https://www.qeiicc.co.uk/about/location/',
 'https://www.westminster.gov.uk/sites/default/files/media/documents/Victoria_Area_Planning_Brief_Adopted_July_2011.pdf',
 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.505206%2C-0.126715&heading=285',
 'OpenStreetMap 256487608, 239826996. Public elevations only.']
def polygon(m,p,z,d,mat):
    pts=np.array(p)
    q=np.concatenate([np.c_[pts,np.full(len(pts),z)],np.c_[pts,np.full(len(pts),z-d)]])
    n=len(pts)
    f=[[0,i,i+1]for i in range(1,n-1)]+[[n,n+i+1,n+i]for i in range(1,n-1)]
    for i in range(n):f.extend([[i,(i+1)%n+n,(i+1)%n],[i,i+n,(i+1)%n+n]])
    m.poly(q,np.array(f,'i'),mat)
def edging(m,a,b,z1,z2,d,c,r=.005):
    x,y=(np.array(a)+np.array(b))*.5
    w=np.subtract(b,a)
    m.box((x,y,(z1+z2)*.5),(np.linalg.norm(w),d,z2-z1),c,r,rot=rotate(atan2(w[1],w[0]),'z'))
def sanctuary(q,p,cuts,gone):
    h=frame(6114);w=h.w
    lo=[-3.697,-.072,-2.729];hi=[3.709,10.734,9.45]
    # The back corner of the placeholder crosses the limit. Preserve the rear
    # return, never move an original vertex in the adjoining city.
    clipline=[[1.,-.593,0.,5.885]]
    for rec in q.touching(h,lo,hi):
        a,tier,i,k,g,proxy,n,t=rec
        if g.startswith(('W_d282930','T_ff125b6')):
            def only(x,d,attrs):
                match=((x>=lo)&(x<=hi)).all((1,2))
                return match&((x[:,:,2].max(1)>1.3)|(x[:,:,2].min(1)<-.47))
            cuts.cut(rec,h,lo,hi,'Storeys Gate boundary',only,clipline)
    strip(gone,[6114,6115,6116,6117],'Remove residential windows from podium')
    m=Surface();blocker=Module()
    # The narrow triangular return closes the cut behind the line of mature plane trees.
    a,b=np.array([-3.642,(-3.642+5.885)/.593]),np.array([.593*10.603-5.885,10.603])
    line=h.child('Boundary return',*((a+b)*.5),.0,atan2(*(b-a)[::-1]))
    d=np.linalg.norm(b-a)
    n=Surface()
    course(n,0,-.137,-.469,d+.051,9.76,28,.187,'Stock',6732,1.218,.237)
    for z in [3.911,4.154,8.89,9.21]:
        n.box((0,-.113,z),(d+.116,.224,.116),T,.008)
    for x in split(0.,4,d):
        for z in [2.241,6.782]:
            n.box((x,-.152,z),(1.289,.127,2.908),M,.013)
            for j in range(27):
                n.box((x,-.241,z-1.371+.105*j),(1.237,.123,.063),IRON,.003,rot=rotate(.45,'x'))
            rim(n,x,-.257,z,1.367,3.021,.054,.114,SH)
            n.box((x,-.287,z-1.512),(1.483,.258,.137),T,.004)
    line.add(p,n,'Blocks')
    edging(blocker,a,b,-.311,9.21,.105,JET)
    # Sloping ashlar apron, flat coping and a thin steel rail, as seen from 3 Storey's Gate.
    foot=[(-3.55,.0),(3.6,.0),(3.6,10.42),(.76,10.42),(-3.55,3.246)]
    top=[(-2.89,.679),(2.96,.679),(2.96,9.85),(.738,9.85),(-2.89,3.476)]
    polygon(m,top,1.887,.872,'Concrete flags')
    polygon(m,top,1.855,2.137,'Granite')
    polygon(blocker,foot,1.839,2.392,JET)
    for j in (0,1,2,4):
        a=np.array(foot[j]);b=np.array(foot[(j+1)%5]);u=np.array(top[j]);v=np.array(top[(j+1)%5])
        for k in range(7):
            dr=(k+.56)/7.
            a1=a+dr*(u-a);b1=b+dr*(v-b)
            ct=round(np.linalg.norm(a1-b1)/.784)
            fractions=np.r_[0.,(np.arange(1,ct+1)-.42*(k%2))/ct,1.]
            for left,right in zip(fractions,fractions[1:]):
                if right-left<.012: continue
                l=a1+(b1-a1)*(left+.00046)
                r=a1+(b1-a1)*(right-.00046)
                z=-.285+k*.202
                s=r-l
                m.box((*((l+r)/2),z+.101),(np.linalg.norm(s),.256,.207),'Granite',.005,rot=rotate(atan2(s[1],s[0]),'z')@rotate(-.401,'x'),shade=.096+sin(k+j+left*8)*.06)
        for left in np.arange(0,1,.25):
            a0=u+left*(v-u);b0=a0+.2489*(v-u)
            edging(m,a0,b0,1.077,1.898,.289,'Portland',.008)
        edging(m,u,v,1.86,1.926,.312,'Dressed',.004)
        edging(m,u,v,2.166,2.204,.047,'Black bronze',.007)
        for t in np.linspace(0.,1.,max(3,round(np.linalg.norm(v-u)/1.162))):
            x,y=u+t*(v-u)
            m.band(x,y,2.032,.019,.311,M,9)
            m.band(x,y,1.937,.05,.021,M,11)
    # Shallow stairhead follows the old opening. A closed grille, no invented public access.
    m.box((1.13,.075,.567),(2.024,.193,1.435),IRON,.01)
    for t in np.linspace(.21,2.047,22):
        m.box((t,-.05,.559),(.021,.062,1.409),M,.003)
    for t in [0.,2.253]:
        m.box((t,-.05,.642),(.169,.292,1.573),T,.009)
    for j in range(4):
        m.box((1.132,-.794+.199*j,-.052+.059*j),(2.158,.209,.123),CH,.007)
        blocker.box((1.132,-.794+.199*j,-.126+.059*j),(2.158,.209,.267),JET)
    for x in [.005,2.241]:
        for i in [0,1]:
            m.band(x,-.789+.708*i,.461+.222*i,.021,.939,IRON,9)
        m.tube((x,-.921,.891),(x,.14,1.187),.024,IRON,9)
    # Short cast iron posts on the pedestrian side, lightly fluted to catch highlights.
    for i in [-2.47,3.19,5.226]:
        y=-1.675-.08*abs(i)
        lathe(m,i,y,[(.103,-.41),(.101,.469),(.089,.818),(.091,.837),(.012,.891)],IRON,10)
        for j in range(16):m.band(i,y,.51+j*.019,.107-j*.00074,.008,M,10)
        blocker.band(i,y,.363,.097,1.058,JET,10)
    h.add(p,m);collision(p,blocker,h.p,h.a,h.name)
    return h
def conference(p):
    # Only 5.88 m of the main frontage and 1.64 m of the return are green.
    h=frame(7200);m=Surface();width=5.164
    for f,b,ht in [(0,0,4.62),(1,4.62,4.93),(2,9.55,4.876),(3,14.426,6.19),(4,20.616,4.38),(5,24.996,4.253),(6,29.249,2.394)]:
        y=-.159-(.911 if f==3 else .37 if f<4 else .061)
        pigment='Lead' if 'Lead'in pk.palette else SH
        m.box((0,y,b+ht*.5),(width,.536,ht),M,.009)
        lower=0. if f==0 else (1.408 if f in (1,2) else .466)
        step=width/5.
        for j,x in enumerate(split(0,5,width)):
            m.panel(x,y-.281,b+(ht+lower)*.5,step-.093,ht-lower-.28,'Window',1753+j+f*6)
            m.box((x-step*.5,y-.31,b+ht*.5),(.08,.244,ht),M,.006)
            if lower>.1:
                with m.coat(['50545a','575b61','494f52','646265','55595a'][(j+f)%5]):
                    m.box((x,y-.307,b+lower*.5),(step-.024,.196,lower),P,.009)
        if f==3:
            for k in range(8):
                m.box((0,y-.644,b+ht-.423-k*.356),(width,.533,.105),T,.011,rot=rotate(-.173,'x'))
            for x in [-2.526,2.526]:
                m.box((x,y-.69,b+ht-1.43),(.089,.426,3.168),M,.009)
            m.box((0,-.871,b-.079),(width,1.676,.267),T,.008)
        m.box((0,y-.329,b+ht-.146),(width,.397,.246),T if f in (2,3,6)else M,.012)
    for x in [1.811]:
        m.box((x,-.744,7.129),(.648,1.487,14.658),T,.007)
        m.box((x,-.448,26.071),(.589,.97,11.046),T,.009)
    # End fin and roof capping.
    m.box((2.89,-.22,15.846),(.336,1.367,32.193),P,.009)
    m.box((0,-.452,31.771),(5.164,.871,.28),P,.023)
    h.add(p,m,'Blocks')
    c=Module();c.box((0,-.411,1.4),(width,.785,3.22),M);collision(p,c,h.p,h.a,h.name)
    return h

def gate(p,gone):
    strip(gone,[4117,4118,4119,4120],'Black kiosk replacing residential windows',STYLE+('Entry / portland',))
    for j in range(4117,4121):
        h=frame(j);m=Surface();w=h.w
        m.box((0,-.269,1.845),(w+.543,.68,4.16),IRON,.012)
        for z,dy,dz,c in [(.143,.53,.298,CH),(.713,.51,.078,M),(.893,.601,.113,IRON),(2.891,.487,.08,M),(3.23,.532,.162,IRON),(3.707,.652,.153,SH),(3.886,.72,.137,M),(4.013,.898,.116,IRON)]:
            m.box((0,-dy,z),(w+dy*2.025,.177,dz),c,.009)
        n=5 if w>5 else 3
        for i,x in enumerate(split(0,n,w)):
            width=w/n-.089
            z=1.924;low=.91
            m.box((x,-.63,z),(width,.086,1.883),JET,.013)
            pane(m,x,-.683,z,width-.059,1.797,'Dark glass')
            rim(m,x,-.69,z,width,1.911,.078,.089,M)
            m.box((x,-.701,2.465),(width,.087,.079),IRON,.005)
            m.box((x,-.695,.528),(width,.094,.469),CHALK,.006)
            rim(m,x,-.726,.535,width-.12,.392,.042,.052,IRON)
        for s in (-1,1):
            m.box((s*(w*.5+.306),-.371,1.834),(.732,.742,3.768),IRON,.021)
            for x in [.037,.172,.338,.464]:
                m.box((s*(w*.5+x),-.745,1.967),(.041,.038,3.331),M,.005)
        h.add(p,m)
        c=Module();c.box((0,-.388,1.361),(w+1.296,.811,3.174),IRON);collision(p,c,h.p,h.a,h.name)
    h=frame(4119);m=Surface()
    m.box((0,1.81,4.043),(7.791,5.342,.096),SH,.016)
    for x in np.arange(-3.71,3.716,.327):m.box((x,1.81,4.091),(.024,5.286,.042),M,.007)
    h.add(p,m)
    return h
def rail(p):
    h=frame(4603);m=Surface()
    for z in [.256,1.568,3.552,4.304]:m.box((0,-.212,z),(3.62,.201,.081),M,.005)
    for x in split(0,27,3.647):
        m.box((x,-.223,2.089),(.025,.054,4.564),IRON,.003)
        m.band(x,-.213,4.338,.034,.167,M,8,.006)
    for s in [-1,1]:
        x=s*1.79
        m.box((x,-.104,2.144),(.641,.943,4.765),T,.012)
        for z,w,d in [(0.,.862,.574),(.44,.723,.137),(3.61,.738,.159),(4.268,.877,.28),(4.548,.919,.171)]:
            m.box((x,-.107,z),(w,w+.31,d),P,.011)
    h.add(p,m)
def main():
    q=StreetBook();p=Package('Storeys',SOURCES);gone=[];cuts=Slice(q)
    h=sanctuary(q,p,cuts,gone);c=conference(p);k=gate(p,gone);rail(p)
    v=[]
    for f,eye,to in [(h,(13.,-5.97,1.937),(.21,4.9,1.312)),(h,(-6.631,-8.512,1.696),(1.,2.11,1.686)),(h,(-1.21,-4.98,1.614),(.173,.22,.956)),(h,(6.86,12.22,2.012),(1.221,3.181,1.617)),(c,(4.144,-21.701,1.647),(-.57,-.69,11.116)),(k,(-2.789,-6.24,1.65),(0,-.31,1.87)),(frame(4603),(-.413,-7.141,1.645),(0,.2,2.163))]:
        v.append(f.view(4210+len(v),eye,to,78))
    csv_view(v,'Storeys')
    p.notes=['2026-05 Storey’s Gate and 2024-07 QEII Centre visual references. Sloping ashlar apron, post section and horizontal brises-soleil. Northwest remnant of adjacent volume preserved at the exact green boundary. No invented retail access. Kiosk geometry from OSM footprint and colour only.']
    keep(p,gone);cuts.save(p.name)
if __name__=='__main__':main()
