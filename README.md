# 雾岸伦敦 · London in the Mist

沿着泰晤士河走一段，从金禧步行桥回望伦敦眼，穿过桥下市集，在码头登船。按 **Esc** 试试蓝调时刻，再从桥上看两岸的灯。

**[下载 1.0 · Windows / UE / Blender](https://github.com/hyh-1107/London-in-the-Mist/releases/tag/v1.0.0)**　·　[操作指南](docs/Mist_Quickstart.txt)　·　[打开工程](docs/BUILD.md)　·　[1080p 性能测试](docs/PERFORMANCE.md)　·　[来源和署名](docs/Mist_Credits.txt)

![雾岸伦敦的启动界面，夕阳下的伦敦眼与金禧步行桥](docs/screens/start.jpg)

## 在河岸自由行走

玩家可以离开导览路线，自由选择方向。按 **M** 打开城市地图，**V** 切换视角，**E** 与门、舷梯和座舱互动。**J**、**K** 分别前往游船和伦敦眼，**B** 离开乘坐位置。按 **F** 进入自由摄影。

这一版重点描绘威斯敏斯特、南岸和两岸相连的步行区。沿 14 条导览线各向外延伸 48 米，合并重叠部分后，重点区约为 **0.342 平方公里**。它用于决定近景布置和动态人车的范围，玩家仍然可以走到外围。外围保留既有街区、静态人物和车辆。部分街面、店铺和建筑仍在制作中，模型及天气包含艺术推断。

![在金禧步行桥上用第三人称眺望威斯敏斯特](docs/screens/walk.jpg)

## 下载哪一份

| 用途 | 从 [Releases](https://github.com/hyh-1107/London-in-the-Mist/releases/tag/v1.0.0) 获取 | 操作 |
| --- | --- | --- |
| 直接游玩 | `London-in-the-Mist-1.0-Win64.zip.001` 和 `.002` 两卷，共 3.83 GB | 两卷放进同一文件夹，使用 7-Zip 打开 `.001` 并完整解压，双击 **雾岸伦敦.exe**。也可用下方的合并脚本。 |
| 在 UE 中编辑 | 本仓库源码、`PlaneWalk-Scene-1.0.zip` 和 `PlaneWalk-Meshes-1.0.zip` | 将两个独立 ZIP 解压到仓库根目录，合并 `Thames/Content`。安装 UE 5.8 和匹配的 NVIDIA 插件后编译编辑器。 |
| 在 Blender 中编辑 | `Blender-Survey-1.0.zip` | 解压后用 Blender 4.5 LTS 打开 `Blender/Thames_Survey.blend`。独立资产库在 `Blender/library/ThamesAssets.blend`。 |

GitHub 自动生成的 **Source code** 压缩包只含仓库文件。游戏、地图和 Blender 文件在同一发行页的附件中。请保留下载文件的原名。

如果只有 Windows 自带的解压功能，可以在仓库根目录用 PowerShell 合并两卷。脚本会先检查每卷的 SHA-256，再核对完整压缩包，已有文件会受到保护。

```powershell
.\scripts\Join-Game.ps1 -Directory "$HOME\Downloads"
```

[各附件校验值](docs/SHA256SUMS.txt) · 完整 Windows ZIP 的 SHA-256 为 `7ea92487b844e35b4e7f1ebe2545ee70e3204a04e0d38ba9462a24745c00ef12`。

## 同一条河的六种光线

在设置页悬停可预览，单击应用，也可按 **1–6** 切换雨后阴天、晨雾、落日、蓝调时刻、夜雨与晴日。以下画面取自实际运行的 Windows 版本。

![自然环境设置页，蓝调时刻和六种河景预览](docs/screens/weather.jpg)

性能分支已完成[独立 Development 包对照](docs/PERFORMANCE.md#独立-development-包对照)。路线 11 的两次分段流送热运行 P99 为 11.84 和 11.94 ms，首轮为 22.42 ms。编辑器 22 秒附近的长帧未在独立包中复现。

## 南肯辛顿独立制图

本地离线地图新增 [路线检查](docs/KENSINGTON.md#机位与路线地图)，可按里程查看 Bayswater 和 South Kensington 站内等九条路径。

完整本地图册的「地图」按钮可跳到当前机位。在地图上点位或按名称选择镜头，可以回看渲染并读取 Blender 帧号。

制作跨区离线包可运行 `python3 scripts/kensington/deliver.py`。解压 `build/kensington/Kensington-Studio.zip` 后打开 `studio/index.html` 看渲染，或用 Blender 打开 `bayswater/SouthKen.blend`。

在 [Bayswater 街景](docs/KENSINGTON.md#bayswater-街景)中增加 Queensway 和 Bayswater 站口、Whiteleys、两处公共建筑及沿街店面。使用 `--studio --bayswater` 可打开含原三区和 W2 的扩展场景。

新增 [Bayswater 北扩数据](docs/KENSINGTON.md#bayswater-北扩数据)，覆盖 Queensway、Westbourne Grove 与 Porchester Centre 一带。在独立 `bayswater` 目录中合并后共有 370 个分块。

用 `python3 scripts/kensington/review.py --partial` 可查看本机已渲染的 [场景对照图册](docs/KENSINGTON.md#场景对照图册)。

在 [花园近景](docs/KENSINGTON.md#花园近景)中可查看 Albert Memorial、肯辛顿宫东面、Round Pond 与 Serpentine Bridge。studio 输出沿用 316 个分块，并为公园新增近景树木、水平水面和湖岸。

南肯辛顿站现可从拱廊沿两段楼梯进入站厅，并前往浅层岛式站台或经静态扶梯到深层站台。`transit.json` 包含四站台的轨道端点和五条站内路径。地下高程为游戏设定，列车和地铁功能尚未接入。

[南肯辛顿站与 Thurloe Street](docs/KENSINGTON.md#南肯辛顿站与-thurloe-street)更新两个站口、玻璃拱廊、沿街店铺、铺装与街具。

[校园近景与光照](docs/KENSINGTON.md#校园内部与光照)加入 Queen’s Lawn、图书馆、Sherfield、街树和新校门步行镜头。可从同一份 studio 场景渲染阴天、晴天与黄昏。

[Exhibition Road 近景](docs/KENSINGTON.md#exhibition-road-近景)采用独立的 `--studio` 输出，加入帝国理工正门、商学院玻璃中庭、菱形花岗岩铺装与 Poly Haven 材质。保留旧版分块、游戏关卡和性能分支。

[South Kensington 制作与复现](docs/KENSINGTON.md)记录了从伦敦 OSM、英国环境署高程图到独立 Blender 场景的流程。首批以帝国理工南肯辛顿校区为中心，沿 Knightsbridge 延伸到旧地图底板西界，覆盖约 2.99 平方公里。Mac 已生成 188 个分块、离线地图与建筑体块预览。运行 `python scripts/kensington/build.py --fetch` 前请按文档准备 Python 环境。本批未接入 PlaneWalk，1.0 游戏范围不变。

[校园与街道精修](docs/KENSINGTON.md#校园与街道精修)新增独立 Blender 场景、9 个检查机位和从 South Kensington 站到 Queen’s Lawn 的约 750 米步行镜头。

[肯辛顿花园扩展](docs/KENSINGTON.md#肯辛顿花园扩展)合并校园、车站与公园，覆盖 5.09 平方公里。Mac 上的离线图册位于 `build/kensington/Explore.html`，包含 13 个 Blender 机位、校区与公园两条镜头路线。

## 工程结构

| 目录 | 内容 |
| --- | --- |
| [Thames/Source/Thames](Thames/Source/Thames) | 移动、碰撞、动态交通、乘船、摩天轮、天气、界面和地图 |
| [Thames/Source/ThamesForge](Thames/Source/ThamesForge) | 工程自有的编辑器导入模块、网格与材质构建流程 |
| [scripts/green](scripts/green) | 沿岸街道、建筑及街景细节的分模块制作脚本 |
| [scripts/shaders](scripts/shaders) | 表面着色、湿度、地形和动态材质 |
| [Blender/scripts](Blender/scripts) | Blender 场景生成、资产制作、机位和测绘工具 |
| [Blender/docs](Blender/docs) | 资产依赖、机位、测绘及声音来源记录 |

### English

**London in the Mist** is a single-player, walkable recreation of a stretch of the Thames in central London. The first edition covers Westminster and the South Bank. Walk off the guided routes, board a riverboat or ride the London Eye. The map extends beyond the detailed riverfront, and some surrounding streets are still in development.

For the Windows build, download **both** Win64 parts from the [release](https://github.com/hyh-1107/London-in-the-Mist/releases/tag/v1.0.0). Open the first volume in 7-Zip and extract the whole folder before launching `雾岸伦敦.exe`. For the editable project, see the [build guide](docs/BUILD.md). The game UI is in Simplified Chinese.

---

© OpenStreetMap contributors · [ODbL](https://www.openstreetmap.org/copyright). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). [Credits](docs/Mist_Credits.txt) cover additional materials, people, audio, Unreal Engine and NVIDIA technology. Public access to this repository does not change the terms of third-party assets or grant a general licence to the project.
