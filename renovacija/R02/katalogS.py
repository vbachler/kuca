import json,csv,html
from pathlib import Path
L=json.loads(Path('spiza.json').read_text(encoding="utf-8-sig"))
with open('Ostava_Zagreb.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['Zona','Artikl','Mjera','Kom','EUR/kom','EUR','Trgovina','Poveznica'])
 for _,n,d,q,c,s,u,g in L:w.writerow([g,n,d,q,str(c).replace('.',','),f'{q*c:.2f}'.replace('.',','),s,u])
page="""<!doctype html><html lang="hr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Maslinik • Ostava i blagovaonica</title><style>
body{font:16px/1.6 system-ui;background:#f7f4ed;color:#26382d;margin:5% auto;width:min(92%,1170px)}h1,h2{font:normal clamp(34px,5vw,70px)/1.06 Georgia;margin:.4em 0}h2{font-size:36px}header{letter-spacing:.15em;font-size:13px;border-bottom:1px solid #929385;padding-bottom:15px}p{max-width:740px}a{color:#80512f}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));gap:22px;margin:32px 0 64px}figure{margin:0}img{width:100%;display:block}figure:first-child{grid-column:1/-1}figcaption{padding:9px 0;font:italic 20px Georgia}table{width:100%;border-collapse:collapse}td,th{padding:10px 6px;border-bottom:1px solid #d5d2c7;text-align:right}td:first-child,th:first-child{text-align:left}th{background:#324535;color:white}small{display:block;color:#656457}input{width:52px;font:inherit;background:white;border:1px solid #ccc;padding:4px}aside{overflow:auto}b{color:#88442e}tfoot{font-weight:bold}@media print{figure,tr{break-inside:avoid}section{display:block}figure{width:70%;margin:auto}}
</style><header>R02 &nbsp; / &nbsp; MASLINIK &nbsp; · &nbsp; 19. 12. 2026 &nbsp; &nbsp; <a href="#popis">NABAVA</a></header>
<h1>Ostava u tri poteza</h1><p>Dva visoka regala prate bočne zidove. Ispod prozora ostaje niska radna ploha, a škrinja od 353 l štedi 42 cm širine u odnosu na prethodni model. Poklopac se otvara prema praznom zidu.</p>
<p><b>25 polica IVAR</b> ukupne duljine 17,88 m, uključujući gornje plohe i policu pod ormarićem. U ormariću su još dvije police. Do ručke škrinje ostaje oko 1,23 m slobodnog prolaza. Prije kupnje provjeriti nišu, ventilaciju škrinje i pričvršćenja regala na licu mjesta.</p>"""
for head,txt,pics in [
('','','Ostava Pogled s ulaza|Ivar Regali od bora|Skrinja Škrinja i zatvoreni ormarić|Krumpir Kutija na kotačima|Hrana Suhe namirnice'),
('Mirna kuhinja','Maslinaste fronte, glatka svijetla obloga iza ploče za kuhanje i otok bez ukrasnih letvica.','Otok Kuhinjski otok|Kuhinja Radna ploha|Ulaz Glatka obloga s vješalicama'),
('Blagovaonica','Na policama je posuđe za svakodnevni stol. Dvije male botaničke grafike nastavljaju boje većeg krajolika.','Police Police i grafike|Stol Dan|Vecer Večer')]:
 if head:page+=f'<h2>{head}</h2><p>{txt}</p>'
 page+='<section>'
 for pic in pics.split('|'):
  f,t=pic.split(' ',1)
  assert Path('S02'+f+'.png').exists()
  page+=f'<figure><a href="S02{f}.png"><img loading="lazy" src="S02{f}.png" alt="{t}"></a><figcaption>{t}</figcaption></figure>'
 page+='</section>'
page+='<h2 id="popis">Nabava u Zagrebu</h2><p>Prikazane su vizualizacije iz Blendera. Modeli su izrađeni prema mjerama artikala i pojednostavljeni za prikaz. Količine namirnica su primjer. Popis obuhvaća ovu dopunu projekta. Postojeća oprema, izrada obloga po mjeri, tisak, dostava i montaža nisu uračunati. Cijene su orijentacijske. Provjerite zalihu i rok dobave kod trgovca, osobito za škrinju po narudžbi.</p><p><a href="Ostava_Zagreb.csv">Preuzmi izvorni popis CSV</a> · Količine se mogu mijenjati za probni izračun.</p><aside><table><thead><tr><th>Artikl / dobavljač</th><th>Kom.</th><th>EUR/kom.</th><th>EUR</th></tr></thead>'
for g in dict.fromkeys(r[-1] for r in L):
 print(g,round(sum(q*c for _,_,_,q,c,_,_,a in L if a==g),2))
 page+=f'<tbody><tr><th colspan="3">{g}</th><th></th></tr>'
 for _,n,d,q,c,s,u,a in L:
  if a==g:page+=f'<tr><td><a href="{u}">{html.escape(n)}</a><small>{d} · {s}</small></td><td><input aria-label="{n}" type="number" min="0" max="999" value="{q}" data-p="{round(100*c)}"></td><td>{c:.2f}</td><td></td></tr>'
 page+='</tbody>'
page+="""<tfoot><tr><td colspan="3">Ukupno s namirnicama</td><td id="total"></td></tr></tfoot></table></aside><script>
const eur=x=>(x/100).toLocaleString('hr-HR',{minimumFractionDigits:2});function calc(){let sum=0;for(let a of document.querySelectorAll('tbody')){let s=0;for(let b of a.querySelectorAll('input')){let p=b.dataset.p*Math.min(999,Math.max(0,Math.floor(+b.value)));s+=p;b.closest('tr').lastChild.textContent=eur(p)}a.querySelector('th:last-child').textContent=eur(s);sum+=s}document.querySelector('#total').textContent=eur(sum)}document.oninput=calc;calc()</script></html>"""
Path('Ostava_R02.html').write_text(page,encoding='utf8')
