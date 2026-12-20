import bpy as b
from mathutils import Vector
s=b.context.scene;dg=b.context.evaluated_depsgraph_get()
for x,y in [(5.43,.79),(6.37,1.26),(6.58,2.1),(6.9,5.04),(5.8,1.01)]:
 z=5.21;seq=[]
 for i in range(12):
  ok,p,n,i,o,m=s.ray_cast(dg,Vector((x,y,z)),Vector((0,0,-1)))
  if not ok:break
  z=p.z-.001;seq.append((o.name,round(p.z,2)))
 print(x,y,seq)
