# 1080p 步行性能测试

按 [BUILD.md](BUILD.md) 安装完整场景、插件并编译 ThamesEditor。下面的 PowerShell 命令从仓库根目录执行。脚本沿用 settings.ps1 将临时目录、Zen 和本地 DDC 放在工程所在盘。测试前退出其他 UE 实例，保持供电和画质一致。

## 首次准备

```powershell
$env:LONDON_UE_ENGINE = '<健康工作盘上的 UE_5.8 安装目录>\Engine'
.\scripts\prime_registry.ps1
```

在新机器、重装资源包或文件索引失效后执行一次。脚本用无界面的完整编辑器打开空场景，检查 PlaneWalk 并让编辑器退出时写索引。查看 logs/prime_registry.log 和 Thames/Intermediate/CachedAssetRegistry。UE 5.8.4 在本机用 Python commandlet 只写了目录缓存，直接运行编辑器 -game 也未生成完整文件索引。应以**下一次启动**的 NumCachedFiles 和 NumUncachedFiles 判断实际命中。建索引时间单独记，不计入后续启动。索引、派生数据、驱动管线库各自独立，预建索引不能消除首次着色器编译。

## 对照实验

```powershell
.\scripts\bench1080.ps1 -Run First
.\scripts\bench1080.ps1 -Run WarmA
.\scripts\bench1080.ps1 -Run OldA -LegacyStreaming
.\scripts\bench1080.ps1 -Run WarmB
python scripts/bench1080.py captures/First captures/WarmA captures/OldA captures/WarmB
python scripts/test_bench1080.py
```

每次使用新名称。用 Python 3.11 或更新版本汇总。运行时固定 DX12 离屏、无声音、HUD 开启、画质 0、天气 3、DLSS Quality、关闭帧生成。输出为 1920 × 1080，本机内部渲染为 1281 × 721。路线 11 从 208 米处开始，预热 5 秒，以 300 cm/s 步行 80 米。脚本检查实际输出、画质、DLSS、路线、地面和采样完整性。仅 phase=1 参与统计，FPS 按总帧数除以总时长，P99 用最近秩法，gt50 和 gt100 按严格大于计数。显存和工作集约每 311 ms 采样。launch_to_ready_s 从脚本启动到 THAMES_READY，meter_to_ready_s 从游戏内计时器启动算起。二者起点不同。

- -LegacyStreaming 仅关闭步行时的分区分段激活与前瞻距离调整，其余代码和缓存不变。-BufferedClips 让编辑器改用原有的整文件读入路径。
- 独立包用 scripts/package.ps1 指定 -MapName PlaneWalk -Config Development 和新 -Stage 名称，随后将相同的 -Stage 交给 bench1080.ps1。单独记录首轮和复跑，不与编辑器结果合并。
- 跟踪引擎日志的 Creating Pipeline Library 和 Serializing Pipeline Library。读回库只说明存在可用缓存，无法证明所有 PSO 都命中。独立包另查 ShaderPipelineCache 保存、下次打开及运行时编译日志。不要复制其他显卡的驱动缓存。
- 追踪尖峰可用 trial.ps1 的 -FullTrace 和相同参数另跑，查看 Unreal Insights 中游戏线程、文件 I/O、分区激活、GC 和 PSO 时间线。带追踪的结果不混入基准。

## 这次修改

原工程已使用 World Partition。相机附近保留完整激活，步行时先激活前瞻距离的 40% 处，更远和身后只请求 Loaded。速度控制平滑的前瞻距离，传送时重置。摄影、飞行和乘坐保留原方式。人物、交通模型优先处理进入显示距离的组，再按距离预取，每帧最多发 12 个请求。预取只占前 4 个名额，已有 12 个未完成请求时暂停预取。队列不跨帧持有对象，过期和退出时取消句柄。尚未加入逐物体遮挡预测或生成新的 HLOD。

线程池只读取和解析 Lights.json，在主线程取得结果后创建对象。静态灯具候选按 64 米移动余量筛选，保留移动灯、特殊远景灯和原有精确判定。编辑器对松散的 Circulation.bin 尝试只读映射，关闭时先释放视图再释放文件，失败或打包时走普通读取。小地图不再触发完整图集的图库读取，首次打开完整地图仍需加载。

## 编辑器实测记录

RTX 4060 Laptop 8 GB、32 GB RAM、UE 5.8.4。原版为 c8775dd。下表启动耗时从本地时间日志头到 UTC 的 THAMES_READY，换算 UTC+8，精度约 1 秒。前五轮直接调用 UE，最后一轮使用脚本，另带 NoVSync 和英语等选项。

