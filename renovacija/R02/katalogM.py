import json,csv,sys,re
from pathlib import Path
from PIL import Image
a=json.loads(Path('izbor.json').read_text(encoding='utf-8-sig'))
l=a['l']
names='Ostava|Ulaz|Kuhinja|Terasa|Balkon|Sobe'.split('|')
def eur(v):return f'{v:,.2f}'.replace(',',' ').replace('.',',')+' €'
for i,item in enumerate(l):item.append(names[sum(i>=j for j in [6,8,15,17,21])])
photos=list(zip('Kuhinja Fronta Ulaz Cipele Ostava Suho Vrt Terasa Zid Jasmin Soba Lan More Glina Plan0 Plan1'.split(),'Kuhinja|Fronte i keramika|Prošireni ulaz|Obuća i klupa|Velika ostava|Suha hrana|Terasa|Iz vrta|Balkon|Jasmin|Glavna soba|Tekstil|Srednja soba|Soba uz balkon|Prizemlje|Prvi kat'.split('|')))
Path('Maslinik_R02.html').write_text(Path('maslinik.html').read_text(encoding='utf-8-sig').replace('DATAJSON',json.dumps(a)).replace('PHOTOSJSON',json.dumps(photos)),encoding='utf8')
with open('Nabava_Zagreb.csv','w',encoding='utf-8-sig',newline='') as f:
 out=csv.writer(f,delimiter=';')
 out.writerow(['Pozicija','Zona','Proizvod','Mjera','Dobavljač','Količina','Cijena EUR','Iznos EUR','Napomena','Poveznica'])
 for i,(k,n,d,q,p,h,url,zone) in enumerate(l,1):out.writerow([i,zone,n,d,h,str(q).replace('.',','),str(p).replace('.',','),str(round(p*q,2)).replace('.',','),'Početna cijena bez PDV-a / m²' if k=='glassZ' else 'Po narudžbi' if k=='kf' else 'Provjeriti zalihu',url])
