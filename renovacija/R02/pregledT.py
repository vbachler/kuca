from PIL import Image,ImageDraw
import json,sys
from pathlib import Path
src=Path(sys.argv[1])
w=216;h=122
li=list(json.load(open('flow.json')))
out=Image.new("RGB",(w*5,(h+17)*9),'#161719')
for i,n in enumerate(li):
 p=src/(n+'.png')
 if not p.exists():continue
 im=Image.open(p)
 if src.name=='Terakota4K':assert im.size==(3840,2160),(n,im.size)
 x=i%5*w;y=i//5*(h+17)
 out.paste(im.convert('RGB').resize((w,h)),(x,y));ImageDraw.Draw(out).text((x+3,y+h+1),n)
out.save('tmp/pdfs/'+src.name+'.png')
