import bpy as b
from mathutils import Vector
s=b.context.scene;dg=b.context.evaluated_depsgraph_get()
for x in [.2,1.7,2.95,3.8,4.7,5.1]:
 for y in [-3.05,-3.45,-3.92,-4.3]:
  ok,p,n,i,o,_=s.ray_cast(dg,Vector((x,y,.11)),Vector((0,0,-1)))
  if ok:print(x,y,round(p.z,3),o.name)

