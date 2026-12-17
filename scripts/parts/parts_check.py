"""Self-contained cache and symbol tests. Never changes a production asset."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
from lens import outline,DATA
from reuse import Cache,tree,dump,fingerprint
def run():
    n=0
    def expect(ok,name):
        nonlocal n
        if not ok:raise AssertionError(name)
        n+=1
    f,_=outline(Path('t.py'),'class A:\n    def one(self):\n        return 1\n    def two(self):\n        return 2\n')
    expect(f[1][:3]==['A.one',2,3],'python symbol')
    f,_=outline(Path('u.cpp'),'bool City::Ready()\n{\n return true;\n}\nvoid City::Test() {}')
    expect(f[0][:3]==['City.Ready',1,4],'cpp symbol')
    with TemporaryDirectory(dir=DATA)as tmp:
        base=Path(tmp)
        (base/'build/mesh').mkdir(parents=True)
        (base/'build/public/roads/sheets').mkdir(parents=True)
        tile='build/mesh/T_demo.bin';sh='build/public/roads/sheets/Unit.json'
        (base/tile).write_bytes(b'one');dump(base/sh,dict(meshes=[{'id':'T_demo'}],actors=[{'component':'T_demo'}]))
        (base/'s').write_bytes(b'a')
        (base/'t').write_bytes(b'p')
        task=dict(inputs=['s'],outputs=[sh],cmd=['test.py'],deps=[])
        independent=dict(inputs=['t'],outputs=['t'],cmd=['stable.py'],deps=[])
        def check(t=task,k='asset',parent='a'):
            cc=Cache({},False,base,base)
            result=cc.validate(k,t,dict(parent=parent))
            cc.store();return result[1]
        cc=Cache({},False,base,base)
        expect(check()=='NEW','cold')
        for name,t in [('asset',task),('independent',independent)]:
            state=dict(cc.inputs(t),parents={'parent':'a'})
            actual,m=cc.artifacts(t);dump(cc.stamp(name),dict(inputs=state,outputs=actual))
        cc.store()
        expect(check()=='HIT','warm')
        expect(check(parent='b')!='HIT','dependency')
        expect(check(dict(task,cmd=['diff']))!='HIT','arguments')
        (base/'s').write_bytes(b'new')
        expect(check().startswith('CHANGED'),'script')
        expect(check(independent,'independent')=='HIT','unrelated')
        (base/'s').write_bytes(b'a')
        expect(check()=='HIT','content restored')
        (base/tile).write_bytes(b'poison')
        expect(check()=='OUTPUT CHANGED','changed mesh')
        (base/tile).rename(base/'hold')
        expect(check().startswith('LOST'),'lost mesh')
        (base/'s').rename(base/'moved')
        expect(check().startswith('MISSING'),'missing input')
        ts={'one':dict(deps=['two']),'two':dict(deps=[])}
        expect(tree(ts,['one','two'])==['two','one'],'single execution')
        ts['two']['deps']=['one']
        try:tree(ts,['one']);raise AssertionError('cycle')
        except ValueError:n+=1
    print('PASS',n,'module checks')
