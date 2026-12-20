from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
names=list(json.loads(Path('flow.json').read_text()))
rows=[]
for i,n in enumerate(names,1):
 paths=list(Path('TM4K').glob(n+'.*'))
 if not paths:continue
 p=paths[0];b=next(p for p in (Path('Obilazak/'+n+'.png'),Path('S02'+n+'.png')) if p.exists())
 try:
  with Image.open(p) as im:
   assert im.size==(3840,2160),(p,im.size)
   im.load()
   row=Image.new('RGB',(480,156),'#fff')
   row.paste(im.resize((240,135)),(240,0))
   with Image.open(b) as base:
    w,h=base.size;dy=(h-w*9/16)/2
    row.paste(base.resize((240,135),box=(0,dy,w,h-dy)),(0,0))
   ImageDraw.Draw(row).text((5,136),str(i)+'   '+n,fill='#222')
   rows.append(row)
 except OSError:print('u izradi',p)
print(len(rows))
for j in range(0,len(rows),10):
 out=Image.new('RGB',(960,156*((len(rows[j:j+10])+1)//2)),'#eee')
 for i,r in enumerate(rows[j:j+10]):out.paste(r,(i%2*480,i//2*156))
 out.save('tmp/pdfs/provjera'+str(j//10)+'.png')
