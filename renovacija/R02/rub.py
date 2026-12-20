import bpy as b
from mathutils import Vector
s=b.context.scene
for o in s.objects:
 x,y,z=o.location;n=o.get('part','')
 if o.type=='MESH' and n and (n.startswith(('Zidni rukohvat','Rukohvat','Parapet WC')) or (y<0 and 0<x<5 and z<.21 and max(o.dimensions)>1)):
  print(n,[round(t,3) for t in (x,y,z,*o.dimensions)],o.active_material.name)
print([(m.name,[l.from_node.name for l in m.node_tree.nodes['Principled BSDF'].inputs[0].links]) for m in b.data.materials if m.name in ['Lan','Rub']])
