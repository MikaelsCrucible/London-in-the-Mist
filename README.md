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

[查看校园、地铁站、花园与 Bayswater 的渲染和前后对照](docs/kensington/README.md) · [制作与复现](docs/KENSINGTON.md)

[![从 Exhibition Road 看 Imperial 正门](docs/kensington/plates/Arrival-dusk.jpg)](docs/kensington/README.md)

北扩版独立 Blender 工程覆盖约 5.97 平方公里，共 370 个分块。可从南肯辛顿站沿 Exhibition Road 查看校园，从肯辛顿花园北端接入 Queensway。还没有把模型写入 PlaneWalk，游戏 1.0 范围不变。加载和显存需另行测试。

| 场景 | 重点 |
| --- | --- |
| [Imperial](docs/KENSINGTON.md#校园内部与光照) | 正门、商学院中庭、Queen’s Lawn、图书馆与 Sherfield |
| [South Kensington](docs/KENSINGTON.md#南肯辛顿站与-thurloe-street) | 南北站口、玻璃拱廊、Thurloe Street 店面 |
| [车站内部](docs/KENSINGTON.md#站内与将来的地铁接口) | 售票厅、闸机、静态扶梯、四个站台、五条站内路线和轨道端点。列车功能待接入 |
| [Kensington Gardens](docs/KENSINGTON.md#花园近景) | Albert Memorial、肯辛顿宫、Round Pond 和 Serpentine Bridge |
| [Bayswater](docs/KENSINGTON.md#bayswater-街景) | Queensway 与 Bayswater 站口、Whiteleys、Moscow Road 和 Porchester Hall |

下载本分支后可以直接在浏览器打开 [精选图册](docs/kensington/index.html)。完整场景由 [scripts/kensington](scripts/kensington) 的工具独立生成。按[离线包说明](docs/KENSINGTON.md#便携版与本地原图)生成并解压 `build/kensington/Kensington-Studio.zip`，用 Blender 打开 `bayswater/SouthKen.blend`，或用浏览器打开 `studio/index.html` 查看原图。还可在 [机位地图](docs/KENSINGTON.md#机位与路线地图) 中按里程查看九条路径，定位动画帧或站台位置。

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
