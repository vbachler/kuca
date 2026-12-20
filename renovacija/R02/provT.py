import bpy as b
for o in b.context.scene.objects:
 x,y,z=o.location
 if o.type=='MESH' and 4.35<x<5.96 and 1.37<y<3.12 and .01<z<2.66 and (o.dimensions.z>.3 or z>.81):print(o.name,o.get('part'),[round(u,2) for u in [x,y,z,*o.dimensions]])
