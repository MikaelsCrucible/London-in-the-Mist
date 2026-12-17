"""Additional physical enamels, painted joinery and brick washes.
Tables stored as linear RGB, roughness, metal fraction, clearcoat, lamp gain.
Preserve the unmodified Cycles table, IDs, weather rows and atlas origins.
"""
import json,hashlib,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=R/'build'
T=D/'textures'/'T_Paints.bin'
# 8-bit codes are a close practical match to photographed pigments, not
# on-site spectrometer measurements. Convert IEC sRGB to linear only once.
P=[
('Paifang blue','1b3994',.276,.048,.271),
('Paifang ultramarine','274bc4',.324,.126,.203),
('Paifang jade','0d8a72',.32,.095,.226),
('Paifang glaze','10a2a4',.286,.053,.361),
('Paifang cinnabar','8f2531',.337,.126,.316),
('Paifang gilt','ffce68',.277,.554,.286),
('Paifang tile','d78325',.196,.238,.503),
('Paifang lip','bf6423',.265,.143,.253),
('Paifang enamel','f7f1dd',.263,.143,.309),
('Paifang black','241c22',.29,.154,.456),
('Lantern silk','ef1824',.413,.011,.123,.62),
('Lantern gold','ffca2c',.341,.354,.111,.164),
('Bread lettering','9d3248',.31,.126,.214),
('Bread canopy','f16539',.57,.015,.006),
('Ivory lacquer','fdedd2',.296,.083,.253),
('Occluded cream','d8c7a4',.49,.012,.06),
('TPT orange','ec652b',.304,.106,.157),
('Bunsik lemon','ffd01e',.342,.043,.273),
('Bunsik letters','1459bc',.297,.171,.269),
('Pocha red','b03835',.501,.026,.047),
('Pocha green','309747',.289,.117,.319,.161),
('Nanking gold','eaac48',.36,.102,.235),
('Old Town purple','29213f',.42,.062,.203),
('Old Town canvas','2351ac',.451,.009,.025),
('West End door red','861a24',.227,.143,.337),
('West End door wine','500910',.271,.134,.376),
('West End door green','0e372b',.218,.118,.381),
('West End door ink','101b30',.196,.128,.451),
('West End door black','161519',.252,.109,.262),
('West End door sage','6b847a',.295,.063,.181),
('West End door sky','507591',.272,.043,.31),
('Fire engine red','c72f2c',.285,.117,.322),
('Yellow kerb','f8bc19',.463,.018,.135),
('Traffic blue','124bbb',.33,.072,.262),
('Crosswalk white','e4e1d8',.48,.035,.107),
('Black rubber','1f1e22',.656,.012,.0),
('Tea rose','dca6a3',.495,.009,.093),
('Kerb LED','ffdab4',.32,.028,.044,2.125),
('White tube','fff2de',.28,.053,.092,2.553),
('Ruby glass','ee1013',.22,.068,.309,2.04),
('Pine glass','21e5a5',.234,.055,.281,2.15),
('Amber glass','ff9b12',.21,.04,.3,2.124),
('Theatre indigo','201431',.46,.01,.059),
('Canopy bulbs','ffcd76',.136,.041,.391,4.018),
('Fritted veil','d3dcd7',.118,.112,.279),
('Dichroic rose','ff439b',.169,.127,.3,2.85),
('Warm diffuser','ff895b',.22,.17,.435,3.122),
('Sunflower gloss','ffca0a',.228,.036,.419),
('Green candy','1bac4f',.202,.056,.415),
('Azure candy','0090e5',.177,.056,.452)]
def repaint(buf,mats):
    # Guaranteed append-only, previous IDs remain independent of dict order.
    tail={p[0]for p in P}
    base=1+max(v['id']for k,v in mats.items() if k not in tail)
    assert base==462 and base+len(P)<=512
    for i,p in enumerate(P,base):
        name,code,rough,metal,coat,*light=p
        srgb=np.array(list(bytes.fromhex(code)),dtype='d')/255.
        rgb=np.where(srgb<=.04045,srgb/12.92,((srgb+.055)/1.055)**2.4)
        buf[:,i]=0
        buf[0,i]=[*rgb,rough];buf[1,i]=[metal,coat,1.,0.]
        buf[4,i]=[0.,.0026,0.,.5]
        if light:
            for j,scale in enumerate([.272,.195,.387,1.0,.52,.628]):
                buf[5+j,i]=[*(rgb*(light[0]*scale)),light[0]*scale]
        mats[name]=dict(id=i,shader='Glass' if name=='Fritted veil' else 'Solid',linear=rgb.tolist(),roughness=rough,metallic=metal,opacity=1.,tile=0,
            uvScale=1.,textureMix=0.,wet=0.,images=[])
if __name__=='__main__':
    p=D/'materials.json';tex=D/'textures.json'
    data=json.loads(p.read_text(encoding='utf8'))
    bank=np.fromfile(T,'<f2').reshape(16,512,4)
    meta=json.loads(tex.read_text(encoding='utf8'))
    old=bank[:,:462].copy()
    assert hashlib.sha256(T.read_bytes()).hexdigest()==meta['T_Paints']['sha']
    repaint(bank,data)
    assert np.array_equal(old,bank[:,:462])
    bank.tofile(T)
    meta['T_Paints']['sha']=hashlib.sha256(T.read_bytes()).hexdigest()
    for f,v in ((p,data),(tex,meta)):f.write_text(json.dumps(v,ensure_ascii=False,indent=1),encoding='utf8')
    print('Retained original codes 0:461, pigments',len(P),'new total',len(data))
