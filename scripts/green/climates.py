import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Paired ground plates. One sight line and time for all three conditions."""
from micrograde import *
def main():
    q=np.load(HILLS);d=np.load(GRID)
    h=d['height']+np.load(ROOT/'build/green/rising.npy')
    road=d['ground']==MAT.index('Road')
    meadow=q['garden']
    depth=q['depth']
    border=q['border']
    shots=[]
    def point(x,y,z,i,eye,to,angle=0.,lens=77.):
        f=Facing('g',np.array([x,y,z]),angle)
        shots.append(f.view(i,eye,to,lens,1))
    for i,(x,y) in enumerate([(-473,-185),(-541,-310),(159,119),(-148,-176),(-359,97),(-565,76)]):
        col=int(key(x));row=int(key(y))
        r,c=np.mgrid[max(0,row-381):row+381,max(0,col-381):col+381]
        wet=uniform_filter(depth[r,c],size=(6,8))
        weight=(wet-.003*np.sqrt(.11*((c-col)**2+(r-row)**2)))*(minimum_filter(road[r,c],size=12)&(border[r,c]>4)&(depth[r,c]>.59))
        j=np.unravel_index(weight.argmax(),weight.shape)
        if weight[j]<=0:continue
        y=r[j];x=c[j];elev=h[y,x]
        print('road',i,AX[x],AX[y],round(elev,2),round(depth[y,x],2))
        angle=0.;best=-1
        for a in np.arange(18)*tau/18:
            u=x+np.round(np.arange(-11,66)*sin(a)).astype(int);v=y-np.round(np.arange(-11,66)*cos(a)).astype(int)
            b=(road[v,u]*(np.abs(h[v,u]-elev)<.28)).sum()
            if b>best:angle=a;best=b
        point(AX[x],AX[y],elev,4100+i,(.1,-1.26,.661),(-.19,.223,0.),angle,76.)
        point(AX[x],AX[y],elev,4110+i,(.031,-2.54,1.72),(-.44,.928,.244),angle+pi,77.)
    for i,(x,y) in enumerate([(-573,54),(-491,-338),(133,113),(224,249)]):
        col=int(key(x));row=int(key(y))
        r,c=np.mgrid[max(0,row-421):row+421,max(0,col-421):col+421]
        score=(1.-np.hypot(r-row,c-col)/780.)*minimum_filter(meadow[r,c]&(border[r,c]>4.),size=18)
        j=np.unravel_index(score.argmax(),score.shape)
        if score[j]<=0.:continue
        y=r[j];x=c[j];z=h[y,x]
        print('grass',i,AX[x],AX[y],round(z,2))
        point(AX[x],AX[y],z,4120+i,(.27,-.62,.394),(-.114,.419,.038),.261,71.)
        point(AX[x],AX[y],z,4130+i,(.288,-1.59,1.701),(-.48,4.17,.426),2.815,79.)
    trees=read(ROOT/'build/green/flared.json')
    for i,(x,y) in enumerate([(-578,63),(-444,-316),(124,149),(235,193)]):
        u=min([n for n in trees if not n['paved'] and n['radius']>.52],key=lambda j:np.hypot(j['t'][1]/100-x,j['t'][0]/100-y))
        a=u['t'];x=a[1]*.01;y=a[0]*.01
        point(x,y,u['top'],4140+i,(.93,-1.28,.847),(.11,.16,.436),.87,72.)
        point(x,y,u['top'],4150+i,(2.13,-5.67,1.69),(.202,.431,2.891),.211,78.)
    for i in [14,36,47]:
        _,t,x,y,z,*_=read(SURF)['bollard'][i]
        point(x,y,z,4160+i//10,(-1.879,-2.547,1.604),(.712,.742,.784),.077,81.)
    csv_view(shots,'Verge')
    cases=[s for s in shots if (s[1]-4100)%10 in (0,1,3,4) and s[1]<4120 or s[1] in (4122,4141,4163)]
    csv_view([[weather]+s[1:]for weather in [6,1,5] for s in cases],'Storms')
    print('samples',len(shots),len(cases)*3)
if __name__=='__main__':main()
