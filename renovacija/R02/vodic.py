from tmview import *
import io
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
for k,f in zip('rbt',['arial','arialbd','georgia']):fm.registerFont(TTFont(k,'C:/Windows/Fonts/'+f+'.ttf'))
draft='draft' in sys.argv
folder=Path('output/pdf')
tm=Path('TM4K')
names=list(cams)
def base(n):
 for p in (Path('Obilazak/'+n+'.png'),Path('S02'+n+'.png'),Path('probe/'+n+'.png')):
  if p.exists():
   assert draft or p.parent.name!='probe'
   return p
 raise ValueError(n)
def twin(n):
 return next((p for p in tm.glob('*') if p.stem==n and p.suffix.lower() in ('.png','.jpg','.jpeg')),None)
has=any(twin(n) for n in names)
pdf=Path('tmp/pdfs/skica.pdf') if draft else folder/('R02_Usporedba_4K.pdf' if has else 'R02_Obilazak.pdf')
txt=Path('opisi.txt').read_text(encoding='utf-8-sig').strip().splitlines();assert len(txt)==len(names)
W,H=1100,640
c=Canvas(str(pdf),pagesize=(W,H));c.setTitle('Maslinik • Obilazak kuće / R02')
G='#1F4135';A='#A74620';P='#F9F6EE';L='#DADCD0'
def t(x,y,v,s=12,f='r',col=G,r=False):
 c.setFont(f,s);c.setFillColor(col)
 (c.drawRightString if r else c.drawString)(x,y,v)
def wrap(x,y,v,wide,s=13):
 line=''
 for a in v.split():
  if fm.stringWidth(line+' '+a,'r',s)>wide:t(x,y,line,s);line='';y-=s*1.43
  line=(line+' '+a).strip()
 t(x,y,line,s);return y
def bg(k,title=None):
 c.bookmarkPage(k)
 if title:c.addOutlineEntry(title,k,level=0)
 c.setFillColor(P);c.rect(0,0,W,H,fill=1,stroke=0)
def button(x,y,label,ref,w=97):
 c.setFillColor(G);c.roundRect(x,y,w,28,5,fill=1,stroke=0)
 t(x+10,y+10,label,10,'b',P)
 c.linkRect('',ref,(x,y,x+w,y+28),relative=0,thickness=0)
images={}
def photo(p,x,y,w):
 p=str(p)
 if p not in images:
  im=Image.open(p).convert('RGB');ratio=im.height/im.width
  if draft:im.thumbnail((800,600))
  z=io.BytesIO();im.save(z,'JPEG',quality=93,subsampling=0);z.seek(0)
  images[p]=ImageReader(z),ratio
 im,ratio=images[p];c.drawImage(im,x,y,w,w*ratio)
def plan(x,y,w,i):
 n=names[i-1];(a,b,_),(u,v,_),f,_=cams[n];lvl=1 if 24<=i<=40 else 0
 photo('FlowPlan%d.png'%lvl,x,y,w)
 m=w/(13.2 if lvl else 14.9)
 x+=w*.5+(a-4.97)*m;y+=w*720/1760+(b-(4 if lvl else 2.53))*m
 phi=math.atan2(v-b,u-a);c.saveState();c.translate(x,y);c.rotate(math.degrees(phi))
 c.setFillColor(A);c.setStrokeColor(P);c.setLineWidth(1.4)
 q=c.beginPath();q.moveTo(20,0);q.lineTo(1,-6);q.lineTo(1,6);q.close();c.drawPath(q,stroke=1,fill=1);c.circle(0,0,5,fill=1,stroke=1);c.restoreState()
chapters=[(1,'Ulaz i hodnik'),(4,'Ostave'),(10,'Blagovaonica i kuhinja'),(14,'Boravak i izlaz u vrt'),(19,'Terasa'),(21,'Uspon na kat'),(24,'Hodnik i kupaonica'),(32,'Garderoba i tri sobe'),(38,'Balkon'),(40,'Silazak i povratak')]
bg('index','Obilazak kuće')
photo(base('Izlaz'),35,159,656)
t(35,590,'MASLINIK     /     R02                                       19. 12. 2026',12,'b',A)
t(35,545,'Od ulaza do vrta i natrag',37,'t')
t(35,118,'44 pogleda  /  prizemlje i prvi kat',20,'t')
wrap(35,90,'Odaberi poglavlje desno. Strelica na tlocrtu označava položaj i smjer pogleda. Prikazi su vizualizacije projekta, a ne fotografije izvedenog prostora.',630)
t(736,587,'POGLAVLJA',12,'b',A)
for j,(i,title) in enumerate(chapters):
 y=545-j*43;t(737,y,str(i).zfill(2),13,'b',A);t(778,y,title,16,'t')
 c.linkRect('','B'+str(i),(731,y-10,1070,y+22),thickness=0)
 c.setStrokeColor(L);c.line(737,y-13,1060,y-13)
