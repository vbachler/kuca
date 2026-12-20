from pathlib import Path
for name in ['oprema','kuhinja','boravak']:exec(compile(Path(name+'.py').read_text(encoding="utf-8-sig"),name+'.py','exec'))
b.context.view_layer.update()
for o in s.objects:
 if o.type=='MESH':assert o['part'] not in ['Roleta','Kutija rolete','Nosac zidne lampe','Cijev sjenila','Štit svjetiljke']
print('R02',len(s.objects),flush=True)
script=Path('../R01/gradnja.py').read_text(encoding="utf-8-sig")
exec(script[script.index('s.timeline_markers.clear()'):].replace('Kuca_R01','Kuca_R02').replace("s.cycles.device='CPU'","s.cycles.device='GPU'").replace("['Prizemlje','Kat','Tavan']","['Prizemlje']").replace('1.205','1.31').replace('1.201','1.306').replace('1.204','1.309'))
