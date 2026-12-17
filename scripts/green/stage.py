"""The only inputs are the frozen City_30 and the explicitly listed Green modules."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import *
import film_stage as stage
stage.BASE=FROZEN
stage.LAYER=z.LAYER
if __name__=='__main__':
    assert len(sys.argv)>2
    for k in sys.argv[2:]:
        q=read(z.LAYER/(k+'.json'))
        assert q['name']==k and (q['actors'] or q.get('live') or q.get('avatar') or q.get('motors') or q.get('casual') or q.get('excursionRefit'))
    from instances import apply
    from moving import install
    def augment(*args):
        apply(*args)
        install(*args)
        if any(p.get('premises') for p in args[0]):
            import highstreet
            highstreet.install(args[0],args[1])
        if any(p.get('afterCuts')for p in args[0]):
            from scalpel import apply as openings
            openings(*args)
        if any(p['name']=='EmbankmentStair'for p in args[0]):
            from landed_route import apply as profiles
            profiles(*args)
    stage.overlay(sys.argv[2:],sys.argv[1],'Green',augment)