button(737,85,'ZAPOČNI OBILAZAK','B1',145)
button(891,85,'O PRIKAZIMA','notes',131)
c.showPage()
for i,n in enumerate(names,1):
 title,desc=txt[i-1].split('|');ch=next(v for k,v in reversed(chapters) if k<=i)
 for version,p in [('B',base(n)),('T',twin(n))]:
  if not p:continue
  key=version+str(i);bg(key,ch if (i,ch) in chapters and version=='B' else None)
  t(31,603,'R02     /     '+ch.upper(),12,'b',A);t(1069,603,'%02d   /   44'%i,12,'b',A,True)
  t(31,555,title,32,'t')
  with Image.open(p) as im:rw,rh=im.size;ns=im.info.get('cycles.ViewLayer.samples')
  mw=min(808,476*rw/rh);photo(p,31+(808-mw)/2,300-mw*rh/rw/2,mw)
  t(857,512,'PRVI KAT' if 24<=i<=40 else ('STUBIŠTE' if i in (21,22,23,41,42,43) else 'PRIZEMLJE'),11,'b',A)
  plan(854,321,214,i)
  end=wrap(856,286,desc,211)
  assert end>105,(i,end)
  if twin(n):button(856,112,('USPOREDI  /  TWINMOTION' if version=='B' else 'USPOREDI  /  BLENDER'),('T' if version=='B' else 'B')+str(i),208)
  t(31,27,('Blender Cycles   /   '+str(ns)+' uzorka' if version=='B' else 'Twinmotion Path Tracer')+'   /   '+str(rw)+' × '+str(rh)+' px',11)
  button(856,61,'SADRŽAJ','index',98)
  if i in (10,44):button(963,61,'VEČER' if i==10 else 'DAN','B44' if i==10 else 'B10',101)
  for m,u in [(i-1,856),(i+1,963)]:
   r=('index' if m==0 else 'notes' if m==45 else ('T' if version=='T' and twin(names[m-1]) else 'B')+str(m))
   button(u,19,'PRETHODNO' if m<i else 'DALJE',r,99)
  c.showPage()
bg('notes','O prikazima')
t(39,583,'MASLINIK    /    R02',12,'b',A);t(39,523,'Kako čitati prikaze',35,'t')
for i,(a,d) in enumerate([('Položaj kamere','Na tlocrtu je vidljiv položaj kamere u modelu. Pogledi na stubištu prate zaokret u oba smjera. Na katu se spavaćoj sobi može pristupiti i kroz garderobu iz kupaonice.'),('Program prostorija','U prizemlju su umjesto malog WC-a i praonice dvije ostave. Na prvom katu prikazani su tuš i WC s malim umivaonikom te povezani prostor s dva umivaonika.'),('Izvori slika','Uključeno je 11 prethodnih kadrova i 33 dodatna prikaza iz Blendera. Ispod svake slike su podaci o izvornom renderu. '+('Gumb Usporedi vodi do pripadajućeg prikaza iz Twinmotiona. Omjer stranica, svjetlo i materijali mogu se razlikovati.' if has else 'Prikazi iz ove serije izrađeni su u Blender Cyclesu.')),('Mjerilo','Slike i tlocrti služe za procjenu prostornih odnosa. Širokokutni objektiv u uskim prostorijama naglašava dubinu. Za izvedbu treba provjeriti dimenzije i otvaranje vrata na lokaciji.')]):
 y=450-i*100;t(39,y,a,18,'t',A);wrap(303,y,d,728,14)
button(39,40,'SADRŽAJ','index');c.showPage();c.save()
p=PdfReader(str(pdf));print(pdf,len(p.pages));assert len(p.pages)==46+sum(bool(twin(n)) for n in names)
for page in p.pages:assert len(page.get('/Annots',[]))>0
