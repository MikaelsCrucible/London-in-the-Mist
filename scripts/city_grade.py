"""Continuous road grade with rigid eaves on inclining streets.
Keep an entire capped extrusion together: the survey triangulation includes
disconnected cornices, lofts, plant and mansards AFTER each primary prism.
A few OSM properties are in separate parts. Never join across triangles.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import pack as pk,levels as lv
TERRAIN=(0,75,76,78,2839)
PRISMS=tuple(j for j,a in enumerate(pk.objs) if a['layer'][:3]in ('30f','30h')and a['name'].startswith(('London • skyline','Roof clusters')))
def roof_groups(b):
    p=b['p'];f=b['f'];low=p[:,2]<1.001
    begin=low&np.r_[True,~low[:-1]]
    starts=np.flatnonzero(begin)
    ends=np.flatnonzero(low&np.r_[~low[1:],True])+1
    group=np.cumsum(begin)-1
    assert np.max(np.ptp(group[f],axis=1))==0
    return low,group,starts,ends
class Grade:
    def __init__(self,w):
        self.levels={}
        self.b=w.cut
        self.x=self.b.x
        self.stats=w.stats
        self.b.terrain=self
        self.b.vacant={}
        import hosted
        self.suppress=hosted.hide() if getattr(w,'hosted',None) else {}
        x=self.x
        xy=x.p[:,None,:]+x.t[:,None,:]*x.L[:,None,None]*np.asarray([.095,.293,.50,.707,.905])[None,:,None]
        dz=lv.grade(xy)
        z0=x.ground.copy()
        self.before=x.road.copy()
        assert abs(dz[x.central]).max()<.01
        x.road=x.road.astype('d')+dz
        x.roof=np.where(x.roof>0.,x.roof+dz,0.)
        x.ground=np.median(x.road,axis=1)
        x.gradevar=np.ptp(x.road,axis=1)
        x.survey_grade=self.elevation
        for obj in PRISMS:
            self.profile(obj)
        self.lift=x.ground-z0
        self.stats['rigidPrismGroups']=sum(len(u)for u in self.levels.values())
        self.stats['relocatedTerrainWalls']=int(np.sum(abs(self.lift)>.005))
        self.stats['wallGradeExtentsCm']=int(np.ptp(self.lift)*100.)
        np.savez(pk.root/'public_levels.npz',before=self.before,road=x.road,ground=x.ground,
                wallhead=x.ground+x.househeight,relief=self.lift,wall_slope=x.gradevar)
        pk.log('Register street profiles',len(self.levels),self.stats['relocatedTerrainWalls'],'walls')
    def elevation(self,i,u):
        x=self.x
        if x.gradevar[i]<.015:return float(x.ground[i])
        extent=u/x.L[i]
        original=np.interp(extent,(.095,.293,.5,.707,.905),self.before[i])
        return float(original+lv.grade(x.p[i]+x.t[i]*u))
    def profile(self,obj):
        x=self.x
        b=pk.prep(pk.objs[obj],True)
        p=b['p'];f=b['f']
        low,groups,starts,ends=roof_groups(b)
        # Grade for each prism from its bottom corners. Protect the inherited
        # horizon beyond the surveyed region. Even split or clipped polygons
        # receive ONE top position and a sufficiently deep foundation.
        if obj in self.suppress:
            import hosted
            self.b.vacant[obj]=hosted.omit(groups,f,self.suppress[obj])
            self.stats['duplicateSubdivisionFaces']+=int(self.b.vacant[obj].sum())
        g=groups[low]
        xy=p[low,:2]
        dz=lv.grade(xy)
        fades=1.-lv.smooth((lv.outward(xy)-106.)/282.)
        parts=len(starts)
        assert np.all(g>=0) and len(starts)==len(ends)
        base=np.bincount(g,weights=dz*fades,minlength=parts)/(ends-starts)
        lo=np.full(parts,np.inf);hi=-lo.copy()
        np.minimum.at(lo,g,dz*fades);np.maximum.at(hi,g,dz*fades)
        head=p[ends,2].copy()
        adjust=np.zeros(parts,'d')
        walls=np.flatnonzero(x.w[:,6]==obj)
        fc=x.w[walls,8].astype('i')
        which=groups[f[fc,0]]
        assert np.all(which>=0)
        assert np.allclose(head[which],x.w[walls,4],atol=.004)
        for j,g in zip(walls,which):
            target=self.b.heights.get(int(j))
            if target is None:continue
            h=target-head[g]
            if abs(adjust[g])<.001:adjust[g]=h
            elif abs(adjust[g]-h)>.109:
                self.stats['sharedRoofDisagreement']+=1
        # Record the true AOD before comparing occluding elevations. Keep
        # a marginal building tall enough for its existing apertures.
        total=head+adjust+base
        total=np.maximum(total,5.12+hi+np.minimum(3.184,np.maximum(1.12,head+adjust-5.12)))
        change=total-head
        self.levels[obj]=change
        x.househeight[walls]=total[which]-x.ground[walls]
        x.w[walls,4]+=base[which]
        for i,g in zip(walls,which):
            if abs(change[g])>.00009 or i in self.b.heights:
                self.b.heights[int(i)]=float(total[g])
                self.b.objects[obj].add(int(i))
    def assemble(self,obj,b):
        """Translate ALL roof components. The old ground vertices stay
        below the road even at the cut bank. Never tilt roof plant."""
        if obj not in self.levels:return b
        low,groups,starts,ends=roof_groups(b)
        p=b['p'];change=self.levels[obj]
        assert len(change)==len(starts)
        top=~low&(groups>=0)
        p[top,2]+=change[groups[top]]
        self.stats['uncoupledRoofVerticesMoved']+=int(np.sum(abs(change[groups[top]])>.004))
        return b
    def transform(self,j,a,b):
        if j in (714,716,717,718,719,720):
            import river_profile,street_trees
            if street_trees.extended(pk.stage) and '--with-river-spans' in __import__('sys').argv:return river_profile.replace(j,b)
        if j in TERRAIN:
            import street_trees
            return lv.transform(b,far=j==2839,outer_streets=street_trees.extended(pk.stage))
        if j in self.levels:
            self.assemble(j,b)
        elif j in (2837,2840):
            p=b['p'];p[:,2]+=lv.grade(p)*(1.-lv.smooth((lv.outward(p)-106.)/282.))
        if j in self.b.objects:return self.b.patch(a,b)
        if j in self.b.vacant:return pk.choose(b,np.flatnonzero(~self.b.vacant[j]),np.zeros(3))
        return b
