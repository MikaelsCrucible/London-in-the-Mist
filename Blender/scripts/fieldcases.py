"""Prepare the comparison gallery with the original aspect ratios, citations and actual Blender PNG metadata.
Do not geometrically align or stretch the photos. Prefer later proofs when a finished plate exists.
"""
from pathlib import Path
import os,csv,sys,hashlib,json,re
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
sys.path.insert(0,str(ROOT/'scripts'))
from platebook import book
cases=[]
def story(group,cam,photo,title,en,detail,test,plate=None,pair=None,slug=None):
 cases.append(dict(group=group,key=cam,reference=photo,title=title,en=en,note=detail,test=test,plate=plate,pair=pair,slug=slug or cam))
story(0,'01','Lon9','金禧步行桥','View 17A.2','沿金禧桥上游侧看，左边是伦敦眼，西敏桥压在远处的水线上。实景照片记录的是桥上另一站位。重建的 01 按官方坐标朝向中央塔，镜头更广，右边多看到一段西岸。','Body_01_w1_0001',1)
story(0,'02','Sight05','西敏桥下游侧','Across to the Eye','从桥的北侧望向南岸，先辨认轮缘相对郡政厅屋顶的高度，再看向码头的斜坡。照片的站位偏西，天空和沿河的住宅楼也显示了不同年份的变化。','Body_02_w1_0368',2)
story(0,'03','Sight10','步道上回望','The Queen’s Walk','沿桥面向西数桥墩，再看三座塔的间距。两边从相近的步道方向拍摄，取景高度、潮位和远端塔楼的重合程度略有不同。','Body_03_w1_0421',3)
story(0,'16','Wes14_B','两岸灯影','Both banks at night','16 与 01 共用落点。夜景检验两岸轮廓和成串的岸灯，注意水面高光的长短与水纹尺度。照片摄于较早年代，照明方案不同。','Gas_16',slug='16night')
story(0,'16','Sight02','同一落点转向河心','River prospect','从 01 向左转约 17.7°，使用 25 mm 焦距。比较轮体的侧向压缩、两座塔的间距，以及它们之间的上游楼群。河上船只和水位分别设定。','NewWing_16_w1_0001',16,slug='16day')
story(1,'55','Lon2','斜撑与索束','The spindle','轮毂外圈的钢索分到两侧，白色支架只从陆地方向升起。两个仰视角度相差较大，可按轮毂、索束、支柱的连接顺序比较。','Tide_55')
story(1,'F149','Lon3','玻璃座舱','The near rim','原照从下方拍摄。重建从舱外近距离跟随，能看到水平地板、端环、舱顶框架和旋转支承。玻璃分缝与检修构件仍有概括。','film/frames/river_0149.png',14)
story(1,'53','Lon4','走到舱内','Inside a capsule','沿中央长椅看向端窗。比较长椅高度、框架遮挡和脚下平直的地板。人物和座舱内饰按站立尺度设计。','Merano_53',21)
story(1,'25','Lon1','站在轮下','Steel and cables','轮缘由多道钢管围合。不同视点能透过桁架看见另一侧索束，座舱的地板不会随轮缘一起翻转。','Jetty_25',6)
story(2,'06','Wes0_B','绿色铁拱','Westminster Bridge','下游一侧可以看见拱肋、桥墩端部、灯座和钟塔的关系。实景拍得更贴近桥身，拱腹占比更大。','Tide_06')
story(2,'80','Wes9_B','三联灯','Triple lantern','两侧灯罩低于中间灯罩，下方的铸铁弧线包住镀金装饰。参考照片偏侧，重建看向下游。花饰和镀金纹样有简化。','audit/80',17)
story(2,'81','Wes11_B','镂空铸铁','Pier ornament','看镂空、纹章和边肋各自的投影。模型保留盾形、横带和深浅层次，盾内的细小纹样为艺术概括。','Iron_81')
story(2,'41','XSouth_0','南岸石狮','The South Bank Lion','浅色狮身立在叠砌的石座上。鬃毛、爪部和面部仍是分块塑形，和实物的精细雕刻有差距。','Chamber_41')
story(2,'10','Pal0','上游侧看西敏宫','The upstream pavement','沿上游侧看钟塔和南端塔楼。河面与桥栏在斜向视角中叠合。路面隔离设施、交通组织和桥灯因拍摄日期有差异。','Study_10')
story(3,'04','Pal3','滨河长立面','The river elevation','从北到南追踪塔楼、屋顶和成排的尖拱窗。近正面的广角照片比重建覆盖更宽，比较连续开间中几个较高的突出部分。','audit/04',5)
story(3,'116','Pal4','暮光下的议会','Palace at dusk','侧翼的暖光在蓝色环境里分出前后。模型灯位和窗灯比例由天气控制，泛光覆盖和色温是本片的设计。','Pierlight_116',20)
story(3,'118','Big3','四面钟盘','Elizabeth Tower','留意深蓝色刻度、乳白色面板与周边的金色饰边。照片用长焦从远处拍摄。重建靠近塔身，能看到转角另一面的指针。钟面从 16 时 38 分起走。','Crown_118',9)
story(3,'119','Pal8','中央塔','Central Tower','中央通风塔以八角塔身升到镂空尖顶。比较从竖向窗格过渡到斜屋面的几道退进。取景高度不同。','Crown_119')
story(3,'121','Pal6','维多利亚塔','Victoria Tower','照片从地面仰视塔身，试拍接近顶部，能分辨四角尖塔、开窗与屋顶旗杆。高处花叶石雕仍为简化几何。','Crown_121')
story(3,'138','Yard1','新宫院','New Palace Yard','沿铁栏向院内看，街角的钟楼和连续拱廊相接。照片记录了整修时的脚手架，模型取修缮后状态。','Chapel_138')
story(3,'139','Yard0','内院拱廊','Members’ arcade','对比首层拱廊、上层窗组和穿过檐口的细柱。模型按开间重复构造装饰，局部石像未逐件雕刻。','Parliament_139')
story(3,'09','Wes12','教堂北耳堂','The north transept','从北门三座尖拱向上看玫瑰窗，再沿侧廊屋面看飞扶壁的节奏。模型保留主要窗花，门洞雕像和浮雕从简。','Gas_09',7)
story(3,'143','Wes0','西侧双塔','The west towers','从两座塔的竖向分格和中部三角山墙辨认西门。近机位仅拍到双塔下段，照片显示完整上部。','Chapel_143')
story(3,'150','Front1','教堂西侧街墙','The Sanctuary','从广场一侧检查街墙的开间宽度、门楼和转角的两座小塔，入口的内侧层次仍可深化。','Gate_150')
story(4,'95','Cou0','郡政厅河立面','County Hall','河面上先看到浅石色的长墙，再看到高于屋脊的绿色塔顶。重建按地块和中部凹口建模，屋顶设备做了合并。','audit/95')
story(4,'68','Cou2','弧形议事厅','The hemicycle','两幅高视点均能看到向内弯曲的柱廊。参考从伦敦眼斜俯拍，试拍从河上平视中部。注意柱廊前沿和屋脊不在同一条弧线上。','Chamber_68')
story(4,'35','XRoyal_0','皇家节日音乐厅','Royal Festival Hall','两层通透的临河幕墙位于弧顶下。树冠遮了部分玻璃，夜间可透过窗格辨认室内灯带。','Gas_35',23)
story(4,'320','Shell1','壳牌中心','Shell Centre','从轮上看塔楼的石材分格、顶层退进和周围新建住宅。照片与测绘的年份有差异，相邻地块取多个时期的资料拟合。','NewWing_320_w1_0001')
story(4,'325','Ward0','圣托马斯医院','St Thomas’ Hospital','河岸一排树后是北翼连续窗带。参考从下游看，模型从河中较近处拍摄。屋面机房给出第二级轮廓。','NewWing_325_w1_0001')
story(5,'129','Hall11','骑兵卫队','Horse Guards','按两翼、入口拱亭、院内钟楼三个层次核对。模型使用了不同的照明，主体间距不依靠合成调整。','pairs/129_B',pair='129')
story(5,'166','Hall12','隔着大门','The inner court','跨过街道，站在门前检查先前被拱亭遮住的中轴门洞，以及铁门与后院之间的空隙。','Mount_166')
story(5,'130','Hall1','宴会厅','Banqueting House','首层基座压低，主要窗组相对高大。可从照片侧面辨认明暗交替的柱式和三角、弧形窗楣。','pairs/130_B',pair='130')
story(5,'183','Hall2','多佛府门廊','Dover House','山墙由数根独立的柱子托起，蓝门后退至台阶顶。斜视时柱身会先后遮住入口。','Paine_183')
story(5,'180','Hall3','圭迪尔府','Gwydyr House','与浅石墙相邻的褐砖建筑采用较简洁的白色窗套，门和上层窗组成中心轴。灰缝和零星污迹仍可更丰富。','Bell_180')
story(5,'186','Hall4','白厅街七十号','70 Whitehall','用基座、低矮栏杆和黑色门扇分出临街空间。门上小型金属附件做了简化。','Paine_186')
story(5,'189','Hall9','外交部与纪念碑','Foreign Office','比较纪念碑背后的连续拱窗、层间石带和檐口。阴天的弱阴影会减小石材凹凸感。','Scott_189')
story(5,'226','Hall10','老陆军部转角','The Old War Office','照片从街上仰望，重建从屋顶拍摄同类圆顶。重点看鼓座开口、屋面肋和基座体量。','Meet_226')
story(5,'231','District12','诺曼·肖楼','Norman Shaw Buildings','照片显示红砖与浅石横带和圆角处的承托。试拍退到对街，便于追踪这些元素怎样延续到端墙。','Rich_231')
story(5,'236','Gate0','里士满府','Richmond House','折线砖墙、浅石横带和高窗是入口最显眼的部分。比较几个凸出的竖向块体，树木分布和灯光为场景设定。','Book_236')
story(5,'212','District1','红狮酒馆','The Red Lion','窄立面顶端弯曲的山墙是识别点。底层的木门、玻璃、黄铜与吧台另设近机位检查。内装为艺术推演。','Pond_212',pair='308')
story(5,'214','District2','议会街店面','Parliament Street','高低不同的几处檐口拼成连续街墙。重建在商铺的一层留出深度，右端可转入德比巷。','Lion_214',pair='263')
story(5,'244','Gate10','德比巷','Derby Gate','沿红狮侧墙看向巷末上跨通道。参考期间右边有围挡，重建按长期建筑外立面处理。','Meet_244',pair='310')
story(5,'249','Gate2','议会街一号','1 Parliament Street','从路口对面检查圆角上方的屋冠和两边展开的浅色街墙。以入口数量和转角分格识别楼栋。','Book_249',pair='240')
story(6,'217','District9','白厅苑','Whitehall Court','对岸的尖顶越过整排悬铃木。照片里的渡船在前景经过。模型简化了高处烟囱与窗花的差异。','Plane_217',pair='315')
story(6,'290','Garden4','金色鹰翼','Royal Air Force Memorial','从维多利亚堤岸将鹰翼放在轮缘内侧，验证两个独立地标的方位。公共雕塑在模型里以低面数羽片近似。','Oak_290',22)
story(6,'296','Steam0','水上餐船','Tattershall Castle','在白厅苑前方辨认深色船壳、桨轮罩和有色烟囱，河边的泊位、舷梯与甲板连接。','Packet_296')
story(6,'307','XVictor0','沿西岸望去','Victoria Embankment','从金禧桥上游一侧回看餐船、悬铃木和钟塔。近岸物体相对于远处塔身的位移能帮助判断景深。','Tyburn_307')
story(6,'279','Garden5','上游的天际线','Vauxhall and Nine Elms','比较几幢远处高层相对河道的次序与高度。背景使用分级几何，未逐层制作立面。','Flora_279')
story(7,'33','XWestmi0','西敏站入口','Westminster station','桥街向北看，闸机和标识退到通风塔建筑的底层。现场照片中的广告和人流随时间变化。','Grade_33',28,pair='33')
story(7,'34','XPortcu0','闸门大楼','Portcullis House','先数屋顶通风构筑物，再看下方的金属竖梃和落地柱廊。实景隔河拍摄，重建靠近桥头。','Tube_34',pair='34')
story(7,'154','Pier0','伦敦眼码头','London Eye Pier','码头引桥由浅色三角结构支起。两幅画面都能看出斜坡与浮台之间的角度。模型采用固定潮位。','Jetty_154')
story(7,'155','Pier5','西敏码头','Westminster Pier','照片从桥上俯视顶棚，试拍靠近水面，可比较浮台、登船位和岸墙的高差。','Clipper_155')
story(7,'163','Pier7','通勤双体船','River service','照片中的客船靠在另一座码头，用来核对船首、长窗和双体结构。模型是同类型的独立设计。','Clipper_163')
story(7,'158','Pier9','观光船','River excursion','对比低船体、两层客舱和开敞后甲板的比例。船上商业标识与舷窗分隔有概括。','Liner_158')
story(7,'324','Coach1','列车内外','Commuter train','实景从过道看座位和顶灯，重建通过侧窗观察座椅和乘客。车体、灯带和内饰按通勤列车的尺度简化。','Coach_324_w4_1089')


