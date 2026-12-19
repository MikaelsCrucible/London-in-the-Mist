# South Kensington 独立制图

从 `f434708` 分出 `codex/kensington-map`。这一批验证了 Mac 上从公开地理数据到独立三维分块的制作流程。实际游戏仍加载原版 PlaneWalk。没有写入共享 Survey、Thames/Content、性能工具或 Windows 机器。

![从南向北看帝国理工，蓝绿为校区建筑，橙色为女王塔、皇家阿尔伯特音乐厅和三座博物馆](SouthKen.jpg)

*Blender 5.2.1 制图预览。屋顶按测绘数据估算，配色用于识别地块。© OpenStreetMap contributors · Geofabrik · © Environment Agency 2022。*

## 原工程怎样做地图

1. [原件清单](../Blender/docs/地理原件.csv)给出伦敦 OSM、OSTN15 校正网格和英国环境署测绘数据的来源与校验值。[extract.py](../Blender/scripts/extract.py) 用 osmium 读节点、道路和多边形。pyproj 将经纬度变为英国国家格网 EPSG:27700，减去原点 E 530500、N 180000 得到 Blender 局部米坐标，Z 使用海拔米。
2. [prepare.py](../Blender/scripts/prepare.py) 拼接地形 DTM 和含地物的 DSM，在每个建筑轮廓内统计高程。[city.py](../Blender/scripts/city.py) 用 DSM 第 62 百分位估算屋顶，缺测时参考高度、楼层或面积。[paving.py](../Blender/scripts/paving.py) 先取道路标注宽度，再按车道数或道路等级推算，缓冲中心线并合并路口。标志建筑、路缘、铺装和临街细节另有专门脚本。
3. [levels.py](../scripts/levels.py) 对游戏街面做平滑、坡度和河岸处理。[green/core.py](../scripts/green/core.py) 从 14 条线路各向外扩 48 米限定近景加工区。约 0.342 平方公里指近景区，底板和远景更大。旧底板在本地坐标的东西范围为 −2150 至 2150 米，南北范围为 −2150 至 1600 米。
4. [pack.py](../scripts/pack.py) 按层级分组、打包网格，把东、北、高换成 UE 的北、东、高厘米。[SurveyBake](../Thames/Source/ThamesForge/SurveyBakeCommandlet.cpp) 和 [ForgeMap](../Thames/Source/ThamesForge/ForgeMap.cpp) 构建资源与 World Partition 关卡。历史脚本依赖缺失的 raw、材质、Survey、Windows DLL 等中间件，直接改旧脚本的范围无法重建完整关卡。

## 初版白模覆盖到哪里

以 South Kensington 站、Exhibition Road、帝国理工、皇家阿尔伯特音乐厅和三座博物馆为中心，包括 Gloucester Road 站、Harrods 和 Knightsbridge 至 Hyde Park Corner 方向的衔接带。工作范围是两个本地米坐标矩形的并集，面积 2,988,800 m²。它只代表制作范围。

| 区域 | 东向 X | 北向 Y |
| --- | --- | --- |
| 校区和博物馆 | −4480 … −3072 | −1536 … 0 |
| 东接旧图 | −3072 … −2150 | −896 … 0 |

