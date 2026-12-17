// Independent project overlay. The unmodified Google Maps screenshot remains a separate PDF object.
const {createCanvas, Path2D}=require('@napi-rs/canvas'),fs=require('fs'),{PDFDocument}=require('pdf-lib');
const path='reports/',d=JSON.parse(fs.readFileSync(path+'London_progress.html','utf8').split('const data=')[1].split(/;\r?\nconst id=/)[0]);
const sheet=createCanvas(2560,1440),c=sheet.getContext('2d');c.scale(2,2);
const red='#cc1743',green='#00744c',purple='#6924af',ink='#132e44',blue='#22669c';
function lines(loc,col,w,a=1,dash=[],fill=0){
 let p=new Path2D(loc);c.lineCap='round'; c.lineJoin='round';c.lineWidth=w;c.setLineDash(dash);
 if(fill){c.globalAlpha=fill;c.fillStyle=col;c.fill(p)}
 c.globalAlpha=a;c.strokeStyle=col;c.stroke(p);c.globalAlpha=1
}
function box(x,y,w,h,col,r=8){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=col;c.fill()}
function type(text,x,y,size=14,col=ink,heavy=false){c.fillStyle=col;c.font=(heavy?'bold ':'')+size+'px "Microsoft YaHei"';c.fillText(text,x,y)}
c.save();c.clip(new Path2D(d.outer));for(let k of ['shops','homes'])lines(d[k],blue,2,.55);c.restore();
for(let [k,col,w] of [['outer',red,4.3],['front',purple,3],['records',purple,2.1],['close',green,3.2]]){
 lines(d[k],'white',w+2.6,.98);lines(d[k],col,w,1,k=='outer'?[]:[w*1.7,w*1.96],k=='outer'?0:.16)}
lines(d.tracks,'white',3,.81);lines(d.tracks,green,1.5,.92);
box(87,89,269,478,'#16365327',18);box(85,84,269,478,'#ffffff',18);
type('LONDON   /   UE5    +    CITY 21',104,116,13,green,true);
type('伦敦漫游建模范围',104,154,24,ink,true);
type('16.13 km²',104,208,38,ink,true);type('东西 4.30 公里   ×   南北 3.75 公里',104,238);
function key(n,label,color,dash=false){lines('M105,'+n+'h32',color,3.4,1,dash?[5,6]:[]);type(label,150,n+6,15,ink,true)}
key(274,'主体建模区，含河面',red);
key(309,'已细化的核心步行段',green,true);
key(344,'据照片或文献细化的立面',purple,true);
key(379,'已建商铺与住宅立面',blue);
type('5,470 处商铺和 2,327 处住宅立面',105,414,14);
type('部分门位和外观仍按资料推算。',105,436,14);
box(102,456,235,64,'#eef5f7');type('虚线为便于辨认而放宽，',113,481);type('不代表整片街区均已完成。',113,503);
type('截至 2026 年 12 月 16 日',105,545,13,green,true);
(async()=>{let pdf=await PDFDocument.create(),page=pdf.addPage([1280,720]);
for(let img of [await pdf.embedJpg(fs.readFileSync(path+'Google_14z_London_20261216.jpg')),await pdf.embedPng(sheet.toBuffer('image/png'))])page.drawImage(img,{x:0,y:0,width:1280,height:720});
fs.writeFileSync(path+'London_extent.pdf',await pdf.save())})()