if 'html' in sys.argv:sys.exit()
import pymupdf as pdf
src=Path('knjiga.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('def scene(')].replace("'Interijer.pdf'","'Mpriprema.pdf'").replace('R02   /   Kuća uz mlin','Maslinik   /   R02').replace('KUĆA UZ MLIN','MASLINIK').replace("else 'F'","else 'M'").replace("path=(n if","path=('M'+n if"))
def link(x,y,t,url,size=12):
 txt(x,y,t,'B',size,rust);w=fm.stringWidth(t,'B',size);rect(x,y-2,w,.42,rust);c.linkURL(url,(x,y-3,x+w,y+size+2),relative=0,thickness=0)
def single(n,title,area,text):
 page(title,area);pic(n,0,85,960,461);txt(32,32,title,'S',26);para(398,52,text,532,12.4);c.showPage()
def duo(title,area,a,ta,b,tb):
 page(title,area);txt(30,490,title,'S',32)
 for i,(name,body) in enumerate([(a,ta),(b,tb)]):
  x=30+i*458;pic(name,x,171,442,277);para(x,139,body,424,13)
 c.showPage()
def plan(i,title,details):
 page(title,'PROSTORNI RASPORED');pic('Plan'+str(i),0,29,643,504);txt(670,490,title,'S',29);y=437
 for head,body in details:
  txt(670,y,head,'B',12,rust);y=para(670,y-23,body,255,12.4)-28
 txt(670,35,'Presjek modela bez mjerila','I',11);c.showPage()
def total(ids):return sum(l[i][3]*l[i][4] for i in ids if i!=7)
def catalog(title,start,end,foot):
 page(title,'NABAVA     /     ZAGREB');txt(30,502,title,'S',29);txt(741,504,eur(total(range(start,end))),'S',23)
 rect(30,448,900,31,ink)
 for x,label in zip([40,74,330,522,689,753,843],['BR.','ARTIKL','MJERA','POVEZNICA','KOL.','EUR / JED.','IZNOS']):txt(x,459,label,'B',9,cream)
 for j,i in enumerate(range(start,end)):
  k,n,d,q,p,h,url,_=l[i];y=425-34*j
  if j%2:rect(30,y-10,900,34,'#edeae1')
  for x,t in [(40,'%02d'%(i+1)),(74,n),(330,d),(689,str(q).replace('.',',')),(753,eur(p)),(843,eur(q*p))]:txt(x,y,t,'R',11 if k!='glassZ' else 10)
  link(522,y,h,url,11)
 para(32,90,foot,888,12.2)
 txt(32,25,'Klik na trgovinu otvara stranicu artikla. Cijene su informativne.','I',10);c.showPage()
rect(0,0,W,H,ink);c.bookmarkPage('cover');c.addOutlineEntry('Maslinik','cover')
pic('Kuhinja',334,0,626,H);txt(32,542,'R02     /     ZAGREB     /     19. 12. 2026.','B',11,light);txt(31,332,'Maslinik','I',61,cream);txt(33,277,'Kuća uz mlin','S',23,cream)
para(34,126,'Interijer, vrtna terasa i balkon',263,15,cream);txt(34,65,'14 pogleda    /    2 tlocrta    /    32 stavke','R',12,light);c.showPage()
plan(0,'Prizemlje',[('Ulaz','Stijena je pomaknuta 160 cm prema unutrašnjosti. Dubina predprostora povećana je s 1,64 na 3,24 m. Klizno krilo parkira uz klupu.'),('Ostave','Zadržane su pregrade i zasebni ulazi. U prizemlju više nema WC-a ni perilice. Prije radova treba riješiti odvod, vodu i novo mjesto za pranje rublja.'),('Terasa','Dvije nasuprotne skupine fotelja ostavljaju pristup vrtu uz desni rub.')])
duo('Vjetrobran preko cijele širine','ULAZ    /    07 – 08','Ulaz','Fiksno i pomično staklo zauzimaju širinu 244 cm. Uz otvoreno krilo ostaje približno 117 cm prolaza. Vrstu stakla i nosivost vodilice treba potvrditi s izvođačem.','Cipele','Dvije jedinice BISSA zauzimaju 98 cm zida i duboke su 28 cm. Zadržane klupa i letvice pomaknute su uz novu pregradu. Ormari za obuću pričvršćuju se u zid.')
duo('Dvije ostave','PRIZEMLJE    /    01 – 06','Ostava','Škrinja Liebherr od 497 l stoji uz bočni zid. Iznad poklopca nema polica. Prije kupnje provjeriti put unosa, razmake za ventilaciju i položaj utičnice.','Suho','Regal IVAR dubine 30 cm stane nasuprot vratima bivšeg WC-a. U obje ostave su posude za suhu hranu i drvene gajbice. Riža i zob su primjer prve zalihe.')
single('Fronta','Kadulja i terakota','KUHINJA    /    09 – 15','Visoke fronte AXSTAD prate okvir pećnice. Tamnozelene letvice otoka i stilizirani cvjetni motiv unose mediteranski karakter. Gornji elementi ostaju svijetli.')
single('Terasa','Četiri mjesta u vrtu','TERASA    /    16 – 17','Četiri fotelje od akacije okrenute su prema sredini. Modul iste serije bez jastuka služi kao stol visine 30 cm. Pristup dnevnom boravku ostaje otvoren.')
duo('Od terase do zelenog paravana','VANJSKI PROSTORI','Vrt','Vrtna garnitura ima presvlake FRÖSÖN u bež boji. Niski stol ima letvičastu površinu 81 × 81 cm.','Zid','Na bočnom rubu balkona tri drvene rešetke zajedno pokrivaju 180 cm. Klupa i stolić pomaknuti su prema unutra radi prostora za dvije žardinjere.')
single('Jasmin','Zeleni zid','BALKON    /    18 – 21','Četiri sadnice prikazane su nakon razrastanja. Prije postavljanja provjeriti nosivost balkona s mokrim supstratom, zaštitu od vjetra, sidrenje, odvodnju i uvjete prezimljavanja.')
plan(1,'Prvi kat',[('Glavna soba','Okvir 191 × 217 cm prima madrac 180 × 200 cm. Klupa je uz podnožje. Prolaz uz ormar i otvaranje sanduka treba provjeriti prije narudžbe.'),('Manje sobe','Okviri 100 × 210 cm odgovaraju odabranom rasporedu. Uzglavlje visine 92 cm nalazi se ispred dijela prozora. Provjeriti zaokret prozorskog krila.'),('Balkon','Jasmin je na strani prema zelenoj kući. Pogled prema vrtu ostaje otvoren.')])
single('Soba','Glavna soba','SPAVANJE    /    22 – 32','Bež tapecirani okvir i madrac debljine 26 cm nose slojeve prirodno obojenog pamuka i sivozeleni prekrivač. Postojeće visilice ostaju uz uzglavlje.')
duo('Tekstil u tri sobe','SPAVANJE','Lan','Nabori popluna i prekrivača modelirani su u 3D. Na bračnom krevetu su dva jastuka 50 × 60 cm, na manjima po jedan.','More','U srednjoj sobi radni stol ostaje uz prozor. Krevet ima spremnik ispod podnice. Tvrdoću madraca treba isprobati prije kupnje.')
single('Glina','Soba uz balkon','SPAVANJE','Isti manji okvir ponavlja se u sobi s balkonom. Postojeća grafika u boji gline daje toplinu neutralnoj posteljini.')
catalog('Ostave i ulaz',0,8,'Zbroj gore obuhvaća robu. Stavka 08 je zasebna početna cijena bez PDV-a. Ploština otvora 2,44 × 2,60 m služi za procjenu. Klizno krilo, profil, okov i montažu potvrditi u ponudi AluGlassa.')
catalog('Kuhinja',8,15,'Šest fronti i tri pakiranja ručki. Provjeriti postojeće korpuse, rupe za pante i ventilaciju uređaja. Motiv pločice i nijansa laka su interpretacije. Za oblogu od oko 1,22 m² računata su dva kartona. Priprema, ljepilo i rad su dodatni.')
catalog('Terasa i balkon',15,21,'Jasmin je računat po višoj ponuđenoj cijeni. Potrebna je potvrda veličine sadnice i sezonske dostupnosti. Stvarna količina supstrata ovisi o korijenskoj bali. Nosači i ugradnja nisu obračunati.')
catalog('Kreveti i madraci',21,25,'Okviri dolaze s podnicom i sandukom, a madraci su zasebni. Presvlake, šavovi i spojevi prikazani su približno. Za manji okvir trgovina navodi dulji rok isporuke. Provjeriti konačnu visinu ležaja.')
catalog('Posteljina',25,32,'Količine pokrivaju tri kreveta, po jednu garnituru za svaki. Postojeće plahte ostaju u uporabi. Nove navlake sadrže i jastučnice.')
page('Pregled troška','ZAGREB     /     KONTAKTI')
txt(30,493,'Pregled troška','S',33)
for j,n in enumerate(names):
 y=438-j*36;txt(32,y,n);txt(256,y,eur(total([i for i in range(len(l)) if l[i][-1]==n])),'B')
rect(30,240,350,1,ink);txt(32,212,'Artikli','B',15);txt(256,212,eur(total(range(len(l)))),'B',15)
txt(32,181,'Stijena bez PDV-a, od','R',13);txt(256,181,eur(6.344*140),'B',13)
para(32,133,'Dostava, montaža, instalacije i građevinski radovi nisu uključeni. Zadržani elementi iz prethodne verzije R02 ne ulaze u popis novih artikala.',344,12.5)
txt(457,493,'Gdje nabaviti','S',29)
for j,(shop,url) in enumerate(a['shops'].items()):link(459,442-j*31,shop,url,12)
link(459,283,'Liebherr  /  tehnički podaci',a['liebherr'])
para(459,239,'Dobavljači imaju zagrebačke poslovnice, mjesta za preuzimanje ili dostavu u Zagreb. Škrinja je dostupna po narudžbi. Stanje pojedinih poslovnica i rokovi nisu zajamčeni.',440,13)
para(459,124,'Modeli su crtani prema objavljenim mjerama i opisima. Prikazi iz Blendera služe za izbor rasporeda i završnih obrada. Točne izvedbene detalje treba provjeriti izmjerom.',440,13)
c.showPage();c.save()
with pdf.open('Mpriprema.pdf') as doc:
 doc.rewrite_images(quality=94);doc.save('Maslinik.pdf',garbage=4,deflate=True)
with pdf.open('Maslinik.pdf') as doc:
 links=[li.get('uri') for pg in doc for li in pg.get_links()]
 assert all(r[6] in links for r in l)
 print(len(doc),len(links),total(range(len(l))),len(doc.get_toc()))

