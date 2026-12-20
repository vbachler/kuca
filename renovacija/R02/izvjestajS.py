from pathlib import Path
import csv,io
from decimal import Decimal
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
for k,f in zip('rbt',['arial','arialbd','georgia']):fm.registerFont(TTFont(k,'C:/Windows/Fonts/'+f+'.ttf'))
for d in ['tmp/pdfs','output/pdf']:Path(d).mkdir(exist_ok=True,parents=True)
file='output/pdf/Maslinik_R02_02.pdf'
c=Canvas(file,pagesize=(842,595));c.setTitle('Maslinik | R02 • Ostava, kuhinja i blagovaonica')
dark='#263E35';brown='#90512D';paper='#FAF7EF'
def t(x,y,v,s=11,f='r',color=dark,right=False):
 c.setFont(f,s);c.setFillColor(color)
 (c.drawRightString if right else c.drawString)(x,y,v)
def start(n,title,sec):
 c.setFillColor(paper);c.rect(0,0,842,595,fill=1,stroke=0)
 t(35,560,'MASLINIK     /     R02     +     02',10,'b',brown);t(807,560,sec.upper()+'     /     0'+str(n),10,'b',dark,True)
 c.setStrokeColor('#BEC4B8');c.line(35,548,807,548)
 t(35,504,title,31,'t')
 t(35,20,'19. 12. 2026     /     Renovacija obiteljske kuće',9)
 t(807,20,'Blender Cycles     •     Path tracing     /     32 uzorka     /     1760 × 1100 px' if n<8 else 'Zagreb     /     Orijentacijske cijene u eurima',9,'r',dark,True)
def photo(pic,x,y,w):
 im=Image.open('S02'+pic+'.png');assert im.info['cycles.ViewLayer.samples']=='32' and im.size==(1760,1100)
 a=io.BytesIO();im.convert('RGB').save(a,'JPEG',quality=95,subsampling=0);a.seek(0)
 c.drawImage(ImageReader(a),x,y,w,w*.625)
def text(x,y,txt,w):
 line=''
 for a in txt.split():
  if fm.stringWidth(line+' '+a,'r',12)>w:t(x,y,line,12);y-=17;line=''
  line=(line+' '+a).strip()
 t(x,y,line,12)
def single(n,title,sec,pic,items):
 start(n,title,sec);photo(pic,35,111,590)
 for j,(head,txt) in enumerate(items):
  y=462-144*j;t(645,y,head,15,'t',brown);text(645,y-24,txt,164)
 c.showPage()
def duo(n,title,sec,items):
 start(n,title,sec)
 for x,(pic,head,txt) in zip([35,430],items):
  photo(pic,x,236,377);t(x,195,head,19,'t',brown);text(x,165,txt,367)
 c.showPage()
