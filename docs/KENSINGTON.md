# South Kensington 独立制图

从 `f434708` 分出 `codex/kensington-map`。这一批验证了 Mac 上从公开地理数据到独立三维分块的制作流程。实际游戏仍加载原版 PlaneWalk。没有写入共享 Survey、Thames/Content、性能工具或 Windows 机器。

![从南向北看帝国理工，蓝绿为校区建筑，橙色为女王塔、皇家阿尔伯特音乐厅和三座博物馆](SouthKen.jpg)

*Blender 5.2.1 制图预览。屋顶按测绘数据估算，配色用于识别地块。© OpenStreetMap contributors · Geofabrik · © Environment Agency 2022。*

## 原工程怎样做地图

1. [原件清单](../Blender/docs/地理原件.csv)给出伦敦 OSM、OSTN15 校正网格和英国环境署测绘数据的来源与校验值。[extract.py](../Blender/scripts/extract.py) 用 osmium 读节点、道路和多边形。pyproj 将经纬度变为英国国家格网 EPSG:27700，减去原点 E 530500、N 180000 得到 Blender 局部米坐标，Z 使用海拔米。
2. [prepare.py](../Blender/scripts/prepare.py) 拼接地形 DTM 和含地物的 DSM，在每个建筑轮廓内统计高程。[city.py](../Blender/scripts/city.py) 用 DSM 第 62 百分位估算屋顶，缺测时参考高度、楼层或面积。[paving.py](../Blender/scripts/paving.py) 先取道路标注宽度，再按车道数或道路等级推算，缓冲中心线并合并路口。标志建筑、路缘、铺装和临街细节另有专门脚本。
3. [levels.py](../scripts/levels.py) 对游戏街面做平滑、坡度和河岸处理。[green/core.py](../scripts/green/core.py) 从 14 条线路各向外扩 48 米限定近景加工区。约 0.342 平方公里指近景区，底板和远景更大。旧底板在本地坐标的东西范围为 −2150 至 2150 米，南北范围为 −2150 至 1600 米。
4. [pack.py](../scripts/pack.py) 按层级分组、打包网格，把东、北、高换成 UE 的北、东、高厘米。[SurveyBake](../Thames/Source/ThamesForge/SurveyBakeCommandlet.cpp) 和 [ForgeMap](../Thames/Source/ThamesForge/ForgeMap.cpp) 构建资源与 World Partition 关卡。历史脚本依赖缺失的 raw、材质、Survey、Windows DLL 等中间件，直接改旧脚本的范围无法重建完整关卡。

## 这批覆盖到哪里

以 South Kensington 站、Exhibition Road、帝国理工、皇家阿尔伯特音乐厅和三座博物馆为中心，包括 Gloucester Road 站、Harrods 和 Knightsbridge 至 Hyde Park Corner 方向的衔接带。工作范围是两个本地米坐标矩形的并集，面积 2,988,800 m²。它只代表制作范围。

| 区域 | 东向 X | 北向 Y |
| --- | --- | --- |
| 校区和博物馆 | −4480 … −3072 | −1536 … 0 |
| 东接旧图 | −3072 … −2150 | −896 … 0 |

与旧底板共边，未核对原地图边缘的实际高度、路口、远景模型与碰撞。旧版对远处仍有地形混合及天际线，接入时需检查重叠。Bayswater 和完整的 City of Westminster 尚未生成。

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

## 分块和验证结果

- [source.py](../scripts/kensington/source.py) 在城区边界外保留 32 米供道路缓冲，跳过地下、室内及桥隧道路。使用 TQ2575、TQ2580 的 1 米高程图，解压后的四个 TIFF 与 OSTN15 均通过原件清单校验。OSM 为 Geofabrik 快照 `2026-12-18T21:21:19Z`，SHA-256 为 `e0da91d1cbc45fd849517dfb8316e69556e84f50ae5547f5e939a7f68fa73982`。它与 1.0 的历史快照不同。latest 链接会变动，精确复现需保留本次 PBF。全伦敦扫描跳过 4 条无可读首环或节点的记录，未能定位其范围。
- [build.py](../scripts/kensington/build.py) 先按图层合并路面，再按 128 米网格裁切，东侧最后一列止于旧底板西界。网格对齐 ForgeMap 的 Urban 尺寸，未生成 UE 分区文件。以 8 米网格和道路边缘共同切分地面，每个顶点取附近 DTM 中位数。道路中心线合计 64.72 公里，步行线 55.31 公里，自行车道 4.89 公里，含双向分离及私人道路，不能视作可通行里程。
- 保留多边形庭院，剔除 3 份重复外环。3,857 个建筑轮廓中，3,823 个以 DSM 估高，12 个以楼层估高，22 个以面积推算。Queen’s Tower、Royal Albert Hall、Science Museum、Natural History Museum、V&A 另按 1 或 2 米间隔采样屋顶起伏。地图显示代表高度，塔尖高度可能不同。其余为平顶体块。植被、设备、测绘年代和轮廓错位都可能影响屋顶。
- 两次从同一份原始输入生成的 188 个 JSON 分块、清单和 HTML 逐字节一致。[测试](../scripts/kensington/test_kensington.py)覆盖路宽和桥隧过滤、庭院及跨块墙面、覆盖范围、地面面积、顶点、地标与 345 条相邻地面边界。Blender 5.2.1 关闭自动脚本后回读出 188 个分块、355 个网格、345,320 个面。尚无真实立面、地下通道、游戏碰撞、导航、交通和运行时地图数据。

## 下一步

先在独立测试关卡对齐 Knightsbridge 东端与旧图 E 528350 的接缝，核对旧地形坡度和重复远景，补齐步行碰撞。等性能基准稳定，再固定同一构建、天气、路线和缓存状态，分别测旧图及加入新区后的首次加载、热加载、帧时间和显存峰值。向 Bayswater 或整个西敏扩展前需扩大栅格读取窗口、按目标边界增补图幅并更新分块范围、地标和测试。

## 数据署名

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)，[Geofabrik Greater London](https://download.geofabrik.de/europe/united-kingdom/england/greater-london.html)。© Environment Agency copyright and/or database right 2022. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). [DSM](https://environment.data.gov.uk/dataset/9ba4d5ac-d596-445a-9056-dae3ddec0178) · [DTM](https://environment.data.gov.uk/dataset/13787b9a-26a4-4775-8523-806d13af58fc)。OSTN15 derived from work by Ordnance Survey. [OSGeo](https://github.com/OSGeo/PROJ-data/blob/master/uk_os/uk_os_README.txt) · BSD 2-Clause.
