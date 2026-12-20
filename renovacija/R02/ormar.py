import bpy as b, sys
from pathlib import Path
s=b.context.scene
items=[o for o in s.objects if o.get('R02')=='Visilice 1' and o.location.y>11]
print([o.name for o in items])
assert len(items)==2
for o in items:
 o.location.x-=.627;o.location.y-=4.899;o['R02']='Apartman'
 for c in list(o.users_collection):c.objects.unlink(o)
 b.data.collections['Apartman'].objects.link(o)
p=Path('fino.py').read_text(encoding="utf-8-sig")
exec(p[p.index('b.context.preferences'):])
