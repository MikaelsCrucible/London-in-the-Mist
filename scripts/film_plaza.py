"""Bounded detail inside the public-facing glazing on Swiss Court and
Wardour Street. The retail fittings and restaurant props are interpretive."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_trade import *
from film_tracklight import spot
from film_landings import glass
from equipment import decanter
from planters import leaves,unit
def hotel(m,w):
    # Laminated doors, inlaid threshold, metal dividers and the inner reveal
    # at 10 Wardour Street. Keep the recessed portal clear.
    with basis(m,25.543,.383,.075):
        for s in [-1,1]:
            for i in range(18):
                z=.176+i*.213
                for j in range(9 if s<0 else 2):
                    xx=s*(1.958+.312*j)
                    a=(j+i*.127)*.92
                    # Stainless relief in the dark vertical screen
                    m.tube((xx,.0,z),(xx,-.046,z),.049,INK,10)
                    m.tube((xx,-.048,z),(xx,-.051,z),.032,'Bronze fins'if j%3 else 'Dichroic rose',10)
                    m.tube((xx+.019*cos(a),-.047,z+.019*sin(a)),(xx+.021*cos(a),-.06,z+.019*sin(a)),.007,STEEL,7)
            m.box((s*1.766,.021,1.51),(.046,.126,3.026),STEEL,.009)
            m.box((s*1.766,-.035,1.51),(.009,.021,2.689),'Dichroic rose',.003)
            for i in range(11):
                x=s*1.021
                m.box((x,1.248+i*.146,.057),(1.937,.019,.023),STEEL,.003)
            for j in [0,1]:
                x=s*(1.513+j*2.216)
                m.band(x,-.456,.048,.109,.018,STEEL,19,.09)
                m.band(x,-.456,.059,.087,.011,'White tube',22)
        m.box((.0,.947,.042),(3.148,1.182,.019),'Black rubber',.003)
        for j in range(37):
            m.box(((j-18)*.079,.779,.056),(.029,.824,.009),INK,.002)
        for i in range(9):
            x=(i-4)*.351
            m.box((x,.012,3.105),(.304,.129,.072),'Mullion',.005)
            m.box((x,-.051,3.112),(.276,.018,.019),'Dichroic rose',.003)
        catch(m,-1.924,-.072,1.146,STEEL)
def catering(m,w):
    with basis(m,.0,.383,.452):
        for j,x in enumerate([.572,7.555,10.221,13.176,16.476]):
            for y in [1.692,4.863]:
                q=x+(.79 if y>2 else 0.)
                for s in [-1,1]:
                    u=q+s*.222
                    m.band(u,y,.812,.089,.018,'Teak',13)
                    m.band(u,y,.828,.081,.022,'Cafe gold',13)
                    m.band(u,y,.844,.087,.016,'Privet',13)
                    m.band(u,y,.872,.076,.041,'Roast',13)
                    m.band(u,y,.894,.083,.011,'Cayenne',13)
                    sphere(m,u,y,.92,.087,.082,.041,'Tangerine',14,7)
                    for a in range(8):
                        sphere(m,u+.049*cos(.785*a),y+.039*sin(.785*a),.954,.007,.003,.002,PAPER,7,4)
                    m.band(u,y,.977,.0026,.105,BRASS,6)
                glass(m,q,y-.23,.778,'Amber glass')
        for a in np.arange(.933,17.439,.461):
            decanter(m,a,7.46,1.216,.069,.281,.24,'Amber glass',BONE,STEEL)
        # A directional strip at the bar facing in, away from the pavement.
        for x in (2.243,8.144,13.314):
            m.box((x,7.171,.954),(4.983,.029,.024),'Interior light',.004)
    for i in [-1,1]:
        u=4.132+i*1.61
        m.frame(u,.216,2.038,.793,1.018,.031,.063,'Old gilt',.003)
def displays(m,w):
    shades=['Fire engine red','Azure candy','Green candy','Sunflower gloss','Roast','TPT orange']
    r=Random(890949)
    with basis(m,.0,.383,-.252):
        # Two free-standing pick-and-mix counters behind the storefront.
        # Leave the yellow doorway axis at 13.258 fully unobstructed.
        for a in (4.607,18.663):
            m.box((a,1.618,.493),(3.062,.706,.995),'Sunflower gloss',.03)
            for z,c in [(.123,'Roast'),(.928,'Fire engine red')]:
                m.box((a,1.262,z),(3.033,.051,.109),c,.011)
            m.box((a,1.613,1.03),(3.081,.801,.106),PAINT,.03)
            for j in range(10):
                x=a+(j-4.5)*.284
                m.box((x,1.609,1.124),(.256,.566,.294),shades[j%6],.007)
                m.box((x,1.324,1.321),(.269,.008,.348),'Plate • shop')
                for k in range(18):
                    sphere(m,x+r.uniform(-.102,.102),1.392+(k//6)*.122+r.random()*.096,1.285+r.uniform(-.009,.042),.031,.026,.021,shades[(j+int(r.random()>.8))%6],8,5)
                m.box((x,1.286,1.041),(.134,.022,.058),C,.005)
                m.box((x,1.271,1.043),(.077,.01,.019),shades[j%6],.003)
                for d in (-1,1):m.box((x+d*.14,1.62,1.292),(.019,.606,.425),STEEL,.003)
            m.box((a,1.602,1.511),(3.034,.649,.027),'Plate • shop',.007)
            m.box((a,1.27,1.509),(2.968,.046,.031),MILK,.005)
            for j in range(5):
                x=a+(j-2)*.527
                m.tube((x,1.281,.557),(x,1.247,.557),.174,PAINT,22)
                m.tube((x,1.276,.557),(x,1.198,.557),.156,shades[(j+3)%6],20)
        for u in (6.841,18.23):
            for j in range(16):
                t=j*pi/8
                with basis(m,u+.538*sin(t),5.154-.538*cos(t),1.969,t):
                    m.box((.0,.0,.0),(.217,.056,.21),shades[j%6],.017)
        for s in [-1,1]:
            xx=13.258+2.49*s
            m.box((xx,-.543,.042),(.254,.113,.083),STEEL,.013)
            m.box((xx,-.565,1.521),(.053,.076,2.412),'Corn',.006)
BRASS='Bell metal'
def build():
    h=shops(21,21)[0];p=begin('Plaza',[h])
    h.corner(p,0,hotel)
    h.corner(p,0,catering)
    h.corner(p,2,displays)
    for k in (4.607,18.663):
        spot(p,h,k,1.224,2.976,k,1.968,1.156,256,51,(1.,.955,.888),h.frontage(2))
    for k in (7.555,10.221,13.176,16.476):
        spot(p,h,k,1.619,2.584,k,2.076,1.258,169,42,origin=h.frontage(0))
    p.notes.append(dict(sites=[h.name],parts={'drinks':46,'colouredDisplayBins':20,'portalReturn':1},interpretation='Independent detail on the surveyed polygon. Fixtures based on public-facing retail and hotel precedents. No invented tenants.'))
    p.save()
if __name__=='__main__':build()
