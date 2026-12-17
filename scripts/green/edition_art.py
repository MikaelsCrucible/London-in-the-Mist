"""Pack the HUD atlas from the project's own six camera captures and typeset the new title."""
from pathlib import Path
import shutil,math
from PIL import Image,ImageDraw,ImageFont
import numpy as np
R=Path(__file__).resolve().parents[2]
def pack(name,art):
    path=R/'Thames/Content/Survey'/name
    path.write_bytes(art.convert('RGBA').tobytes('raw','BGRA'))
    shutil.copy2(path,R/'build/chiswick/Survey'/name)
def main():
    logo=Image.new('RGBA',(2048,416),(255,255,255,0))
    pen=ImageDraw.Draw(logo)
    font=ImageFont.truetype('C:/Windows/Fonts/STZHONGS.TTF',394)
    for j,c in enumerate('\u96fe\u5cb8\u4f26\u6566'):
        b=pen.textbbox((0,0),c,font=font)
        pen.text((219+537*j-(b[2]+b[0])*.5,207-(b[3]+b[1])*.5),c,font=font,fill='white')
    pack('London.bgra',logo)
    src=['Court21','RainSky','RainSky','FirstBlue21','RainSky','RainSky']
    # The large preview and six small swatches share a single resident texture.
    atlas=Image.new('RGBA',(2048,3072),(0,0,0,0))
    for i,d in enumerate(src):
        shot=Image.open(R/f'captures/{d}/W{i+1}_C001.png').convert('RGB')
        assert shot.size==(2560,1600)
        # Keep the whole wheel above the embankment, fade to ink under the labels.
        panorama=shot.crop((0,373,2240,1073)).resize((1536,480),Image.Resampling.LANCZOS)
        v=np.clip((np.arange(1536)-721)/812,0,1)
        v=v*v*(3-2*v)
        a=np.array(panorama).astype('f')
        a=(a*(1-v[None,:,None])+v[None,:,None]*[18,33,41]).round().astype('uint8')
        panorama=Image.fromarray(a)
        atlas.paste(panorama,(2,512*i+2))
        thumb=shot.resize((480,300),Image.Resampling.LANCZOS)
        atlas.paste(thumb,(1554,512*i+2))
    pack('LondonSky.bgra',atlas)
    # A bespoke wheel, river and mist motif for the packaged game's Windows icon.
    sz=1024
    icon=Image.new('RGBA',(sz,sz),(0,0,0,0))
    pen=ImageDraw.Draw(icon)
    pen.rounded_rectangle((24,24,1000,1000),208,fill='#12222c',outline='#caa774',width=19)
    pen.rounded_rectangle((61,61,963,963),176,outline='#364b53',width=6)
    pen.ellipse((233,132,791,690),outline='#f7d393',width=20)
    for j in range(20):
        r=math.pi*j*.1
        x,y=512+279*math.cos(r),411+279*math.sin(r)
        pen.line((512,411,x,y),fill='#957e5a',width=5)
        pen.ellipse((x-18,y-18,x+18,y+18),fill='#ffdd9e')
    pen.line([(398,721),(512,407),(658,721)],fill='#fff1cf',width=32,joint='curve')
    pen.ellipse((474,373,550,449),fill='#f5cf8d')
    for x0,x1,y in [(151,873,737),(247,772,795),(403,647,848)]:
        pen.rounded_rectangle((x0,y-11,x1,y+11),11,fill='#efd199')
    out=R/'Thames/Build/Windows/Application.ico'
    out.parent.mkdir(parents=True,exist_ok=True)
    icon.save(out,sizes=[(s,s)for s in [16,24,32,48,64,128,256]])
    print('Packaged London lettering, weather atlas and application icon.')
if __name__=='__main__':main()