def decode(s):
 try:return s.encode('latin1').decode('utf8')
 except Exception:return s
def main():
 reports=[];out=[]
 photos={r['id']:r for r in json.loads(Path('refs/index.json').read_text(encoding='utf8'))}
 poses={r['camera']:r for r in json.loads(Path('docs/poses.json').read_text(encoding='utf8'))}
 with Path('docs/运镜.csv').open(encoding='utf-8-sig',newline='') as f:frames={p['camera']+str(p['frame']):p for p in csv.DictReader(f)}
 plates={p['number']:p for p in book()}
 def sha(file):return hashlib.sha256(Path(file).read_bytes()).hexdigest()
 for row in cases:
  obj=row.copy()
  k=row['key'];r=photos[row['reference']]
  assert sha(r['local'])==r['sha256'],r['id']
  target=Path(row['test'])
  if target.suffix!='.png':target=Path('tests')/target.with_suffix('.png')
  final=False;cmp='pairs/' in target.as_posix()
  if row['plate']:
   high=Path('stills')/plates[row['plate']]['file']
   if high.is_file():target=high;final=True
  if row['pair']==k and not final:
   pair=Path('tests/pairs/'+k+'_B.png')
   if pair.is_file():target=pair;cmp=True
  with Image.open(target) as im:
   im.load()
   width,height=im.size
   info={key:decode(im.info.get(key,'')) for key in ['File','Camera','Frame','Date','RenderTime']}
  info['File']=info['File'].split('\\')[-1].split('/')[-1]
  f=int(info['Frame'] or 1)
  if k in frames:
   p=frames[k]
   assert k=='F'+str(f) and info['Camera'].startswith('Film')
   m={a:float(b) if a not in ('camera','name') else b for a,b in p.items()}
   obj['mapKey']='25'
  else:
   assert info['Camera'].split(' ')[0]==k,(k,target,info)
   m=poses[k]
  stamp=('4K 成片' if final else '电影帧' if k in frames else '同机位对照' if cmp else '制作试拍')
  label=stamp+' · '+info['File'].replace('.blend','')+' / f'+str(f)
  reports.append(dict(id=row['slug'],frame=f,render=target.as_posix(),reference=r['local'],photo_sha256=r['sha256'],sha256=sha(target),capture=info))
  obj.update(pose=m,photo=r,pixels=str(width)+' × '+str(height),edition=label,file=target.as_posix())
  out.append(obj)
 assert len({r['slug'] for r in out})==len(out)
 Path('docs/atlas/photoPairs.js').write_text('window.photoPairs='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
 Path('logs/fieldcases.json').write_text(json.dumps(reports,ensure_ascii=False,indent=1),encoding='utf8')
 print('FIELD NOTES',len(out),'comparisons',len(set(r['reference'] for r in out)),'distinct sources',sum(1 for r in out if r['file'].startswith('stills/')),'4K')
if __name__=='__main__':main()
