import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Typeset the game's logotype at 4x using locally available metal type.
Only the rendered six-letter title goes into the game, not a font file.
"""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
R=Path(__file__).resolve().parents[2]
OUT=R/'build/green/Wordmark.bgra'
def build():
    w,h=2048,416
    f=Path('C:/Windows/Fonts/BASKVILL.TTF')
    if not f.is_file():f=Path('C:/Windows/Fonts/times.ttf')
    mask=Image.new('L',(w,h))
    pen=ImageDraw.Draw(mask)
    text='THAMES'
    font=ImageFont.truetype(str(f),409)
    widths=np.asarray([pen.textlength(q,font=font) for q in text])
    r=np.asarray([.9,1.02,.94,.996,1.08])
    spacing=r*((w-36-widths.sum())/r.sum())
    x=18
    for i,q in enumerate(text):
        pen.text((round(x),343),q,font=font,anchor='ls',fill=255)
        if i<5:x+=widths[i]+spacing[i]
    assert mask.getbbox()[0]>2 and mask.getbbox()[2]<2048
    bg=np.full((h,w,4),255,'u1');bg[:,:,3]=np.asarray(mask)
    bg.tofile(OUT)
    print(mask.getbbox(),OUT.stat().st_size)
if __name__=='__main__':build()
