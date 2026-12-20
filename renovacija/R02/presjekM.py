import bpy as b, sys
from pathlib import Path
s=b.context.scene;cam=s.camera
s.cycles.device='CPU';s.cycles.samples=6;s.render.threads_mode='FIXED';s.render.threads=4
src=Path('kat.py').read_text(encoding='utf-8-sig')
exec(src[src.index('script=Path'):src.index('exec(script')])
script=script[script.index('for i,n in enumerate'):].replace("for i,n in enumerate(['Prizemlje','Kat','Tavan']):","for i,n in [(0,'MPlan0'),(1,'MPlan1')]:").replace("ob.get('level',-1)!=i", "(ob.get('level',-1)!=i and not (i==1 and ob.get('part','').startswith(('Gaziste','Uspon','Rub ','Profil ','Pregrada krakova'))))")
script=script.replace('1.205','1.31').replace('1.204','1.309').replace('1.201','1.306').replace("if not ob.hide_render and ob.get('R02')", "if ob.name.startswith('Tavan stuba 1.0'):ob.hide_render=True\n   if not ob.hide_render and (ob.get('R02') or ob.name.startswith('Istak'))")
exec(script)


