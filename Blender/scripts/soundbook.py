"""Verify the session, sample credits and recombination of actual interleaved PCM stems."""
from pathlib import Path
import os,csv,json,hashlib,wave
import numpy as np
from soundlib import ROOT,MEDIA,unpack,loudness
os.chdir(ROOT)
def sha(file):return hashlib.sha256(Path(file).read_bytes()).hexdigest()
def csvrows(file):
 with (MEDIA/file).open(encoding='utf-8-sig',newline='') as h:return list(csv.DictReader(h))
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def work():
 sounds=[read(x) for x in Path('source/sound').glob('*.json') if 'site' in read(x)]
 instrument=read('source/notes/manifest.json')
 data=read(MEDIA/'mixes.json')
 score=csvrows('notes.csv');used={r['sample'] for r in score}
 archive=instrument['files']
 assert used <= set(r['file'] for r in archive)
 records=[];samples={}
 for r in archive:
  assert sha(Path('source/notes')/r['file'])==r['sha256']
  if r['file'] in used:samples[r['file']]=r['sha256']
 for r in sounds:
  assert sha(Path('source/sound')/r['file'])==r['sha256']
  samples[r['file']]=r['sha256']
 report={}
 for r in data:
  p=MEDIA/r['file'];fs,wav=unpack(p)
  assert fs==48000 and len(wav)==48000*r['seconds'] and sha(p)==r['sha256']
  info=loudness(p);assert info==r['levels']
  item=dict(sha256=sha(p),frames=len(wav),**info,stems={})
  if 'stems' in r:
   combined=np.zeros_like(wav,dtype='f8')
   for track in r['stems']:
    source=MEDIA/(track+'.wav')
    with wave.open(str(source),'rb') as h:assert h.getnchannels()==2 and h.getsampwidth()==3 and h.getframerate()==48000
    channels,buf=unpack(source);assert channels==fs
    combined+=buf
    item['stems'][track]=sha(source)
   delta=combined-wav.astype('f8')
   item.update(max_error_lsb=round(np.max(np.abs(delta))*8388608,3),rms_error_lsb=round(float(np.sqrt(np.mean(delta*delta)))*8388608,3))
   assert item['max_error_lsb']<6
   del combined,delta
  print(p.name,info,item.get('max_error_lsb'),flush=True)
  report[r['file']]=item
 Path('logs/audio_check.json').write_text(json.dumps(dict(sources=samples,files=report),indent=2,ensure_ascii=False),encoding='utf8')
 labels=['主片 · 配乐与环境','主片 · 纯环境','水线 · 原创配乐','街角 · 纯环境']
 for r,label in zip(data,labels):
  k=r['file'];l=r['levels']
  records.append(f"| [{k}](../film/audio/{k}) | {label} | {r['seconds']:.0f} s | {l['LUFS']:.1f} | {l['dBTP']:.1f} |")
 credits=[]
 for r in sorted(sounds,key=lambda x:x['site']):
  credits.append(f"| [{r['title']}]({r['site']}) | {r['author']} | {r['about']} | [{r['file']}](../source/sound/{r['name']}.json) |")
 mixed=report['After_Rain.wav'];street=report['Derby_Gate.wav']
 doc=f"""# 水线 Waterline

从金禧桥望向上游时，先有浮码头的水声和一声鸥鸣，再听到钢琴。飞近观景舱，低音弦乐接住机械低鸣。过西敏桥的几秒，弦乐让出空间，听觉的重心落在船头和拱腹之间。黄昏照亮石墙后，开头的音型拉长。最后一趟过桥的脚步和车轮声靠得很近，离地以后只剩雨和渐远的琴声。

## 听与剪

主片默认播放混音。用支持多声轨的播放器切到第二条，可单听城市。地点字幕有简中和英文两轨，按需打开。MP4 里的声音为 AAC 编码。下列原始母带均为 48 kHz、24 位立体声 PCM，响度采用 FFmpeg EBU R128 测量。

| 母带 | 内容 | 时长 | LUFS 综合 | 真峰值 dBTP |
| --- | --- | ---: | ---: | ---: |
{chr(10).join(records)}

将文件拖到 24 fps 工程的第一帧，采样起点对齐零秒。主片的 66 秒三维画面之后有 6 秒片尾。街角是独立的 10 秒连续镜头。使用母带或对应的一组分轨，避免把两者相叠。

- 01 键盘与竖琴、02 弦乐、03 河流和街声、04 机械与交通、05 脚步分别对应主片的五组声音。06 环境、07 车辆、08 脚步对应街角。
- 在剪辑软件中以立体声导入，保持左右通道，无需二次归一化。各分轨保持 0 dB 推子时，主片五轨与总混实际读回后的最大差值为 {mixed['max_error_lsb']:.0f} 个 24 位量化单位，街角三轨为 {street['max_error_lsb']:.0f} 个。单独发布的纯环境声和配乐另调过整体增益。
- [曲谱事件](../film/audio/notes.csv)记录每个音的起点、长度、音高、声像、使用的样本与移调量。[主片声效表](../film/audio/cues.csv)与[街角声效表](../film/audio/corner_cues.csv)分别有 {len(csvrows('cues.csv'))} 和 {len(csvrows('corner_cues.csv'))} 条事件。负时间表示在开头之前已开始的声音。合成风、混响等直接写在脚本中。
- [实际文件校验](../logs/audio_check.json) · [每秒电平与混音记录](../film/audio/mixes.json) · [相对位置和声像参考](walk/acoustics.csv)

## 摄影机之外的空间

[acoustics.py](../scripts/acoustics.py) 沿运镜表取摄影机朝向和附近移动对象的位置，估计车辆、渡船靠近和远离时的电平、音高和左右方位。[river_sound.py](../scripts/river_sound.py) 使用这些曲线、步态周期和有选择的现场采样安排声音。桥下叠加短反射与衰减尾音。路人的交谈留作背景，未编写对白。钟面特写里的高音属于配乐，未配整点报时。全片采用立体声，交付的 Blender 工程里没有实时声学仿真。

《水线》为本项目编写，共 {len(score)} 个发音事件，选用了 {len(used)} 份单音录音。乐器录音来自 [Versilian Studios · VSCO 2 Community Edition]({instrument['source']})，按 [CC0 1.0](../source/notes/LICENSE) 提供。保留[取样来源与版本](../source/notes/manifest.json)及[固定版本仓库]({instrument['repository']}/tree/{instrument['commit']})。钢琴、竖琴、弦乐和钟琴逐音合成，音符与混响可在 [score.py](../scripts/score.py) 调整。

## 录音来源

这些声音来自不同地点和日期，经裁剪、均衡、变速、空间化和叠录组成城市声场。伦敦街道底声取自 Palace Theatre 周围，巴士只采用低频车厢和引擎片段，避开了带有其他站名的报站录音。水面、鸥鸣和列车等用其他地点的近似声源替代。脚步从混凝土上的跑步原声逐步截取，再按画面重排。

[BigSoundBank](https://bigsoundbank.com/) 所用九份原始录音均标示 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。下表链接到各自的录音说明。最后一栏是保存有原始地址、长度和校验值的本地记录。

| 原始录音 | 录音者 | 原声内容 | 文件信息 |
| --- | --- | --- | --- |
{chr(10).join(credits)}

## 重新混音

在独立工作副本的根目录依次运行下列命令。前两步生成浮点中间文件，第三步写入同名 WAV。只改配比时可从第三步开始，前提是 build/audio 中已有完整的浮点文件。

```powershell
tools/py/python -X utf8 scripts/score.py
tools/py/python -X utf8 scripts/river_sound.py
tools/py/python -X utf8 scripts/mix.py
tools/py/python -X utf8 scripts/soundbook.py
```

[返回作品集](../index.html) · [其他资产与数据](来源与许可.md)
"""
 Path('docs/声音.md').write_text(doc,encoding='utf8')
 print(len(score),len(used),len(sounds))
if __name__=='__main__':work()
