from PIL import Image,ImageDraw,ImageFont,ImageOps
import glob,sys,os,math
files=sorted(glob.glob(sys.argv[1]))
w,n=int(sys.argv[2]),int(sys.argv[3])
h=round(w*.62)
can=Image.new('RGB',(n*w,math.ceil(len(files)/n)*(h+20)),(20,24,28))
draw=ImageDraw.Draw(can)
for i,file in enumerate(files):
 im=Image.open(file).convert('RGB')
 im.thumbnail((w-3,h),Image.Resampling.LANCZOS)
 x=i%n*w;y=i//n*(h+20)
 can.paste(im,(x+(w-im.width)//2,y))
 draw.text((x+3,y+h+2),os.path.basename(file),fill='white')
can.save('build/sheet.jpg',quality=93)
