"""Buildings surveyed as a single polygon across two streets.
Preserve a continuous shared fit-out behind the chamfer. The original
extrusion and collision IDs still remain linked in the survey ledger.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from address_book import load
import streets,neighbourhoods as n,terraces as x
def install(w,key,facets,origin,model,street,title,height,depth,entrances,fronts,photos,note,web,role,scheme,doors=(),props=(),lights=(),sign=''):
    row=w.unit[key];g=row['wing'];loc=row['i']
    assert g==x.wing[origin] and loc in facets and key not in w.cut_units
    w.cut_units.add(key)
    base=float(x.grade(origin,float(x.L[origin])*.5))
    z=base
    surveyed=[];portals=[];spans=[]
    for i in facets:
        length=float(x.L[i])
        assert i not in w.direct and x.wing[i]==g
        w.direct.add(i)
        w.cut.reserve(i,0.,length,z,height,depth,title,True)
        w.cut.bays[i][-1]['wrap']=True
        w.partials[i].append((0.,length))
        w.sections[i].append((0.,length))
        w.height0[i]=height
        ext=fronts.get(i,.223)
        x.stop(i,length*.5,length,z,ext,height)
        if length>.9:w.mirror(i,length*.5,z,length,.158)
        surveyed.append(dict(i=i,l=length,o=x.p[i].tolist(),t=x.t[i].tolist(),offset=round(float(x.grade(i,length*.5)-base),4)))
    for i,u in entrances:
        candidates=sorted((abs(v['u']-u),v['id'],v['u']) for v in w.recorded.get(i,[])if v['id']not in w.used)
        if candidates and candidates[0][0]<.669:
            d,identifier,u0=candidates[0]
            n.record_door(w,i,u,'door_node',role,'',u-u0,identifier)
        else:n.record_door(w,i,u,'photo',role)
        if i==origin:portals.append(float(u))
        spans.append([int(i),round(u-.521,3),round(u+.521,3)])
    for i,u,ww,d in props:
        x.stop(i,u,ww,z,d,1.32)
    for i,u,h,dy,power,span in lights:
        x.fixture(i,u,z+h,dy,title,power,span,True)
    w.rooms[g].append(w.parcels[g])
    for k in photos:
        label='C'+str(k) if type(k)==int else k
        src=load(streets.SOURCE/(label+'.json'))
        w.photos.append(dict(site=title,i=origin,label=label,author=src['author'],date=src['date'],url=src['link'],license=src['license'],licenseURL=src['licenseURL']))
    info=dict(wall=origin,wing=g,place=title,street=street,start=0.,end=float(x.L[origin]),base=z,cell=x.pos(origin,x.L[origin]*.5,0.).tolist(),
              reason=note,method='Measured footprint, sightlines and adjoining facades. Ornament dimensions and fit-out estimated from public views.',
              osm=key,photos=list(photos),references=list(web),entrances=portals,fronts=surveyed,doorStations=entrances,depth=depth,frontLimit=height)
    w.large_parts.append((model,info));w.sites.append(info)
    w.stats['angularFrontages']+=1
    w.stats['foodRegister']+=int(bool(row['fsa']))
    w.stats['businessEntrances']+=len(entrances)
    w.stats['merchantNames']+=int(bool(sign or row['sign']))
    w.stats['shopFrontages']+=1
    w.stats['tenancy_'+row['shape']]+=1
    w.stats['shopDepth3m']+=int(depth>=3.)
    data=dict(row,actualDoorSpans=spans,z=z,h=height,role=role,finish=scheme,depthBuilt=depth,inside=[0.,float(x.L[loc])],
         method='facets joined on measured party lines, door spans reported with wall IDs',evidence=row['evidence']+['photo front','corner'],links=row['links']+list(web))
    if sign:data['sign']=sign
    x.retail_log.append(data)
    return info
