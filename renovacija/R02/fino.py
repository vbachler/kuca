import bpy as b, bmesh, sys
from pathlib import Path
s=b.context.scene
# Replace long, thin triangles in the landscapes with vertical strips.
for o in list(s.objects):
 if o.get('part')=='Obzor':
  old=o.data
  pts=[v.co.copy() for v in old.vertices]
  top=sorted(pts[2:],key=lambda v:v.x);bottom=min(v.z for v in pts)
  coords=[(v.x,v.y,z) for v in top for z in [bottom,v.z]]
  data=b.data.meshes.new('Krajolik')
  data.from_pydata(coords,[],[(i,i+2,i+3,i+1) for i in range(0,len(coords)-2,2)])
  data.materials.append(o.active_material);o.data=data
  uv=data.uv_layers.new()
  for j,l in enumerate(data.loops):
   x,y,z=coords[l.vertex_index];uv.data[j].uv=x,z
 if o.get('part') in ('Ormar','Sokl') and o.location.z>2.75 and 6.46<o.location.x<6.85 and 4.68<o.location.y<5.64:
  mod=o.modifiers.new('Izrez za dimnjak','BOOLEAN');mod.operation='DIFFERENCE';mod.object=b.data.objects['Dimnjak'];mod.solver='EXACT'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath)
if 'render' in sys.argv:
 gpu=b.context.preferences.addons['cycles'].preferences;gpu.compute_device_type='OPTIX';gpu.get_devices()
 for d in gpu.devices:d.use=d.type=='OPTIX'
 s.cycles.device='GPU';s.render.use_persistent_data=True;s.render.threads_mode='FIXED';s.render.threads=8
 for i in (8,17):
  s.frame_set(i);s.render.filepath=str(Path(('FApartman' if i==8 else 'FDetalj')+'.png').resolve());b.ops.render.render(write_still=True)
