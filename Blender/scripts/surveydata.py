"""Cross-check the two native distance arrays and publish individual rays for the local point viewer."""
from pathlib import Path
import os,sys,json,hashlib
import numpy as np
root=Path(__file__).resolve().parents[1];os.chdir(root)
read=lambda f:json.loads(Path(f).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Label, detail, initial map bearing of view axis (clockwise from north), elevation of eye above horizon.
descriptions={
 'rims':('轮缘桁架','Rim truss',84,3,'只看离地较高的轮缘带，避开车站，保留落在半径区间内的离群回波。航测与第一帧的轮转角没有同步。'),
 'frame':('人字支架','A-frame',14,12,'两根斜撑从南岸一侧汇向轴承。转向俯视能分辨支脚间距。框选也会收进缆绳的回波。'),
 'shaft':('轮轴','Spindle',-13,16,'回波局限在轮轴附近的狭长区间，横向窗口覆盖相邻支架和局部拉索。转动视图可看清支架横截面。'),
 'canopy':('登舱雨棚','Boarding canopy',61,22,'以点位高程框住登舱台上部，检查站棚的高度和靠河一侧的位置。地板不在采样高度内。'),
 'central':('议会中央塔','Central Tower',-82,4,'议会官网列出的历史高度与外部屋脊的现代回波有出入。保留原平面中心，按现代航测与南岸多张照片校正外露尖塔。'),
 'lantern':('中央塔上段','Upper lantern',-40,9,'中央塔回波的高处子集。通风孔和石棂由照片辅助定位。回波不足以确定最细尖饰的外形。'),
 'clock':('伊丽莎白塔','Elizabeth Tower',-102,5,'两组数据来自修缮时期，塔身外侧包含临时结构。保留塔钟原形以观察误差，两版未按临时外包面调宽。'),
 'victoria':('维多利亚塔','Victoria Tower',-52,19,'保留石塔主体高度，调整顶部旗杆长度。采用方形窗口框选屋顶，高处回波较少，主体与旗杆宜分开判读。'),
 'vane':('旗杆附近','Flagstaff zone',-90,2,'维多利亚塔中心半径三米的回波，包括旗杆底座和邻近屋面。竖直细杆很少被航测击中，杆长参考议会资料。'),
 'county':('郡政厅铜顶','County Hall',73,9,'基座、风道、八角鼓座和铜皮顶按高程分段。最高处的薄金属风标另参考跨河照片。'),
 'court':('白厅宫苑','Whitehall Court',-103,12,'花园侧屋面，包含两座主亭。旧楼把低露台轮廓延伸到很高的位置，修订版区分了平台边缘、檐线和各层屋脊。'),
 'lanterns':('白厅双亭','Twin pavilions',-103,13,'两座主亭上部的回波是上一组的子集。比较斜顶、四边长烟道、后排高烟囱和顶端小亭的相对高度。'),
 'club':('国家自由俱乐部','National Liberal Club',-115,22,'东端八角塔与相邻低屋面的进深不同。浅色平台背后的俱乐部仍有较大的残差，尤其在后退屋顶一带。')}
def publish():
 js={};report={}
 data={name:np.load('build/distances_'+name+'.npz') for name in ('A','B')}
 logs={name:read('logs/cloud-match-'+name+'.json') for name in ('A','B')}
 sources=np.load('build/landmark_returns.npz')
 for k,(cn,en,b,e,why) in descriptions.items():
  measurements={name:logs[name]['groups'][k] for name in logs}
  field=[];table={'A':{},'B':{}};check=0.
  for year in ('2018','2020'):
   label=k+year
   a,b2=data['A'][label],data['B'][label]
   assert np.array_equal(a[:,:3],b2[:,:3]) and np.array_equal(a[:,:3],sources[label])
   assert np.isfinite(a).all() and np.isfinite(b2).all()
   result=np.column_stack((a,b2[:,3:]))
   field.append(result)
   for name,q in [('A',a),('B',b2)]:
    d=q[:,6].astype('d')
    roundtrip=np.linalg.norm(q[:,:3].astype('d')-q[:,3:6],axis=1)
    check=max(check,float(np.max(abs(roundtrip-d))))
    assert check<.0002
    table[name][year]=d
  both=np.vstack(field).astype('d')
  for name in table:
   table[name]['both']=np.concatenate(list(table[name].values()))
   for group,values in table[name].items():
    stats=measurements[name][group]
    assert stats['n']==len(values)
    for ix,item in ((50,'median'),(75,'p75'),(90,'p90')):
     assert abs(stats[item]-float(np.percentile(values,ix)))<.00005,(k,name,item)
  # Four decimal places retain coordinate precision for the linked comparison. Not a survey accuracy claim.
  js[k]=dict(cn=cn,en=en,bearing=b,elev=e,why=why,source='TQ3080' if k in ('court','lanterns','club') else 'TQ3075',
       measures=measurements,split=len(field[0]),data=np.rint(both*10000).astype('i').ravel().tolist())
  print(k,len(both),round(measurements['A']['both']['median'],3),round(measurements['B']['both']['median'],3))
  report[k]=dict(rays=len(both),max_roundtrip_m=check,flights=list(table['A']),checks='xyz, endpoints, medians and percentiles')
 dest=Path('docs/atlas/returns.js')
 dest.write_text('window.FLIGHTS='+json.dumps(js,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
 Path('logs/return-viewer.json').write_text(json.dumps(dict(groups=report,sha256=sha(dest),bytes=dest.stat().st_size),indent=1),encoding='utf8')
 print(len(js),'groups',sum(v['rays'] for v in report.values()),'rows including subsets')
if __name__=='__main__':publish()
