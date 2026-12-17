"""Narrow practicals registered at the modelled shelf, selected by the
existing light manager. No global exposure changes or new far lights."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))

from film_zone import permitted
from film_trade import *
def spot(p,h,x,y,z,tx,ty,tz,power,degrees,tint=(1.,.811,.561),origin=None,name='display'):
    org,a=(h.p,h.a)if origin is None else origin[:2]
    def world(q):return rotate(a,'z')@np.array(q)+org
    loc=world((x,y,z));aim=world((tx,ty,tz))
    axis=(aim-loc)/np.linalg.norm(aim-loc)
    norm=rotate(a,'z')@np.array([1.,0.,0.])
    axis2=norm-axis*(norm@axis);axis2/=np.linalg.norm(axis2)
    assert permitted(np.vstack([loc[:2],aim[:2]])).all(),h.name
    p.lamps.append(dict(name='Hospitality | '+name+' | '+h.name,kind='SPOT',at=pk.xyz(loc),
                        forward=axis[[1,0,2]].tolist(),up=axis2[[1,0,2]].tolist(),color=list(tint),watts=power,
                        night=False,radius=3.6,w=0.,h=0.,cone=degrees,track=-1))
def head(m,x,y,z,col=INK):
    m.band(x,y,z+.146,.012,.222,col,8)
    m.band(x,y,z+.043,.048,.084,col,12,.041)
    m.band(x,y,z,.041,.009,'Lamp globe',11)
def build():
    homes=shops(0,21)
    data={
      0:[(4.37,1.162,3.26,4.37,1.46,1.438,172,46),(9.559,.757,3.27,9.559,1.7,1.41,176,46)],
      1:[(2.261,.743,3.3,2.261,1.422,1.276,173,45)],
      2:[(5.832,.292,2.839,5.232,.72,1.384,184,49),(9.774,.241,2.839,10.037,.765,1.344,201,48)],
      3:[(.979,.096,2.548,1.05,.483,.991,126,39),(3.939,.173,2.561,3.964,.607,1.037,134,42)],
      4:[(2.381,.234,2.331,2.447,.488,1.11,104,44)],
      5:[(4.961,.419,2.941,4.841,1.266,.961,226,42),(9.967,.298,2.941,9.914,1.348,.919,226,43)],
      6:[(1.138,.503,2.461,1.117,1.464,.918,245,47)],
      7:[(.957,.254,2.073,.97,.616,1.323,176,49)],
      8:[(5.918,.211,2.065,6.185,.632,1.382,189,54),(3.36,.612,2.533,3.274,2.077,.953,201,52)],
      9:[(2.095,.213,2.317,2.104,.582,1.313,137,49)],
      10:[(1.111,.515,2.563,1.117,1.376,.872,224,46),(4.068,.903,2.544,3.752,2.073,.936,181,47)],
      11:[(1.136,.883,2.274,1.159,1.314,.941,228,51),(4.156,.679,2.583,3.959,1.664,.932,183,43)],
      12:[(1.422,.312,2.44,1.332,.535,1.139,165,45),(4.227,.356,2.551,4.268,1.886,1.078,166,46)],
      14:[(1.35,.602,2.69,1.21,1.45,.884,254,49),(7.023,.584,2.69,7.16,1.452,.884,244,48)],
      15:[(1.344,.258,2.278,1.362,.534,1.096,126,38)],
      16:[(.859,.142,2.294,.836,.549,1.275,131,41),(3.37,.201,2.319,3.311,.589,1.36,113,42)],
      17:[(1.694,.418,2.294,1.771,.997,1.123,185,58)],
      19:[(4.191,-.031,1.843,4.246,.35,1.035,81,51),(5.76,.047,1.818,5.886,.195,1.069,89,42)],
      20:[(5.423,3.797,2.143,5.393,3.79,.927,188,52),(12.733,3.797,2.143,12.731,3.823,.927,173,51)]}
    p=begin('Fittings',homes)
    for i,lamps in data.items():
        h=homes[i]
        for unit in lamps:
            spot(p,h,*unit,tint=(1.,.921,.788)if i in (3,9,12,15,16,19)else(1.,.763,.497))
            if i not in (7,8,19,20):
                x,y,z=unit[:3];head(h.m,x,y,z)
                # Slim mount to the nearest frame.
                h.m.tube((x,y,z+.232),(x,.045,z+.232),.011,INK,7)
        h.commit(p)
    p.notes.append(dict(count=len(p.lamps),spots=[s['name']for s in p.lamps],interpretation='Reconstructed warm task lighting, limited to the local selected fittings.'))
    p.save()
if __name__=='__main__':build()
