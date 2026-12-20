import bpy as b
for o in b.context.scene.objects:
 x,y,z=o.location
 if o.type=='MESH' and z<5.4 and (('vrat' in o.name.lower() or 'kvak' in o.name.lower()) or (1.85<o.dimensions.z<2.35 and max(o.dimensions.x,o.dimensions.y)>.58)):
  print(o.name,o.get('part'),[round(t,2) for t in (x,y,z,*o.dimensions)])
