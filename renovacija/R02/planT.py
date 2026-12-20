import bpy as b
from pathlib import Path
s=b.context.scene
for o in s.objects:
 if o.get('part','').startswith(('Medupodest','Gaziste','Staklo vrata','Tavan stuba 1')):print(o['part'],[round(i,2) for i in [*o.location,*o.dimensions]],flush=True)
s.timeline_markers.clear();s.animation_data_clear()
s.camera.data.type='ORTHO';s.camera.location=(4.97,3.98,18);s.camera.rotation_euler=(0,0,0)
s.render.resolution_x=1760;s.render.resolution_y=1440
exec(Path('presjekM.py').read_text(encoding="utf-8-sig").replace("MPlan","PutPlan"))


