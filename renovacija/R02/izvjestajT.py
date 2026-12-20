from pathlib import Path
import sys
def read(n):return Path(n).read_text(encoding="utf-8-sig")
txt=read('opisi.txt').strip().splitlines()
txt[2]='Hodnik prema boravku|Uz lijevu stranu hodnika su velika ostava i mali WC. Na kraju se otvara pogled u dnevni prostor.'
txt[8]='Mali WC|Uz školjku je niska polica iznad vodokotlića. Plitki ormarić je desno od ulaza. Klizna vrata otvaraju se uz zid hodnika.'
txt[14]='Boravak s ulaza|Garnitura u boji terakote prati kut prostorije. Fotelja i tabure pomaknuti su u stranu kako bi prolaz na terasu ostao slobodan.'
txt[15]='Pogled iz boravka|Ispod televizora je viseća komoda s mat sivozelenim frontama. Između komode i kauča prolazi se prema blagovaonici.'
txt[16]='Prema vrtu|Od ruba garniture pogled vodi kroz staklenu stijenu prema sjenici. Prolaz do praga ostaje slobodan.'
txt[21]='Prvi krak|Topla svjetlosna linija skrivena s donje strane rukohvata prati nagib stuba.'
txt[25]='Mali umivaonik|Ogledalo, ormarić i mali umivaonik sada su na istom zidu kao školjka, između nje i vrata.'
txt.insert(20,'Silazak u vrt|Tri široka kamena gazišta povezuju terasu s travnjakom. Uz njihov rub kamenjar s lavandom prati pad terena.')
Path('opisiT.txt').write_text('\n'.join(txt),encoding='utf8')
def update(src):return src.replace('TM4K','Terakota4K').replace('opisi.txt','opisiT.txt').replace("Path('Obilazak/", "Path('Put/'+n+'.png'),Path('Obilazak/")
Path('galT.py').write_text(update(read("galerija4k.py")).replace('R02_Usporedba_4K.pdf','R02_Terakota_4K.pdf').replace('Za usporedbu je središnji dio starijih prikaza iz Blendera prikazan u omjeru 16 ∶ 9. U PDF-u su prikazi u izvornom omjeru.', 'Blender Cycles 1920 × 1080 i Twinmotion Path Tracer 3840 × 2160. Oba prikaza koriste isti položaj kamere.').replace('Usporedba_R02.html','R02_Terakota.html'),encoding='utf8')
src=update(read('vodic.py')).replace("FlowPlan","PutPlan").replace("24<=i<=40","25<=i<=41").replace("21,22,23,41,42,43","22,23,24,42,43,44").replace('Ostave','Ostava i WC')
for i in [40,38,32,24,21]:src=src.replace("("+str(i)+",'","("+str(i+1)+",'")
src=src.replace("44 pogleda","45 pogleda").replace("/   44","/   45").replace("m==45","m==46").replace("10,44","10,45").replace("'B44' if i==10 else 'B10'","version+('45' if i==10 else '10')").replace("==46+","==47+")
src=src.replace("U prizemlju su umjesto malog WC-a i praonice dvije ostave.","U prizemlju su mali WC i velika ostava s regalima IVAR i škrinjom.").replace("Uključeno je 11 prethodnih kadrova i 33 dodatna prikaza iz Blendera.","Svaki od 45 položaja prikazan je u Blender Cyclesu i Twinmotion Path Traceru.").replace("photo(base('Izlaz')","photo(twin('Salon')").replace("Od ulaza do vrta i natrag","Terakota i maslina").replace("Odaberi poglavlje desno. Strelica na tlocrtu označava položaj i smjer pogleda. Prikazi su vizualizacije projekta, a ne fotografije izvedenog prostora.","Odaberi poglavlje pa gumb Usporedi za isti pogled u drugom programu. Strelica na tlocrtu pokazuje mjesto i smjer gledanja.")
assert len(list(Path('Terakota4K').glob('*.png')))==45
src=src.replace('R02_Usporedba_4K','R02_Terakota_4K')
if 'mail' in sys.argv:
 src=src.replace('R02_Terakota_4K','R02_Terakota_pregled').replace("if draft:im.thumbnail((800,600))","im.thumbnail((1600,1000),Image.Resampling.LANCZOS)").replace("quality=93,subsampling=0","quality=84,optimize=True").replace("Ispod svake slike su podaci o izvornom renderu.","Za e-poštu su slike smanjene. Dimenzije ispod slika odnose se na izvornike.")
exec(src)