single(1,'Ostava, kuhinja i blagovaonica','Pregled izmjena','Otok',[('Kuhinja','Glatka svijetla obloga zamjenjuje pločice s uzorkom. Otok ima ravnu maslinastu plohu.'),('Ostava','Manja škrinja ostavlja više mjesta za regale i izvlačne kutije.'),('Blagovaonica','Dvije police i botaničke grafike dopunjuju zid uz stol. Prikaz rasvjete je na stranici 7.')])
single(2,'Tri zida za pohranu','Ostava','Ostava',[('17,88 m polica','IVAR kombinira 18 polica širine 83 cm i sedam širine 42 cm. Sve su duboke 30 cm.'),('Ispod prozora','Niski regali visine 124 cm ostavljaju prozor slobodnim. Bočni regali visoki su 226 cm.'),('Slobodan prolaz','U modelu je do ručke škrinje oko 1,23 m. Prije narudžbe treba provjeriti mjere i mjesta za sidrenje.')])
duo(3,'Raspored regala i škrinje','Ostava',[('Ivar','Pet polja za zalihe','Dva niska polja ispod prozora i tri visoka uz bočne zidove tvore cjelinu. U ukupno 25 polica ubrojene su gornje plohe i polica ispod ormarića. U ormariću su još dvije police.'),('Skrinja','Liebherr CFe 2080  /  353 l','Škrinja je široka 125 cm, duboka 71 cm i visoka 82 cm. U odnosu na prethodni model oslobađa 42 cm širine. Iznad poklopca nema polica. Pri ugradnji provjeriti ventilacijske razmake prema uputama proizvođača.')])
duo(4,'Od krumpira do brašna','Ostava',[('Krumpir','Kutije na kotačima','Dvije izvlačne kutije široke 78 cm smještene su ispod najniže police. Jedna je na prikazu izvučena. Manje drvene gajbice služe za razvrstavanje pakiranja.'),('Hrana','Pregledne zalihe','Široke posude od 4,2 l predviđene su za brašno, a uže od 2,3 l za rižu i zob. Staklenke od jedne litre drže manje zalihe pri ruci. Količine namirnica u troškovniku su primjer.')])
duo(5,'Glatke plohe i svijetlo drvo','Kuhinja i ulaz',[('Kuhinja','Svijetla zidna obloga','Umjesto uzorka pločica, svijetla površina povezuje radnu ploču s gornjim elementima. Ispod njih je radna rasvjeta. Na otoku više nema ukrasnih letvica.'),('Ulaz','Mjesto za kapute i obuću','Vješalice su na ravnoj drvenoj plohi. Uz klupu i ogledalo ostaje zatvoreni ormarić za obuću. I ovdje je uklonjena dekorativna obloga od okomitih letvica.')])
single(6,'Zid uz blagovaonski stol','Blagovaonica','Police',[('Dvije police','Bijele police BERGSHULT s nosačima TOMTHULT široke su 120 cm i duboke 20 cm.'),('Grafike','Dva okvira RÖDALM formata 30 × 40 cm povezuju motive masline s većom slikom na susjednom zidu.'),('Posuđe','Zdjele i šalice stoje na donjoj polici. Zelena staklena vaza na gornjoj polici ponavlja boju kuhinje.')])
duo(7,'Dan i večer za istim stolom','Rasvjeta',[('Stol','Dnevno svjetlo','Visilice su grupirane iznad stola. Drveni stol ima glatko postolje. U dnevnom kadru vide se odnos boja na zidovima i položaj polica prema stolu.'),('Vecer','Topla večernja rasvjeta','Uz manje vanjskog svjetla visilice jače ističu stol. U Twinmotion projekt prenesena su 32 izvora svjetla za kuću. Oba prikaza na ovoj stranici izrađena su u Blenderu pa se izgled u interaktivnoj šetnji može razlikovati.')])
R=list(csv.reader(open('Ostava_Zagreb.csv',encoding='utf-8-sig'),delimiter=';'))[1:]
def money(x):return f'{x:,.2f}'.replace(',','@').replace('.',',').replace('@','.')
total=Decimal(0)
for n,groups in [(8,['Ostava','Spremnici']),(9,['Blagovaonica','Namirnice'])]:
 start(n,'Oprema ostave' if n==8 else 'Blagovaonica i primjer zaliha','Nabava u Zagrebu')
 def row(y,values,bold=False):
  for i,(x,v) in enumerate(zip([40,293,468,616,708,800],values)):t(x,y,v,10,'b' if bold else 'r',brown if i==0 else dark,i>2)
 row(471,['Artikl i poveznica','Dimenzije ili pakiranje','Trgovina','Kom.','EUR/kom.','Ukupno'],True)
 y=445
 for g in groups:
  sub=Decimal(0);c.setFillColor('#E6EADD');c.rect(35,y-6,772,21,stroke=0,fill=1);t(40,y,g,11,'b');h=y;y-=23
  for zone,name,d,q,p,v,shop,url in R:
   if zone!=g:continue
   a=Decimal(p.replace(',','.'));sub+=a*int(q)
   row(y,[name,d,shop,q,money(a),v]);c.linkURL(url,(36,y-4,285,y+12),relative=0);y-=21
  t(800,h,money(sub),11,'b',dark,True);total+=sub;y-=6
 t(35,y-2,'Klik na naziv artikla otvara stranicu trgovca. Cijene i dostupnost provjeriti prije narudžbe.',10)
 if n==9:
  assert total==Decimal('1583.22')
  t(35,142,'Oprema bez namirnica',14,'b');t(800,142,money(total-sub)+' €',14,'b',dark,True)
  t(35,107,'Ukupno s namirnicama',21,'t',brown);t(800,107,money(total)+' €',21,'t',brown,True)
  t(35,70,'Iznos pokriva samo ovu dopunu. Izrada obloga po mjeri, tisak grafika, dostava i montaža nisu uključeni.',10)
  t(35,51,'Škrinja se nabavlja po narudžbi. Modeli artikala pojednostavljeni su za prikaz.',10)
 c.showPage()
c.save()
p=PdfReader(file);assert len(p.pages)==9 and sum(len(pg.get('/Annots',[])) for pg in p.pages)==23
assert '1.583,22' in p.pages[-1].extract_text()
print(Path(file).resolve())
