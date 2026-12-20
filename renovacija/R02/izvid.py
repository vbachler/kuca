import bpy as b
from collections import Counter
s=b.context.scene
for o in s.objects:
 if o.type!='MESH':continue
 x,y,z=o.location;n=o['part']
 if (7<x<9.8 and 4.93<y<6.26 and z<2.61 and not o.get('R02')) or (4.4<x<5.8 and 1.3<y<3 and z<2.6 and not o.get('R02') and n in ['Parapet WC','Pregrada','Zid','WC i ostava']) or (7.2<x<9.7 and 2.98<z<4.96 and 0<y<2.7 and not o.get('R02') and o.dimensions.length>1.3):
  print(n,*(round(a,3) for a in (*o.location,*o.dimensions)))
print(Counter(o.get('R02') for o in s.objects))

