import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Local birds on surveyed pavement. Models are sculpted in millimetres.
+Y points towards the bill. Each leg, body, and neck use a common foot origin."""
from exterior import *
from moving import MotionPack
def convert(m):
    b=m.block()
    b['p']*=.001
    return b
def plumage(m,rows,col,n=16):
    with m.coat(col):
        weave(m,[[(x+rx*sin(a),y,z+rz*cos(a))for a in np.arange(n)*tau/n] for x,y,z,rx,rz in rows],WHITE)
PALETTES=[
 ('50566c','3a4254','767e8e','8c959f','202635','384c4d','4a3d51'),
 ('584e4a','403f43','81716a','9e9289','342830','42504c','4d4149'),
 ('999eac','434b58','a4aab0','c1c3bb','323644','435555','564652'),
 ('302f38','1c1f25','484751','676776','12121b','273a38','372f44')]
def torso(v):
    m=Surface()
    base,throat,back,wing,bar,emerald,violet=PALETTES[v]
    # Breast, keel and sloped mantle
    plumage(m,[(0,y,z,a,b)for y,z,a,b in [
      (-113,74,8,4),(-95,85,21,13),(-69,95,33,21),(-41,100,40,34),(-15,101,41,43),(16,105,41,51),(37,111,38,48),(59,117,34,39),(71,121,29,32),(80,121,19,20),(85,122,2,4)]],base,22)
    # Tails with overlapping coverts
    for j in range(-4,5):
        y=-176+abs(j)*3.8
        x=j*7.7
        plumage(m,[(x,y,62,2.,1.),(x,y+2,62,7.2,2),(x*.83,y+40,72,9.1,2.3),(x*.56,-75,83,10,5),(x*.35,-46,88,3,5)],bar if abs(j)!=4 else throat,9)
        with m.coat(back):
            m.tube((x,y+5,64),(x*.65,-83,87),.65,WHITE,5)
    for s in (-1,1):
        # Primary flights nest into both shoulders
        for j in range(6):
            tip=-149+j*5.6
            plumage(m,[(s*x,y,z,a,b)for x,y,z,a,b in [
              (18+2*j,tip,79-j*1.5,2,1),(18+2*j,tip+5,82-j*1.5,5,3),
              (28+2*j,-91,110-j*5,7,7),(30+2*j,-51,117-j*5,8,10),(26+2*j,-21,128-j*5,8,8)]],throat if j%2 else bar,8)
        plumage(m,[(s*x,y,z,a,b)for x,y,z,a,b in [
          (18,-118,101,7,3),(24,-97,109,14,11),(29,-72,113,16,18),(32,-43,116,17,26),(33,-19,115,18,32),(33,9,118,15,32),(33,27,126,10,21),(32,42,132,5,10),(30,44,133,1,5)]],back,15)
        for j in range(3):
            x=40-j*2.
            plumage(m,[(s*x,-86+5*j,108+7*j,3,3),(s*(x+2),-61,111+9*j,5,5),(s*(x+3),-11,117+10*j,6,6),(s*x,23,123+8*j,5,6)],wing if j==1 else back,8)
        for k in range(2):
            with m.coat(bar):
                u=k*23
                thread(m,[(s*19,-67+u,134+k*7),(s*32,-65+u,132+k*7),(s*43,-64+u,126+k*6),(s*(46+2*k),-66+u,116),(s*(45+2*k),-72+u,106),(s*39,-76+u,99-k*3)],[3,4.1,5,5,4.,2],WHITE,8)
        with m.coat(base):
            sphere(m,s*16,-5,62,12.5,17,14,WHITE,9,5)
    return convert(m)
def neck(v):
    m=Surface()
    base,throat,back,wing,bar,emerald,violet=PALETTES[v]
    with m.coat(throat):
        thread(m,[(0,32,113),(0,45,129),(0,54,148),(0,59,165),(0,64,186),(0,71,198)],[39,42,37,32,26,19],WHITE,22)
    with m.coat(violet):
        thread(m,[(0,46,134),(0,50,141),(0,54,150),(0,55,153)],[41.3,40.3,37.4,36.2],WHITE,22)
    with m.coat(emerald):
        thread(m,[(0,54,150),(0,56,154),(0,57,162),(0,60,170),(0,61,175)],[37.4,36.9,34.5,31,29],WHITE,22)
    for i,(y,z,rad,co) in enumerate([(49,143,39.16,throat),(54,153,36.77,violet),(59,166,32.25,throat),(61,173,29.65,emerald)]):
        with m.coat(co):
            for j in range(17):
                a=(j+.5*(i%2))*tau/17
                x=rad*cos(a); t=rad*sin(a)
                # Staggered coverts soften the edge of the iridescent collar.
                sphere(m,x,y+t*.939,z-.366*t,3.4,3.8,5.6,WHITE,7,4)
    with m.coat(throat):
        sphere(m,0,75,196,25,32,27.6,WHITE,19,12)
    for s in [-1,1]:
        # Orange iris, fleshy orbital ring, pupil and one small catchlight
        for x,r,c in [(22,5.45,'a78877'),(23.4,4.4,'e39639'),(24.4,2.75,'180d16')]:
            with m.coat(c):sphere(m,x*s,86,198,1.8,r,r,WHITE,10,7)
        sphere(m,26*s,87,199,.53,.79,.79,IV,7,5)
    plumage(m,[(0,96,189,10,7.2),(0,107,188,8,6.2),(0,121,185,5,3.7),(0,128,182,1.2,2.1)],bar,10)
    with m.coat('ddd7cf'):
        for s in [-1,1]:sphere(m,s*3,106,194,5.2,8,4.1,WHITE,10,6)
    m.tube((0,99,183),(0,127,181),2.6,INK,8,1.1)
    return convert(m)
def foot(s):
    m=Surface()
    with m.coat('b7475d'):
        thread(m,[(s*16,2,62),(s*16,-8,36),(s*16,2,6)],[4.8,3.4,2.3],WHITE,8)
        for j in range(-1,2):
            thread(m,[(s*16,2,6),(s*(16+j*8),15,4.5),(s*(16+j*14),31-abs(j)*7,2.15)],[2.64,2.35,1.3],WHITE,6)
        m.tube((s*16,4,7),(s*18,-13,2),2.6,WHITE,6,1.3)
    for j in range(-1,2):
        m.tube((s*(16+j*14),30-abs(j)*7,2.15),(s*(16+j*15),34-abs(j)*7,1),1.36,INK,5,.63)
    return convert(m)
def run():
    p=MotionPack('Rockdoves',['Original local wildlife, no external models.'])
    spots=read(ROOT/'build/green/roost.json')
    for i in range(4):
        p.define('Plumage'+str(i),torso(i))
        p.define('Bill'+str(i),neck(i))
    p.define('Left',foot(-1));p.define('Right',foot(1))
    for i,q in enumerate(spots):
        h=Facing(q['title'],q['at'],q['angle'])
        k=str([0,0,1,0,3,2,0,3,0,0,0][i%11])
        for j,key in enumerate(('Plumage'+k,'Bill'+k,'Left','Right')):
            p.place(key,h,100+4*i+j,41,(q['scale'],)*3,q['escape'])
    p.notes.append('48 urban rock doves use 9 groups of collision-checked walking lines. Positions are artistic, not a wildlife census.')
    p.write()
    a=terrace[3]
    csv_view([a.view(3870,(0,-2.53,1.69),(0,.1,1.357),75),a.view(3871,(-1.04,-1.17,1.529),(.04,.1,1.53),71)],'Doors')
if __name__=='__main__':run()
