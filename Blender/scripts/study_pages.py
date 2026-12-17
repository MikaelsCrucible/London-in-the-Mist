"""Local two-up reference reader and controlled street A/B proof. All imagery remains local."""
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
def page(real=False):
 key='实景对照' if real else '街景对照'
 eyebrow='FIELD NOTES' if real else 'STREET STUDIES'
 source='photoPairs' if real else 'pairs'
 other='街景对照' if real else '实景对照'
 title='实景照片与三维重建' if real else '街景精修前后'
 intro='两边的站位、焦距和拍摄时间各异。请比较轮廓、进深和遮挡。' if real else '机位、焦距和曝光固定。拖动分界线，按住空格看旧版。'
 left='现场照片' if real else '旧版'
 right='Blender 重建' if real else '精修后'
 blurb='''照片仅作外观参考，各自署名、许可和原始链接随图列出。重建图来自本工程的 Blender 渲染，保留原始透视。部分使用历次试拍，以标注的文件为准。''' if real else '''旧版取自 PierFit，精修后取自 S11。另有局部补拍可切换到 S11 与 S13 对照。把两组场景放到同一个米制格网中，复用机位矩阵、镜头、偏移、裁剪距离、采样种子和色彩变换。天空 1，雨后。曝光固定为 −0.162 EV。对照时收起人物与交通集合，避免巴士或行人挡住待检查的立面。建筑、店内陈设、路树和灯具仍然可见。'''
 tools=('''<a class="chip" href="参考照片.html">全部参考照片 ↗</a>''' if real else '''<div class="seg" id="mode"><button data-mode="wipe" aria-pressed="true">滑动</button><button data-mode="side" aria-pressed="false">并排</button><button data-mode="old" aria-pressed="false">旧版</button><button data-mode="new" aria-pressed="false">精修后</button></div>''')
 metadata=('''<div id="credit"></div><div id="proof"></div>''' if real else '''<div class="fixed">1536 × 864　/　Cycles　/　AgX　/　24 采样上限</div>''')
 foot=('''<a href="照片署名.csv">照片署名表</a><a href="来源与许可.md">许可说明</a>''' if real else '''<a href="../logs/pairs.json">拍摄参数和哈希</a><a href="../film/Derby_Gate.mp4">街角一镜到底 ↗</a>''')
 body=f'''<!doctype html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · THAMES</title><link rel="stylesheet" href="atlas/study.css">
</head>
<body class="{'photos' if real else 'matched'}">
<header><a class="brand" href="../index.html"><span>←</span>THAMES</a><nav><a href="{other}.html">{other}</a><a href="漫游地图.html">漫游地图</a><a href="全景漫游.html">360° 环视</a><a href="../library/index.html">构件库</a></nav></header>
<main>
 <div class="lead">
  <div><div class="eyebrow">{eyebrow}<i></i>WESTMINSTER</div><h1>{title}</h1></div>
  <p>{intro}</p>
 </div>
 <section class="layout">
  <aside>
   <div class="filter">
    <select aria-label="选择分组" id="filter"><option value="-1">全部机位</option></select>
    <b id="total"></b>
   </div>
   <input id="search" placeholder="搜索地点或机位编号" type="search" autocomplete="off" aria-label="搜索地点或机位编号">
   <div id="rows" aria-label="可选视角"></div>
   <select id="jump" aria-label="跳至机位"></select>
  </aside>
  <section class="spread">
   <div class="top">
    <div class="cut"><span id="badge"></span><h2 id="where"></h2><span id="name"></span></div>
    <div class="buttons">
     <button id="previous" title="上一组  ←" aria-label="上一组">←</button>
     <span id="counter"></span>
     <button id="next" title="下一组  →" aria-label="下一组">→</button>
    </div>
   </div>
   <div class="controls">{tools}<button id="expand" class="chip" title="大图查看  F">放大查看 ⤢</button></div>
   <div id="slide" data-display="{'side' if real else 'wipe'}">
    <figure id="first"><img id="a" alt="{left}" draggable="false"><figcaption>{left}</figcaption></figure>
    <figure id="second"><img id="b" alt="{right}" draggable="false"><figcaption>{right}</figcaption></figure>
    {'' if real else '<div id="grip"><span>‹　›</span></div><input type="range" id="range" min="0" max="1000" step="1" value="460" aria-label="左侧旧版所占宽度">'}
    <p id="status" role="status" hidden></p>
   </div>
   <div class="links">
    <a href="#" id="origA" target="_blank" rel="noopener">打开{left}原图 ↗</a>
    <a href="#" id="origB" target="_blank" rel="noopener">打开{right}原图 ↗</a>
   </div>
   <div id="meta">{metadata}</div>
   <div class="explain">
    <div><h3 id="subject">观察记录</h3><p id="note"></p></div>
    <div id="survey"><p id="pose"></p><nav id="more"></nav></div>
   </div>
  </section>
 </section>
 <div class="fineprint"><p>{blurb}</p><nav>{foot}</nav></div>
</main>
<footer><span>THAMES　/　LONDON</span><span><a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors</a> · ODbL 1.0　<a href="来源与许可.md">© Environment Agency 2022 · OGL 3.0</a></span></footer>
<script src="atlas/{source}.js"></script><script src="atlas/study.js"></script>
</body></html>
'''
 Path('docs/'+key+'.html').write_text(body,encoding='utf8')
if __name__=='__main__':page();page(True)