与旧底板共边，未核对原地图边缘的实际高度、路口、远景模型与碰撞。旧版对远处仍有地形混合及天际线，接入时需检查重叠。下文的 [Bayswater 北扩版](#bayswater-北扩数据)已覆盖 Queensway 一带。完整的 City of Westminster 仍在范围以外。

## 在 Mac 复现

在仓库根目录运行。沿用原项目的 Python 库。下列版本为这次验证的环境。需要 curl、uv 和本机 Blender，浏览地图无需联网或启动 Blender。

```sh
uv venv --python 3.12 build/kensington/venv
source build/kensington/venv/bin/activate
uv pip install numpy==2.5.5 shapely==2.2.0 pyproj==3.8.0 osmium==4.4.0 rasterio==1.5.2
python scripts/kensington/build.py --fetch
python -m unittest discover -s scripts/kensington -v
/Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --disable-autoexec \
  --python-exit-code 1 --python scripts/kensington/scene.py -- --preview
```

`--fetch` 只下载缺少的文件到 `build/kensington/source/`。保留这个目录即可离线重建，去掉 `--fetch`。再次运行将重写同名分块、场景和预览，手工编辑前另存副本。输出位于 Git 忽略的 `build/kensington/`。

| 文件 | 用途 |
| --- | --- |
| `tiles/SouthKen.html` | 双击浏览。可搜索英文街名和楼名，例如 Blackett Laboratory，或点选建筑查看估高、来源、OSM 编号和所在分块 |
| `tiles/manifest.json` | 来源、实际 SHA-256、时间、边界、统计和各块 UE 中心坐标 |
| `tiles/SK_i_j.json` | 独立分块，含裁切矢量 features、地面 ground、建筑 buildings。网格顶点为全区统一的局部东、北、海拔米，faces 为从 0 起的索引，materials 与面一一对应。矢量不使用经纬度 |
| `SouthKen.blend`、`SouthKen.png` | 每块一个 Collection，地面与建筑分别成网格。可在 Outliner 按 SK 编号隐藏或显示。PNG 是相机渲染。原工程 Blender 4.5 LTS 读取新版文件的兼容性未验证 |

## 初版分块和验证结果

- [source.py](../scripts/kensington/source.py) 在城区边界外保留 32 米供道路缓冲，跳过地下、室内及桥隧道路。使用 TQ2575、TQ2580 的 1 米高程图，解压后的四个 TIFF 与 OSTN15 均通过原件清单校验。OSM 为 Geofabrik 快照 `2026-12-18T21:21:19Z`，SHA-256 为 `e0da91d1cbc45fd849517dfb8316e69556e84f50ae5547f5e939a7f68fa73982`。它与 1.0 的历史快照不同。latest 链接会变动，精确复现需保留本次 PBF。全伦敦扫描跳过 4 条无可读首环或节点的记录，未能定位其范围。
- [build.py](../scripts/kensington/build.py) 先按图层合并路面，再按 128 米网格裁切，东侧最后一列止于旧底板西界。网格对齐 ForgeMap 的 Urban 尺寸，未生成 UE 分区文件。以 8 米网格和道路边缘共同切分地面，每个顶点取附近 DTM 中位数。道路中心线合计 64.72 公里，步行线 55.31 公里，自行车道 4.89 公里，含双向分离及私人道路，不能视作可通行里程。
- 保留多边形庭院，剔除 3 份重复外环。3,857 个建筑轮廓中，3,823 个以 DSM 估高，12 个以楼层估高，22 个以面积推算。Queen’s Tower、Royal Albert Hall、Science Museum、Natural History Museum、V&A 另按 1 或 2 米间隔采样屋顶起伏。地图显示代表高度，塔尖高度可能不同。其余为平顶体块。植被、设备、测绘年代和轮廓错位都可能影响屋顶。
- 两次从同一份原始输入生成的 188 个 JSON 分块、清单和 HTML 逐字节一致。[测试](../scripts/kensington/test_kensington.py)覆盖路宽和桥隧过滤、庭院及跨块墙面、覆盖范围、地面面积、顶点、地标与 345 条相邻地面边界。Blender 5.2.1 关闭自动脚本后回读出 188 个分块、355 个网格、345,320 个面。尚无真实立面、地下通道、游戏碰撞、导航、交通和运行时地图数据。

## 下一步

先在独立测试关卡对齐 Knightsbridge 东端与旧图 E 528350 的接缝，核对旧地形坡度和重复远景，补齐步行碰撞。等性能基准稳定，再固定同一构建、天气、路线和缓存状态，分别测旧图及加入新区后的首次加载、热加载、帧时间和显存峰值。继续向整个西敏扩展前需扩大栅格读取窗口、按目标边界增补图幅并更新分块范围、地标和测试。

## 数据署名

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)，[Geofabrik Greater London](https://download.geofabrik.de/europe/united-kingdom/england/greater-london.html)。© Environment Agency copyright and/or database right 2022. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). [DSM](https://environment.data.gov.uk/dataset/9ba4d5ac-d596-445a-9056-dae3ddec0178) · [DTM](https://environment.data.gov.uk/dataset/13787b9a-26a4-4775-8523-806d13af58fc)。OSTN15 derived from work by Ordnance Survey. [OSGeo](https://github.com/OSGeo/PROJ-data/blob/master/uk_os/uk_os_README.txt) · BSD 2-Clause.

## 校园与街道精修

`build/kensington/walk/` 单独存放 P0、P1 场景，保留原版分块和白模。使用前文环境与同一份 PBF，执行以下命令。

```sh
python scripts/kensington/detail.py
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
"$BLENDER" --background --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/kensington/scene.py -- --walk --preview
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/walk/SouthKen.blend --python-exit-code 1 --python scripts/kensington/check_walk.py
python -m unittest discover -s scripts/kensington -v
```

- [detail.py](../scripts/kensington/detail.py) 识别室外墙段，将店名节点投影到邻近临街面。648 段候选墙面涵盖教学楼、博物馆和沿街建筑。保留 187 个树木、座椅和路灯点。OSM 观测到的是位置与标签，门面次序、材质、窗格、铺装、树冠与雕饰为美术推断，未逐店核实。
- [forms.py](../scripts/kensington/forms.py) 依照 [Imperial 校史](https://www.imperial.ac.uk/about/history/queens-tower/)的 287 英尺总高和 [Historic England 的塔楼记录](https://historicengland.org.uk/listing/the-list/list-entry/1231643)重建 Queen’s Tower。地图数值仍为激光雷达代表高度。Sherfield、Abdus Salam Library、EEE、Blackett、正门、Business School、Royal School of Mines 和 City & Guilds 应用独立立面规则。博物馆区按街面增加拱窗、柱廊和入口。
- 依据 [South Kensington 车站记录](https://historicengland.org.uk/listing/the-list/list-entry/1392067)建模拱廊、铁艺站名、弧形玻璃顶和两侧 13 个开间。替换站西侧的 `w101322157`，保留东侧 `w101322161` 站房。地图的站点快捷键仍定位站房。精修工程的 `custom_models` 列出需要 Blender 脚本补建的对象。整栋地标只挂在中心分块，不能直接当作 UE 流送资源。
- [walk_scene.py](../scripts/kensington/walk_scene.py) 将建筑与街具放进独立 Blender Collection。打开 `walk/SouthKen.blend`，切到相机视图。1 至 193 帧每隔 24 帧切换检查机位。217 帧起进入约 750 米的步行镜头，从地铁拱廊经 Thurloe Street、Exhibition Road 和 Imperial College Road 走到 Queen’s Lawn。播放时可用实体着色预览。`route.json` 保存路线和机位。`check_walk.py` 每约半米向上及四侧检测一次静态遮挡，不能替代 UE 游戏碰撞测试。该路线用于场景检查，不作现实导航。

## 肯辛顿花园扩展

扩展版在局部米坐标北向增加 (−4864, 0) 至 (−2688, 896) 及西侧 (−4864, −384) 至 (−4480, 0) 两块范围，合并校区与公园后为 5,085,952 m²，包含 316 个分块、4,651 个建筑轮廓。只触及 Bayswater 南缘。原有 188 块的场景仍可独立构建。

按前文生成原版与校园精修版后，用同一环境执行以下命令。`gardens.py --fetch` 只下载缺少的地理文件。首次生成 13 张图可移除 `--only` 后面的筛选参数及 `--only` 本身。下面的快速路径复用同一次制作的九张校园机位图。

```sh
python scripts/kensington/gardens.py --fetch
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
"$BLENDER" --background --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/kensington/scene.py -- --gardens --preview --only Gardens Memorial Pond Serpentine
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/gardens/SouthKen.blend --python-exit-code 1 --python scripts/kensington/check_walk.py
python scripts/kensington/guide.py
python -m unittest discover -s scripts/kensington -v
```

- `build/kensington/Explore.html` 是可离线打开的单文件地图。点击机位编号看渲染，在图册中左右切换或回到地图定位。橙线从车站到草坪，蓝线从 Broad Walk 北端经 Round Pond 东侧到 Albert Memorial。图册由 Mac 自带的 sips 压缩图像后嵌入。
- `build/kensington/gardens/SouthKen.blend` 包含校园、车站和公园。在 Blender 相机视图切换时间线。1 到 289 帧每 24 帧切换机位。313 帧起播放车站至草坪约 750 米，11316 帧起播放穿园约 1,312 米。帧号取自扩展版 `route.json`。两条路线均为摄影机运动，未实现角色移动、室内、地下车站或实时交通。
- [gardens.py](../scripts/kensington/gardens.py) 增加英国环境署 [TQ2575](https://environment.data.gov.uk/tiles/collections/survey/lidar_composite_first_return_dsm/2022/1/TQ2575) 与 [TQ2580](https://environment.data.gov.uk/tiles/collections/survey/lidar_composite_first_return_dsm/2022/1/TQ2580) 首回波 DSM。© Environment Agency 2022，OGL v3.0。首回波减去 DTM，筛选绿地内的局部高点并排除建筑、水面和道路。公园新增 1,328 个 OSM 树位与 901 个树冠估计位置，另有 279 张 OSM 长椅。树型与树高有推断，树冠高点不等于实测树干。地表下方仍保留统一地形网格。
- [park_models.py](../scripts/kensington/park_models.py) 中的 [Albert Memorial](https://historicengland.org.uk/listing/the-list/list-entry/1217741) 按 OSM 台基坐标制作，替换原先的五个体块。雕塑和装饰为简化形体。[Serpentine Bridge](https://historicengland.org.uk/listing/the-list/list-entry/1217600) 采用五个水拱、两侧各一个较小的陆拱，位置取 OSM 403692200，桥面参考 DSM。公园路径及水面来自同一期 OpenStreetMap。桥面属于 Blender 增补模型，尚未加入游戏导航。
- 扩展版验证覆盖 591 条地面接缝、13 个机位绑定及两条路线的静态探测。未在 UE 验证运行时加载、显存或实际角色可达性。下一步仍是独立测试关卡的东侧接缝核对。

## Exhibition Road 近景

在原来的 Mac 虚拟环境运行以下命令。`studio` 是完整的独立 Blender 场景，与 walk、gardens 并存。首次运行需下载 Poly Haven 的图像文件。保留本地 `source` 和 `asset-study`，后续可离线执行，去掉两个 `--fetch` 即可。Git 跟踪生成器和固定的贴图清单，原始下载和打包场景属于本地构建输出。

```sh
source build/kensington/venv/bin/activate
python scripts/kensington/stock.py --fetch
python scripts/kensington/gardens.py --studio --fetch
BLENDER=/Applications/Blender.app/Contents/MacOS/Blender
"$BLENDER" --background --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/kensington/scene.py -- --studio --preview --proof --only Arrival Portico Atrium Entrance Northbound
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/studio/SouthKen.blend --python-exit-code 1 --python scripts/kensington/check_walk.py
python -m unittest discover -s scripts/kensington -v
```

- [gardens.py](../scripts/kensington/gardens.py) 只在 studio 输出中将 `w110085223` 的商学院轮廓从 `w110085228` 城市与行会大楼扣除，并把它和 `w110085216` 入口保留给 [imperial.py](../scripts/kensington/imperial.py)。五组几何包括柱架、双旋转门、百叶、玻璃中庭和室外楼梯。正门局部 X 向北，正面朝 −Y。位置和朝向取自建筑外墙，构件与室内布置为美术推定。参考 [Imperial 的入口介绍](https://www.imperial.ac.uk/events-and-hospitality/venues/main-entrance/)与 Shadowssettle 在 Commons 的 [2020 年正门](https://commons.wikimedia.org/wiki/File:Main_Entrance_Area_across_Exhibition_Road,_Imperial_College_London.jpg)和[侧面](https://commons.wikimedia.org/wiki/File:Main_Entrance_down_Exhibition_Road,_Imperial_College_London.jpg)。采用历史照片中的标牌风格，照片没有用作贴图。未采集 Google 影像或模型。
- [boulevard.py](../scripts/kensington/boulevard.py) 以道路局部轴生成分段铺装、盲道、排水槽及高杆灯，覆盖正门和博物馆段。参考 [Stone Federation](https://www.stonefed.org.uk/app/uploads/prev/Website%20Brochure.pdf#page=11) 的 G684 和 G663 石材与 [Public Space](https://www.publicspace.org/works/-/project/g069-exhibition-road) 的灯杆设计。石块、颜色和间距是近似值。原有地形仍保留在装饰铺装下。
- [surfaces.py](../scripts/kensington/surfaces.py) 给网格生成以米计的 UV，按材质设定重复尺寸。暗色花岗岩、浅色交叉带和接缝使用程序材质。单层玻璃采用菲涅耳反射与透明混合。[stock.json](../scripts/kensington/stock.json) 固定 9 套基础材质各 4 通道、3 张环境光贴图的下载路径及 SHA-256。来源为 [Poly Haven](https://polyhaven.com/)，[CC0](https://polyhaven.com/license)。Blender 使用 OpenGL 法线，移植到 UE 时需处理切线空间约定。测试板中的复古街灯没有用于这段道路。
- 取消 `--proof` 可使用 1920×1200 和 32 采样，去掉 `--preview` 只保存场景。用 `--only` 后的机位名控制渲染范围。检查机位每 24 帧切换，路线与机位帧号以 studio/route.json 为准。暂未制作 UE 运行时材质、导航及碰撞。

### 校园内部与光照

- [campus.py](../scripts/kensington/campus.py) 处理 Abdus Salam Library 东立面与玻璃翼片、Sherfield 面向 Queen’s Lawn 的幕墙及塔楼木门和石作。参考 Commons 的[图书馆正面](https://commons.wikimedia.org/wiki/File:Imperial_College_Central_Library_on_Queen%27s_Lawn.jpg)和[草坪全景](https://commons.wikimedia.org/wiki/File:Queen%27s_Lawn,_Central_Library_and_Sherfield_Buildings,_Imperial_College_London.jpg)。楼层与构件按照片推断。没有直接使用照片像素。
- [planting.py](../scripts/kensington/planting.py) 按独立街区的 OSM 树位共享 5 套树干、枝条和叶片，草叶按最终地面三角形材质排除步道。花坛、长椅补充、自行车架与车辆是场景布置。公园的简版树冠保留在 `--gardens`，`--studio` 使用下面的园林版本。模型为静态网格，植被还需要游戏用的细节层级。
- 新增 105.27 米试走镜头从 Imperial College Road 转向正门。Mac 回读验证了 316 块、三条路线、分块中的实际灯光、UV 与内嵌图像。抽样的五向射线无阻挡，未覆盖所有高度与方向。单元测试覆盖共享树冠。下节记录后续的车站和 Thurloe Street 细化工作。
- [plates.py](../scripts/kensington/plates.py) 以保存的场景渲染指定机位。三个灯光版本共用几何，按 [practicals.py](../scripts/kensington/practicals.py) 中的灯具分别设置强度。渲染过程不回写场景。示例命令如下。

```sh
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/studio/SouthKen.blend --python-exit-code 1 --python scripts/kensington/plates.py -- --views Arrival ReadingRoom Lawn Portico TowerSteps Frames Quad Entrance Northbound Atrium Library Campus --weather dusk cloud sun --samples 36 --width 1920 --output imperial
```

### 南肯辛顿站与 Thurloe Street

[arcade.py](../scripts/kensington/arcade.py) 按两个 OSM 出入口布置柱廊、铁艺字牌、球形灯、拱廊玻璃顶与东西两列展示窗。北侧朝 Thurloe Street，南侧朝 Pelham Street。南侧设置蓝色雨棚及东邻的红色釉面砖站房。地铁切槽使西侧 DTM 下降，室内店铺和地板沿通道中心线取高。检查脚本直接向所属地形网格投射，再对完整场景检测遮挡，避免跳过与装饰地面距离很近的路基。

[thurloe.py](../scripts/kensington/thurloe.py) 生成上下推拉窗、阳台、商铺橱窗、雨篷、书架、花盆和街具。街区店铺按 OSM 近墙投影排序，拱廊内商户名称按历史参考示意。店铺、广告和街具均未逐一核实。参考 [Historic England 的车站登记](https://historicengland.org.uk/listing/the-list/list-entry/1392067)、[车站南口](https://commons.wikimedia.org/wiki/File:South_Kensington_Station_tube_station_entrance.jpg)、[北口铁艺](https://commons.wikimedia.org/wiki/File:South_Kensington_tube_station_entrance.jpg)、[Thurloe Street](https://commons.wikimedia.org/wiki/File:Thurloe_Street_-_geograph.org.uk_-_7956658.jpg)。可用 `plates.py -- --views Station Pelham Ironwork Arcade Westbound Thurloe Books` 检查。

### 站内与将来的地铁接口

[rail_layout.py](../scripts/kensington/rail_layout.py) 从同一份 OSM 数据核对 13 条线，按西侧楼梯和浅层岛式站台拟合局部坐标。仅替换 studio 中两块地形的局部三角面，挖出站厅、出入口和露天铁路。未修改基础地形源文件。高程 HALL、UPPER、DEEP 为游戏内设定。深层站台间距按净空调整，和原始线位有偏移。参考 [TfL 的车站开发简报](https://content.tfl.gov.uk/sks-development-brief-december-2016.pdf#page=51)、[浅层站台](https://commons.wikimedia.org/wiki/File:South_Kensington_stn_westbound_District_Circle_look_west.JPG)与[深层东行站台](https://commons.wikimedia.org/wiki/File:South_Kensington_stn_Piccadilly_eastbound_look_west.JPG)。

[metro.py](../scripts/kensington/metro.py) 构建楼梯、票厅、闸机、上下层通道、静止扶梯、1 至 4 站台与短轨道。博物馆通道仅留有一段封闭接口。站内文字、灯光、广告与站台布置是游戏示意。穿行列车接入时可单独隐藏 `SK Rail • Temporary light stops`，然后延长线路和隧道。尚未实现列车运行、乘车交互、UE 碰撞或寻路。

[rail_paths.py](../scripts/kensington/rail_paths.py) 在 studio 输出中生成 `transit.json`。站台键下有方向、来源、站台边线和轨道中心端点。五条步行路线和轨道端点分别使用本地东、北、高米数和 UE 北、东、高厘米数，平面原点为 BNG 530500 / 180000。Z 轴保留上述游戏设定。两条站内相机路径与外景共用时间轴。检查命令如下。

```sh
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/studio/SouthKen.blend --python-exit-code 1 --python scripts/kensington/check_transit.py
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/studio/SouthKen.blend --python-exit-code 1 --python scripts/kensington/plates.py -- --views ToTrains TicketHall Barriers Subsurface Island Canopy Escalator LowerHall Piccadilly Platform4 --weather cloud --samples 32 --width 1920 --output underground
```

检查在保存的 Blender 场景上沿五条线抽取 3,026 个点，检查落脚面、头顶和左右间隙。这项测试没有覆盖全部可站立面。模型不可用作实际车站导航依据。

### 花园近景

- [albert.py](../scripts/kensington/albert.py) 在旧版纪念碑的位置建立四面尖拱、角塔、镀金收边和栏杆。座像、四角群像及环绕底座的 187 个浮雕人形均为程序简化造型，未做肖像还原。参考 [Royal Parks 的建筑介绍](https://www.royalparks.org.uk/visit/parks/kensington-gardens/monuments)、[整体比例](https://commons.wikimedia.org/wiki/File:Albert_Memorial_in_Kensington_Gardens.jpg)与[正面细节](https://commons.wikimedia.org/wiki/File:Albert_Memorial,_Londres,_Inglaterra,_2022-11-25,_DD_03.jpg)。
- [park_edge.py](../scripts/kensington/park_edge.py) 按 r904705 加建肯辛顿宫东立面。周围街区沿现有轮廓按高度分层，生成窗带与檐口，使用每块共享网格。桥面沿 w403692200 的轴线，设七拱、石栏杆与桥灯。楼层、灯位、尺寸均为估算。参考[宫殿东面](https://commons.wikimedia.org/wiki/File:Kensington-Palace.jpg)、[Historic England 桥梁记录](https://historicengland.org.uk/listing/the-list/list-entry/1217600)和[石栏与券脚照片](https://commons.wikimedia.org/wiki/File:SerpentineBridge.jpg)。
- [lakes.py](../scripts/kensington/lakes.py) 将 Round Pond、Long Water 与 Serpentine 的主要水面三角形分别落在两处近似水平面上。跨块抵消共享边，岸边增加收口与局部铺装。天鹅及水纹为静态场景布置。参考 [Round Pond 岸边](https://commons.wikimedia.org/wiki/File:Round_Pond_Kensington_Gardens.jpg)与[远岸](https://commons.wikimedia.org/wiki/File:Kensington_Gardens_Round_Pond.jpg)。没有提取参考照片中的贴图或模型。场景构建阶段改动只在内存中进行，原始地形和单独的 gardens 输出不变。
- 公园沿用已有的 OSM 树位与 DSM 树冠估计，12 套简化枝叶共享网格。Mac 上重建后检测了 1,312.25 米的公园步行路线及其余五条站内、两条地面路线。所有抽样通过。可用下列命令查看。

```sh
"$BLENDER" --background --factory-startup --disable-autoexec build/kensington/studio/SouthKen.blend --python-exit-code 1 --python scripts/kensington/plates.py -- --views Memorial Waterfowl Bridge Gilding Palace Pond Serpentine LakeEdge Lancaster EastFront Crossing Finial Gardens --weather sun cloud dusk --samples 32 --width 1920 --output garden
```

### 场景对照图册

[review.py](../scripts/kensington/review.py) 将现有渲染整理为 `build/kensington/studio/index.html`，可从文件系统打开。点击缩略图或使用左右键切换相机，C 键打开可用的同机位对照。早期 walk 与 gardens 使用 1560 × 1000 画幅，居中裁去少量上下边缘以匹配 1920 × 1200 的水平视角。几何、材质、光照和采样设置均有变化。对照图无法单独说明某种材质带来的效果。

高清图使用上文各组 `plates.py` 命令。街区另用 `--views Station Ironwork Arcade Thurloe Pelham Books Faience Westbound Crescent --weather cloud dusk sun --samples 32 --width 1920 --output station`。出图过程中可以使用 `python3 scripts/kensington/review.py --partial` 仅收录已有图。全部出图后去掉 `--partial`，在 Mac 上加 `--review` 会用系统 sips 生成缩小的可移植图册。页面无外部运行依赖。

### Bayswater 北扩数据

在与 studio 相同的环境下运行 `python scripts/kensington/bayswater.py`，缺少地理输入时加 `--fetch`。仍使用两张 5 公里方格的 EA 地形、表面与首次回波高程，不需要额外的地理供应商。西侧窗口扩至 TQ2580 左边界，公园树冠采样按原有世界坐标固定。向西和向北增加 54 个分块，保留原工程旧地图的边界条件。

`build/kensington/bayswater` 是独立输出，含南肯辛顿、花园和本次扩展。2026 年 12 月本地输入生成 370 个 128 米单元（东边界部分切短），覆盖 5,970,688 平方米、6,457 个建筑轮廓。新增的 `north.json` 保存五个标志性建筑的轮廓、街道中心线、852 段面向街道的墙和投影至墙面的 207 个商铺节点。商铺名称和位置取自 OSM 快照，不代表当前经营状态。额外的入口与街具也是公开节点。回归测试覆盖 691 段相邻边界及公园数据一致性。

### Bayswater 街景

运行以下命令，进入与原 studio 并存的 `build/kensington/bayswater`。其中 `SouthKen.blend` 同时含有原来的 IC、南肯辛顿站、花园和新增 W2 区域，前 49 个固定机位的帧号不变。路线帧号请读同一目录的 route.json。

```sh
python scripts/kensington/bayswater.py
"$BLENDER" --background --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/kensington/scene.py -- --studio --bayswater
NORTH=build/kensington/bayswater/SouthKen.blend
for check in check_walk check_transit check_north; do
    "$BLENDER" --background --factory-startup --disable-autoexec "$NORTH" --python-exit-code 1 --python "scripts/kensington/$check.py" || exit 1
done
"$BLENDER" --background --factory-startup --disable-autoexec "$NORTH" --python-exit-code 1 --python scripts/kensington/plates.py -- --views Bayswater Queensway Whiteleys Parade Corner Zebra HighStreet Cupola Westbourne Porchester Moscow W2 --weather cloud --samples 20 --width 1920 --output north
"$BLENDER" --background --factory-startup --disable-autoexec "$NORTH" --python-exit-code 1 --python scripts/kensington/plates.py -- --views Bayswater Queensway Whiteleys Parade Corner --weather dusk --samples 20 --width 1920 --output north
"$BLENDER" --background --factory-startup --disable-autoexec "$NORTH" --python-exit-code 1 --python scripts/kensington/plates.py -- --views Bayswater Queensway Whiteleys Parade Corner Zebra HighStreet Cupola Westbourne Porchester Moscow W2 --weather sun --samples 20 --width 1920 --output north
```

- [north_models.py](../scripts/kensington/north_models.py) 为 Bayswater 与 Queensway 两站入口、转角酒店、原 Whiteleys 商场、St Sophia 和 Porchester Hall 制作主要外观。仅南肯辛顿站有站内空间。原始 DSM 给 Whiteleys 的高度约 3.48 米，可能反映施工阶段，保留该数据，另以历史外观推定高层立面和圆顶。它们不代表最近一次改建的完成状态。参考 [Historic England 的 Whiteleys 记录](https://historicengland.org.uk/listing/the-list/list-entry/1227450)、[历史照片](https://commons.wikimedia.org/wiki/File:Whiteleys,_Queensway,_London.png)、[Bayswater 站口](https://commons.wikimedia.org/wiki/File:Bayswater_tube_station_building_front_view_2020.jpg)、[Queensway 站口](https://commons.wikimedia.org/wiki/File:Queensway_station_entrance_2020.jpg)、[酒店转角](https://commons.wikimedia.org/wiki/File:Queensway_at_the_corner_of_Bayswater_Road._-_geograph.org.uk_-_421505.jpg)、[St Sophia](https://commons.wikimedia.org/wiki/File:GreekOrthodoxCathedral_Bayswater_London.JPG) 和 [Porchester Hall](https://commons.wikimedia.org/wiki/File:Porchester_Hall,_Paddington_Library_-_2023-07-29.jpg)。
- [queensway.py](../scripts/kensington/queensway.py) 从十段 OSM 道路中心线选取主轴，补建人行道、斑马线、路灯、店招、托檐、窗框和阳台。密集地段进行了艺术简化。参照 [Queensway 向北的街景](https://commons.wikimedia.org/wiki/File:View_N_up_Queensway_from_Bayswater_tube_station_entrance.jpg)。[north_props.py](../scripts/kensington/north_props.py) 生成可独立移除的静止车辆和电话亭。未复制参考照片的图像内容。车辆不受交通仿真控制。
- 核对 Queensway 站与 Whiteleys 的渲染后，修复了路口降缘处的黑缝。每半米取一次路缘高度，在 1.5 米内从 14.3 厘米降至 5.1 厘米。相邻面共用端点高程，铺装背侧延伸至地表以下。[test_north.py](../scripts/kensington/test_north.py) 检查两侧铺装沿线及跨网格的高度连续性。
- 新路线在花园路线的北端接续，沿 Queensway 经过两座车站到 Whiteleys，约 632.14 米。[check_north.py](../scripts/kensington/check_north.py) 在保存的场景中每隔不超过 16 厘米检查地面、上方及两个高度的横向净空。这一版共检查 3,966 个位置。经过摆设的局部人行道和建筑入口仍需在 UE 内复查。

### 便携版与本地原图

[deliver.py](../scripts/kensington/deliver.py) 根据站点和机位清单整理相对路径，生成 `build/kensington/Kensington-Studio.zip` 并检查压缩包的完整性。它包含扩展场景、北扩地理底图、路线、地铁接口及图册引用的原图。ZIP 是本地构建输出，Git 中保留脚本与精选预览。若只想打包已完成的机位，可以加 `--partial`。制作时先按上文渲染各组原图，再执行下列命令。

```sh
python3 scripts/kensington/review.py --bayswater --review
python3 scripts/kensington/deliver.py
```

图册数据来自 `studio` 和 `bayswater` 两个输出。前者负责校园、街区、站内及花园，后者负责 W2。原有机位在两个工程中有相同的帧号。图册可用键盘、按钮或手机触屏查看。浏览器打开 ZIP 内的 HTML 前请完整解压目录。现场检查时可用 `python3 scripts/kensington/review.py --partial --bayswater` 单独刷新本地图册。

### 机位与路线地图

本地生成的 `studio/map.html` 使用原始预览的地理数据，叠加可用的检查机位和四条地面镜头路径。点击图册中的「地图」可居中至当前机位，地图的下拉列表可在重叠机位之间切换。深蓝色为站内镜头在地面的投影。选中点位后可查看所属分块和对应帧号，点击「查看渲染」返回图册。北扩版提供 Bayswater 与 Westbourne Grove 的快捷跳转。全区视图包含扩展北界。坐标和高程不能用于真实站内导航。

本机检查覆盖了图册对照、页面窄屏布局、站点搜索及机位跳转。便于在 GitHub 下载的缩小版图册只带照片和帧号，完整矢量底图留在本地生成的 ZIP 中。

本地 `studio/map.html` 也可按里程检查路线。从「沿路线查看」选择地面或站内路径，拖动滑块可查看对应位置、累计里程与分块周围的地物。选中后会保留页面锚点，例如 `map.html#route/3/444` 位于花园北门至 Whiteleys 路线的 44.4%，接近 Bayswater 站。选择固定机位可退出路线模式并返回对应图片。地面镜头按平面里程估算帧号，终点驻留的 96 帧单独处理。站内使用三维里程，Z 为通道地面高程，虚线表示相应层的站台边缘。四条地面与两条站内路线绑定了动画，另外三条只有几何路径。

北扩版的四条地面路线分别长 749.81、1,312.25、105.27 和 632.14 米。分支上的 27 项单元测试在具备本地数据的 Mac 环境中通过。另用 Blender 重开场景执行三项独立检查，确认四条地面路线未发现抽样阻挡、五条站内路线共 3,026 个点通过、Bayswater 两种高度的 3,966 个位置通过。站内坐标为游戏空间。地面路线是四段独立镜头，总长约 2.8 千米，未验证段与段之间的所有步行连接。

### 分支预览

在 GitHub 可直接浏览[前后对照和精选画面](kensington/README.md)。下载分支后打开 `docs/kensington/index.html` 可切换 23 个机位，含八组前后对照。在北区，Queensway 和 Bayswater 两个站口、Whiteleys 和沿街商铺提供晴天、阴天和黄昏三种光照。完整离线包有 56 个机位、141 张高清图及 10 张早期版本。北区 12 个机位均可在晴天和阴天之间切换，其中 5 个还提供黄昏图。图册请连同 `plates` 子目录一起复制。

图片来自分阶段的 Blender 场景。校区、南肯辛顿站、花园与北区分别出图，后续增加的远景可能改变视野边缘。Queensway 站和 Whiteleys 在路口降缘修复后重渲。北区晴天图全部使用修复后的场景，其余机位的阴天及黄昏图保留第一轮结果。请以最后保存的北扩场景为准。
