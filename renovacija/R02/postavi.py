from pathlib import Path
src=Path('../R01/imanje.py').read_text(encoding="utf-8-sig")
src=src[:src.index('cams=[(')]+"""cams=[('Kuhinja',(4.295,4.745,1.58),(.82,6.12,1.12),22,.57),('Blagovaonica',(6.63,4.70,1.585),(3.86,6.35,1.068),19,.45),('Boravak',(3.855,.64,1.521),(1.376,3.015,.926),20,.81),('Dnevna',(1.051,3.175,1.28),(3.557,1.74,1.084),18,.42),('Otok',(3.86,7.37,1.64),(1.68,6.053,1.135),21,.53),('Vrt',(3.8,-4.76,1.43),(2.91,.1,1.28),18,.15),('Prozori',(6.54,4.69,4.27),(5.16,7.85,4.02),20,1.15)]
"""+src[src.index('lightset='):]
src=src.replace('Imanje_R01','Imanje_R02').replace("s.cycles.device='CPU';s.render.resolution_x=704;s.render.resolution_y=440;s.cycles.samples=6","s.render.resolution_x=800;s.render.resolution_y=500;s.cycles.samples=7")
Path('imanje.py').write_text(src,encoding='utf8')
p=Path('izvozR.py')
s=p.read_text(encoding="utf-8-sig").replace("if m.type=='BEVEL':","if m.type=='BEVEL' and not o.get('R02'):").replace("if n.startswith('Pokućstvo'):root+=' - Namjestaj'","if o.get('R02'):root=o['R02']")
p.write_text(s,encoding='utf8')
