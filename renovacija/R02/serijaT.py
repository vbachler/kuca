from pathlib import Path
import sys,json
src=Path('izradiTM.py').read_text(encoding="utf-8-sig").replace("R02_Kamere.tm","R02_Terakota.tm").replace("[Path('Obilazak/", "[Path('Terakota4K/'+n+'.png'),Path('PokusMat/'+n+'.png'),Path('Put/'+n+'.png'),Path('probeT/'+n+'.png'),Path('Obilazak/")
exposure=dict(Van=5.6,Izlaz=2.2,Terasa=.8,Vrt=.6,Rub=.55,Balkon=1,Jasmin=1.2,Prozor=3,Vecer=5,Uspon=6.7,Natrag=6.8,Spust=6.5)
if Path('ev.json').exists():exposure.update(json.loads(Path('ev.json').read_text(encoding='utf-8-sig')))
src=src.replace(" if pr=='Camera':",""" if pr in ('mManualExposureBias','mAutoExposureBias'):p=swap(p,[1112,2,12],flt(-exposure.get(n,6)))
 elif pr=='Camera':""")
if sys.argv[1].startswith('Pokus'):
 src=src.replace('su(3840)','su(960)').replace('su(2160)','su(540)').replace('[1112,2,10],32','[1112,2,10],6')
exec(src)