| 顺序及条件 | 约就绪秒数 | FPS | P99 ms | 最长 ms | 超过 100 ms | 峰值显存 / 工作集 MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 原版 | 121 | 99.4 | 22.60 | 364.98 | 2 | 3870 / 7263 |
| 原版，仅目录缓存 | 109 | 101.2 | 19.51 | 114.77 | 1 | 3901 / 7170 |
| 新版，首建管线库 | 63 | 92.3 | 43.22 | 161.59 | 2 | 3836 / 6869 |
| 新版，热缓存 B | 28 | 102.9 | 12.23 | 48.36 | 0 | 3932 / 7542 |
| 新版，热缓存切回旧分区 | 27 | 102.3 | 12.29 | 97.47 | 0 | 3900 / 7497 |
| 新版，热缓存 C | 30 | 102.9 | 12.31 | 51.78 | 0 | 3836 / 6919 |

索引命中从 0/36040 到 36040/36040，热运行读回 5026 KiB 管线库。步行约 22.5 秒处是可重复的长帧位置。三轮新策略在 21–24 秒窗口的峰值为 48–52 ms，旧策略为 97–115 ms。峰值内存没有稳定下降。首建管线库一轮有明显回退，需继续追踪。缓存和代码同时改变，无法据此单独归因启动差异。六轮无地面缺失、受阻或纹理流送预算超额，不能推断其余路线或长时间游玩也没有问题。

## 路线 11 长帧复核

在保留原始采集的机器上运行 `python3 scripts/bench1080.py captures/{Control1080,Index1080,LegacyA,StagedA,StagedB,StagedC}`（zsh）。检查 D3D12 初始化日志。输出 windows 按首个 phase=1 样本归零，first10 为 [0,10)，after10 从 10 秒起，s21_24 为 [21,24)，最后一项和 after10 重叠。legacy_flag 只表示提供了开关，原版没有该开关。

| 编辑器轮次 | 前 10 秒 P99 ms | 此后 P99 ms | 21–24 秒峰值帧号 | 时刻 s | 相机 X / Y cm | 峰值 ms |
|---|---:|---:|---:|---:|---:|---:|
| Control1080 | 19.30 | 23.04 | 4036 | 22.935 | -15749 / -32460 | 100.69 |
| Index1080 | 23.15 | 19.33 | 3885 | 22.635 | -15767 / -32460 | 114.77 |
| LegacyA | 11.78 | 12.39 | 3183 | 22.437 | -15826 / -32461 | 97.47 |
| StagedA | 74.31 | 23.23 | 3910 | 22.844 | -15716 / -32460 | 47.81 |
| StagedB | 12.67 | 12.14 | 3221 | 22.558 | -15790 / -32461 | 48.36 |
| StagedC | 12.36 | 12.31 | 3264 | 22.576 | -15784 / -32461 | 51.78 |

StagedA 前 10 秒占 121/145 个超 20 ms 帧和全部 18 个超 50 ms 帧。第 2329 帧（6.860 秒）间隔 161.59 ms，下一行 gt_ms 为 162.08。B/C 在 21–24 秒峰值下一行分别只有 6.01/6.63 ms，LegacyA 为 51.50 ms。Meter 在角色 Tick 取相邻采样间隔，同时读取引擎线程计数，二者未严格同步。wp_busy 步行时按约 115 ms 轮询，cells/visible 约 311 ms 更新。不能据此确定阻塞点。按 THAMES_START 至 THAMES_COMPLETE 统计，A/B/C 各有 96 条 Waiting on static mesh，条数没有体现等待时长。没有 PSO 编译耗时证据。

先确认健康盘能容纳引擎、插件、项目、DDC、Zen、临时文件和输出，并核对所有写入路径。重编后单独执行 `.\scripts\bench1080.ps1 -Run TraceWalk -FullTrace`，旧策略另取新名称加 -LegacyStreaming，独立包另加 -Stage。确认生成 Thames.utrace。traced 表示请求了追踪，排除这些轮次后再对比性能。按本轮 CSV 帧号找 Thames hitch 书签（超 20 ms 区间终点），向前检查文件读取、GC、分区激活、管线创建和线程等待，核对 Thames_CheckStreaming、Thames_MemoryAndLevels、Thames_RegisterGroup 的实际耗时。另用同一路段画面检查建筑、人物和灯光缺失，地面检查无法覆盖这些问题。

