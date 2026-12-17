import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""The mobile kiosk currently visible in the Queen's Walk reference. Keep id stable for staged builds."""
from frying import *
from finish import dress
def build():
    h=frame(1660).child('Queen’s Walk mobile caterer',4.772,-4.34,.008,.128)
    p=Package('Chippy',['https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=51.5048116%2C-0.1188685&heading=108','Mobile pitch, June 2026 imagery. Original artwork, interpreted typography and kitchen.'])
    m=Surface();c=Module();r=Random(9362)
    coach(m);pitch(m);kitchen(p,h,m,r)
    c.box((-.738,0,1.219),(3.025,1.979,2.438),JET)
    c.box((1.416,0,1.129),(1.312,1.948,2.257),JET)
    c.box((2.121,.0,.729),(.336,1.714,1.427),JET)
    c.box((-.753,-1.142,.66),(2.937,.321,1.013),JET)
    for x,y0,s in [(1.437,-1.617,1),(-2.146,-1.661,-1)]:
        a_frame(m,r,x,y0,s*.17,s>0)
        c.box((x,y0,.592),(.637,.42,1.184),JET,rot=rotate(s*.17,'z'))
    h.add(p,dress(m,'cab',rays=44,scale=5.29,over={'Dark glass':11,'Gunmetal':2,'Corn':6,'Ivory':3}))
    collision(p,c,h.p,h.a,h.name)
    p.notes=['Short front overhang, formed roof, pressed flanks, inset split glazing, etched menu boards, individual lamp lenses and a shallow awning. No copied map textures.']
    p.save()
    csv_view([h.view(4300+i,u[:3],u[3:6],u[6],u[7])for i,u in enumerate([(3.606,-4.746,1.644,-.337,-.432,1.612,67,1),(-1.54,-5.621,1.651,-.713,-1.,2.197,64,1),(.147,-2.231,1.615,-1.16,-.394,1.486,78,1),(-3.901,-3.544,1.728,-1.13,.011,1.755,72,1),(3.29,-2.173,.873,1.827,-.491,.998,68,1),(3.671,-5.147,1.651,-.348,-.324,1.629,71,5),(.221,-3.119,1.662,-.621,-.918,2.711,74,1)])],'ChipShop')
if __name__=='__main__':build()
