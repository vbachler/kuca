import bpy as b
from mathutils import Vector
s=b.context.scene
for o in s.objects:
 if o.type=='MESH' and ('Pozadina' in o.name and 'Zid' in o.name or 'Susjed' in o.name or 'susjed' in o.active_material.name.lower() or (o.get('level')==0 and o.location.x>7.23 and 5.85<o.location.y<7.75 and o.location.z<.05 and not o.get('R02'))):
  print(o.name,o.active_material.name,tuple(round(q,1) for q in o.matrix_world @ (sum((Vector(c) for c in o.bound_box),Vector())/8)),tuple(round(q,1) for q in o.dimensions))
print('origin',b.data.objects['Noćni ormarić'].location,len(s.objects))

