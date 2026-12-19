# 打开《雾岸伦敦》1.0 工程

本版对应 UE 地图 `/Game/Thames/Maps/PlaneWalk`。项目内部模块一直沿用 `Thames`，改动模块名或挪动地图会破坏资产引用。下载请使用 [v1.0.0 发行页](https://github.com/hyh-1107/London-in-the-Mist/releases/tag/v1.0.0)。[附件 SHA-256](SHA256SUMS.txt) 可用于检查下载是否完整。

## 在 Windows 上游玩

下载两个名字分别以 `.001` 和 `.002` 结尾的 Win64 文件，保持原名并放到同一目录。使用 7-Zip 解压第一卷，或在仓库根目录中运行以下脚本，再用 Windows 完整解压合并后的 ZIP。

```powershell
.\scripts\Join-Game.ps1 -Directory "$HOME\Downloads"
```

解压后，从 `London_in_the_Mist_1.0` 目录运行 **雾岸伦敦.exe**。程序需要旁边的 `Engine` 和 `Thames` 目录。若系统提示缺少 VC++ 运行库，可用 `Support` 内随包提供的微软运行库。请保留 `Credits` 和 `NOTICES.txt`。

## 在 Unreal Engine 中编辑

1. 克隆此仓库，或下载该发行版的 Source code 并解压。建议选择较短的本地路径。
2. 分别解压 `PlaneWalk-Scene-1.0.zip`、`PlaneWalk-Meshes-1.0.zip` 到仓库根目录，合并同名文件夹。两个压缩包是独立的，不能拼接。
3. 使用 Windows 64 位、Unreal Engine 5.8、Visual Studio 2022 C++ 游戏开发工具和 Windows SDK。另从 [NVIDIA 开发者页面](https://developer.nvidia.com/rtx/dlss/get-started) 获取匹配 UE 5.8 的官方插件。本版开发使用 DLSS 4.5。项目模块依赖 DLSS、StreamlineCore、StreamlineDLSSG、StreamlineReflex 和 StreamlineNGXCommon。将插件文件夹置于 `Thames/Plugins/`，确认各自包含 `.uplugin` 文件。
4. 按下面的路径检查文件，设置引擎目录，再编译编辑器目标。打开项目时先等初次着色器编译完成。

```text
Thames/
  Thames.uproject
  Config/
  Source/
  Plugins/
  Content/
    Survey/Population.json
    Thames/Maps/PlaneWalk.umap
    Thames/Mesh/
    Thames/Surfaces/
    Thames/World/
    __ExternalActors__/Thames/Maps/PlaneWalk/
```

```powershell
# 改为本机 UE 5.8 安装目录内的 Engine 文件夹
$env:LONDON_UE_ENGINE = 'D:\Unreal\UE_5.8\Engine'
.\scripts\compile.ps1 -Target ThamesEditor -Config Development
# 双击 Thames\Thames.uproject，打开 PlaneWalk 后使用 Play
```

Scene 包提供地图、外部 Actor、材质和运行数据。Meshes 包提供当前地图引用的 11,548 个网格资源。World Partition 在编辑器里可能只显示部分街区。如有需要，在 World Partition 窗口选中伦敦眼与威斯敏斯特桥一带，加载所选区域。

编译后可按 [1080p 性能测试](PERFORMANCE.md) 建立本机资源索引，再按固定路线对比分区策略。

## 在 Blender 中编辑

将 `Blender-Survey-1.0.zip` 解压到同一个仓库根目录。用 Blender 4.5 LTS 打开 `Blender/Thames_Survey.blend`，也可从 `Blender/library/ThamesAssets.blend` 追加单独的资产。校验时主场景读出 7,130 个对象，资产库读出 381 个对象。两份文件都可以在禁用自动执行脚本的情况下打开。

## 源码与制作过程

仓库提供当前已生成的工程和制作工具。开发中使用的原始航测、完整 OSM 下载、参考照片、机器缓存、历史地图和测试构建未同步。部分历史生成脚本使用制作机器上的目录或中间数据，适合查阅制作过程。编辑已打包的关卡无需从测绘数据重新制作城市。修改 Blender 后须重新导出并导入 UE，两个编辑器不会自动同步。

从干净的工程重新打包时，需要本地先安装引擎、插件并编译成功。应使用 `scripts/package.ps1` 指定 `-MapName PlaneWalk`、`-Config Shipping` 和一个新的 `-Stage` 名称完成 Cook。制作过程中使用的 `mist_package.ps1` 会复用本地已有的 Cook 结果，仅适用于已有匹配缓存的环境。

性能分支的 `package.ps1` 会把 `-THBakeLights` 传给 Cook。脚本跳过编辑器编译，更新灯光代码后请先重新编译 `ThamesEditor`。在打包日志中查找 `THAMES_LIGHT_BAKE`，确认生成了 `Thames/Content/Survey/ThamesLights.bin`。它与原始 `Lights.json` 一起打包，不能删除 JSON。缓存缺失、源数据校验不符或缓存损坏时，游戏回退到后台解析 JSON。修改灯具分类规则或序列化布局时需同步更新 `ThamesLighting.cpp` 中的 `Version` 并重新 Cook。可用[灯光缓存对照](PERFORMANCE.md#灯光缓存对照)检查实际读取路径。

本次验证覆盖原 Windows 发布包启动、界面切换、压缩包校验和 Blender 文件读取。尚未在另一台电脑上从公开仓库完整编译，也没有本版的帧率承诺。

### English summary

Unpack **both** independent PlaneWalk archives into the repository root to populate `Thames/Content`. Obtain the matching UE 5.8 NVIDIA plugins separately and compile the `ThamesEditor` target for Win64 Development. Open `Thames/Thames.uproject` and load `PlaneWalk`. To edit the Blender scene, extract the Blender archive separately and open `Blender/Thames_Survey.blend`. No additional development tools are required to play the packaged Windows build.
