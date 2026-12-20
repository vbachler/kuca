import bpy as b
from pathlib import Path
b.context.preferences.filepaths.save_version=0
for o in list(b.context.scene.objects):
 if o.get('R02')=='Lođa' and o.location.x<7.84 and o['part']=='List':b.data.objects.remove(o,do_unlink=True)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath)
if 'plan' in __import__('sys').argv:exec(Path('presjekM.py').read_text(encoding="utf-8-sig").replace("[(0,'MPlan0'),(1,'MPlan1')]","[(1,'MPlan1')]"))
