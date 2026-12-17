"""Named, ordered still editions. Time in frames, with 1 as the first exposure.
First selection prioritises 12 different static cameras and all six atmospheres.
Selections can be passed to plates.py with --takes, preserving resumable PNG files.
"""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[1]
SKIES=['','阴天雨后','清晨薄雾','黄金时刻','蓝调时刻','雨夜','晴朗日光']
PLATES=[
 ('01:1:1','金禧桥，朝向上游','The protected view','从 17A.2 观景点望向上游，画面左边是伦敦眼，右边是议会塔楼。'),
 ('02:1:368','郡政厅前的弧线','County Hall','从西敏桥下游侧望向南岸。人行道和码头之间隔着一片灰褐色的潮水。'),
 ('03:1:421','女王步道回望','The Queen’s Walk','隔着石堤望向桥拱和伊丽莎白塔，视线高出步道约 1.69 米。'),
 ('11:4:1','开往坎伯韦尔','The crossing','在下游侧的人行道上向西看，路灯、车灯和路缘积水逐一亮起。'),
 ('04:3:756','西敏宫的最后一缕光','Anston stone','沿河立面的扶壁和窗格分成几层，维多利亚塔与钟楼守在两端。'),
 ('25:1:1','轮下','Under the wheel','站在轮体北侧仰拍轮缘、桁架和索束。远处的座舱仍然水平。'),
 ('09:2:1030','西敏寺的清晨','North transept','从议会广场一侧看北耳堂，薄雾中还能辨认玫瑰窗与入口的层次。'),
 ('97:1:616','桥腹','Below Westminster','低于桥面数米的机位从水面看中央跨，铁肋、拱脚与桥墩延伸至视线两侧。'),
 ('118:3:858','金线与珐琅','Clock chamber','近看两面钟盘、蓝色细部和金色饰边。指针与钟盘可以分开编辑。'),
 ('13:5:1423','夜航','The river after dark','从兰贝斯一侧回望河湾，轮缘、沿岸灯光和议会立面隔水相接。'),
 ('05:6:24','广场街口','Parliament Square','在议会广场的街口向上看，太阳照亮塔身。'),
 ('76:1:1','雨停后的露台','Riverside Terrace','南岸餐厅门外，遮阳棚下的桌椅、玻璃后的陈设和路面反光交叠。'),
 ('F:3:858','钟面与轮缘','The dial and the wheel','贴近塔身转向东面，远处的伦敦眼从屋檐外露出来。'),
 ('F:1:149','近处的座舱','The near rim','与正在移动的座舱近距离并行，隔着玻璃看到座椅和乘客。'),
 ('F:4:1217','穿桥之前','Late boat','从下游迎向桥孔里的客船，暖光沿着桥侧散开。'),
 ('16:1:23','同一处栏杆','River prospect','从 17A.2 原地向左转约 17.7°，换用 25 毫米镜头向河心取景。'),
 ('80:1:1','三盏灯','Trefoils and gold','绿色铸铁、冠饰和玻璃灯罩，背后是伦敦眼的轮廓。'),
 ('131:3:971','沿着白厅街','On Whitehall','从白厅大街向南拍，门洞和路树交替遮住远处的钟楼。'),
 ('308:1:1','街角的红狮','Derby Gate','近看木框、金色招牌和酒馆灯光，沿左侧街巷可绕到侧墙。'),
 ('116:4:1065','蓝色河湾','Palace at dusk','从河上看议会长立面与水中的灯影。'),
 ('53:1:1','舱内向西','A seat above the city','玻璃、座椅与骨架围成室内空间，窗外仍是同一座城市。'),
 ('290:1:1','金鹰与轮缘','Across the embankment','从西岸仰望金色的鹰翼，远处是摩天轮。'),
 ('35:5:31','音乐厅亮灯','Festival Hall','从河畔路树之间望向音乐厅，夜色里保留挑檐下的通透感。'),
 ('50:1:1','伦敦车流','A black cab','桥面上的低机位，出租车与 148 路双层巴士迎面而来。'),
 ('F:4:1101','查令十字的晚班车','London terminus','两条金禧步行桥之间，通勤列车越过亨格福德桥。'),
 ('F:5:1511','夜雨过河','Rain over the bend','从金禧桥上空向西敏方向抬升，河中央的游船驶向上游。'),
 ('99:2:57','雾中斜索','The footbridge','从金禧桥沿桥面方向看斜索、桥塔和通往南岸的行人。'),
 ('33:4:258','站口','Westminster station','桥街地铁站的圆形标识与入口，右侧是街角的行人信号。'),
 ('317:1:1','窗台下','Along the sill','从墙边斜看白厅大街，石窗套、雨痕和路缘落叶在同一个视野里。'),
 ('39:1:1','沿郡政厅前行','The riverside frontage','南岸的首层店面、路灯、树冠和临水人流。'),
 ('124:6:61','钟塔修复色','Ayrton light','以日光观察浅色石材、深蓝钟面线条和飞檐。'),
 ('93:1:45','站在塔下','At the foot of the tower','离开桥面，沿墙体回望高处的凸出窗格与尖顶。'),
 ('F:1:612','驶入阴影','The river span','在桥下靠近水线，中央桥孔框出上游的建筑。'),
 ('09:5:1144','傍晚的北门','The north doors','相同机位转到雨夜，玫瑰窗下方的石材在暖光中显出深度。'),
 ('F:1:206','轮缘与公寓','Southbank Place','从轮缘看向南岸新街区，在不同时期的建筑之间量出高度差。')]
def book():
 rows=[]
 for i,(spec,zh,en,detail) in enumerate(PLATES,1):
  cam,w,f=spec.split(':')[:3]
  path='TH_'+cam+'_w'+w+'_%04d.png'%int(f)
  rows.append(dict(number=i,key=spec,cam=cam,weather=SKIES[int(w)],world=int(w),frame=int(f),title=zh,en=en,note=detail,file=path))
 return rows
if __name__=='__main__':
 start=int(sys.argv[1]) if len(sys.argv)>1 else 1
 end=int(sys.argv[2]) if len(sys.argv)>2 else len(PLATES)
 print(','.join(r[0] for r in PLATES[start-1:end]))