## 独立 Development 包对照

2026-12-19，源码 e403b82，UE 5.8.4，Windows，RTX 4060 Laptop 8 GB，32 GB RAM。临时副本使用 PlaneWalk 1.0、工程插件、独立 DDC 和 Zen。编译时传入 -NoUBA -NoUBALocal。初次两核 Cook 在距离场构建阶段手动结束，保留本次构建数据，补入同一机器已有的缺失缓存文件（LegacyDIST、LegacyCARD 和 Content）。以 -CoreLimit=8 重跑并按系统负载约束进程，完成 15,534 个包，BuildCookRun 成功，归档 4,232,386,536 字节。构建缓存和运行时管线缓存分开管理。

按本文固定的路线 11 配置运行独立 Thames.exe。逐帧核对输出 1920×1080、内部 1281×721，DX12、DLSS Quality、无帧生成。就绪时间使用 launch.json 至 THAMES_READY。步行时目标 CPU 亲和性为 6 个逻辑处理器（掩码 0x555）。首轮启动过程中触发限载，后续从启动即约束，首轮启动耗时与后续轮次存在此差别。游戏、操作系统和驱动缓存没有统一清空。首轮代表新包第一次启动，未获得彻底冷机数据。

| Dev11 后缀 | 条件 | 就绪 s | FPS | P99 ms | 最长 ms | >50 / >100 ms | 显存 / 工作集峰值 MiB | 21–24 s 峰值 ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| first | 新包首次 | 17.01 | 91.0 | 22.42 | 90.83 | 2 / 0 | 3732 / 2973 | 25.57 |
| warm | 热缓存 | 9.87 | 102.3 | 11.84 | 14.55 | 0 / 0 | 3780 / 2882 | 14.55 |
| legacy | 热缓存旧分区开关 | 9.66 | 102.0 | 12.01 | 14.75 | 0 / 0 | 3774 / 2901 | 13.59 |
| repeat | 热缓存复测 | 9.44 | 101.8 | 11.94 | 14.18 | 0 / 0 | 3778 / 2908 | 13.06 |
| noUE | 仅保留 D3D 库 | 9.24 | 101.8 | 11.93 | 13.36 | 0 / 0 | 3773 / 2870 | 13.25 |
| noD3D | 仅保留 UE 用户缓存 | 9.50 | 101.1 | 12.11 | 15.41 | 0 / 0 | 3741 / 2862 | 14.31 |
| neither | 两个文件均移开 | 9.62 | 101.7 | 11.94 | 13.41 | 0 / 0 | 3773 / 2887 | 12.94 |
| restored | 两个文件均还原 | 9.63 | 101.7 | 11.87 | 13.66 | 0 / 0 | 3776 / 2893 | 13.66 |

在已热机器上，额外四轮各从同一份临时包 Saved 文件备份选择性恢复 D3DDriverByteCodeBlob*.ushaderprecache 与 Thames_PCD3D_SM6.upipelinecache。各条件单次，系统与显卡驱动全局缓存未动。日志证实 noD3D、neither 重新创建管线库，noD3D、restored 打开 120 条 UE 用户记录。移开这两个文件不足以复现首轮差异。首轮就绪前有至少 250 次 PSO 创建卡顿记录，步行第 1.806、1.985 秒的两次超 50 ms 帧没有同步的 PSO 耗时证据。下一步优先在新环境跟踪启动至行走前 3 秒，区分 PSO、I/O 和线程等待。一次 Legacy 对照不足以判断分段激活在独立包的净收益。

八轮均正常退出，无地面缺失、受阻、采样到的纹理预算超额或步行期静态网格等待日志。独立截图通过 THVantage 按 StagedB 的 0、5.5、6.86、21.9、22.55、23.2、26 秒相机位置和朝向，90° 视场，停稳后抽查。七张未见明显缺地面、缺整片建筑或默认材质。无法据此排除运动中的瞬时缺失。

复算时使用 `python3 scripts/bench1080.py captures/Dev11{first,warm,legacy,repeat,noUE,noD3D,neither,restored}`（zsh）。runtime 与 configuration 分开读取，编辑器也可标为 Development。pre_ready_pso_hitches_min 是就绪前累计日志的最大值，缺记录返回 null。user_pso_entries 仅统计用户缓存打开日志，new_library 标记是否见到新建日志，walk_mesh_wait_logs 是测量段等待日志条数。原始采集、日志及汇总在本地 captures/ 和 reports/，不随 Git 分发。
