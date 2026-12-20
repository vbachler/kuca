from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import sys
preview='test' in sys.argv
for f,n in zip('SIBR',['georgia','georgiai','segoeuib','segoeui']):fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
W,H=960,600
c=canvas.Canvas('proba.pdf' if preview else 'Interijer.pdf',pagesize=(W,H))
c.setTitle('R02   /   Kuća uz mlin     •     Interijer i terase')
c.setAuthor('R02   /   Studija interijera')
ink='#23332f';rust='#98472e';cream='#f7f4ec';light='#e4d7bf'
def rect(x,y,w,h,color):
 c.setFillColor(HexColor(color));c.rect(x,y,w,h,stroke=0,fill=1)
def txt(x,y,text,font='R',size=13,color=ink):
 c.setFillColor(HexColor(color));c.setFont(font,size);c.drawString(x,y,text)
def para(x,y,text,width=237,size=13,color=ink):
 for r in simpleSplit(text,'R',size,width):
  txt(x,y,r,'R',size,color);y-=size*1.48
 return y
def pic(n,x,y,w,h):
 path=(n if (n.startswith('Plan') or n=='KatPresjek') else ('t' if preview else 'F')+n)+'.png'
 ratio=1888/1472 if (n.startswith('Plan') or n=='KatPresjek') else 1.6
 a=max(w,h*ratio);b=a/ratio
 c.saveState()
 p=c.beginPath();p.rect(x,y,w,h);c.clipPath(p,stroke=0);c.drawImage(path,x+(w-a)/2,y+(h-b)/2,a,b);c.restoreState()
def page(name,section):
 rect(0,0,W,H,cream);num=c.getPageNumber();k='p'+str(num)
 c.bookmarkPage(k);c.addOutlineEntry(name,k)
 txt(30,568,'R02     /     KUĆA UZ MLIN','B',10);txt(418,568,section,'B',10,rust);txt(902,568,'%02d'%num,'B',11)
def scene(n,title,area,detail,accent):
 page(title,area);pic(n,0,85,960,461)
 txt(29,32,title,'S',26);para(420,48,detail,500,12.5);rect(0,0,9,85,accent);c.showPage()
def duo(a,d,title,area,text1,text2):
 page(title,area);txt(30,495,title,'S',31)
 for i,(name,body) in enumerate([(a,text1),(d,text2)]):
  x=30+i*458;pic(name,x,176,442,277);para(x,142,body,422,13)
 c.showPage()
def plan(i,title,items):
 page(title,'RASPORED     /     LIST '+str(i+21));pic('KatPresjek' if i else 'Plan0',0,29,643,504)
 txt(675,490,title,'S',29);y=437
 for head,body in items:
  txt(675,y,head,'B',12,rust);y=para(675,y-23,body,251,12.4)-28
 txt(675,35,'3D presjek  /  bez mjerila','I',11)
 c.showPage()

exec(Path('stranice.py').read_text(encoding='utf-8-sig'))

