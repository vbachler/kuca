import bpy as b,math
from mathutils import Vector,Matrix
from pathlib import Path
from collections import defaultdict
s=b.context.scene
dst=Path('TerakotaR02.glb').resolve()
groups=defaultdict(list)
roots={}
def folder(name):
 if name not in roots:
  roots[name]=b.data.objects.new(name,None);s.collection.objects.link(roots[name])
 return roots[name]
def turn(o,x,y,degrees):
 p=Vector((x,y,0));o.matrix_world=Matrix.Translation(p)@Matrix.Rotation(math.radians(degrees),4,'Z')@Matrix.Translation(-p)@o.matrix_world
for o in list(s.objects):
 if o.type=='LIGHT' and o.data.type=='POINT':
  o.data.energy*=.64
  o.name='Svjetlo '+str(len(roots))+' '+str(o.name)
  o.parent=folder('Rasvjeta')
  continue
 if o.type!='MESH':continue
 n=o.get('part','')
 if not n and not o.name.startswith('Rasvjeta'):continue
 l=o.get('level',0);x,y,z=o.location
 if n in ('Vrata','Vrata tavana','Cijev panta sobnih vrata'):continue
 if n=='Ulazna vrata':turn(o,3.225,.249,92)
 if n=='Vratašca tavana':turn(o,6.751,3.015,-89)
 if n.startswith('Kapak L'):turn(o,9.732,3.795,-100)
 if n.startswith('Kapak D'):turn(o,9.732,4.952,100)
 if n.startswith('Šalaporka vrata'):turn(o,9.717,3.021,-165)
 if n in ('Balkonska vrata','Staklo vrata','Kvaka balkona','Rozeta balkona','Ispuna vrata'):continue
 if l==1 and (n in ('Kvaka balkonske stijene','Rozeta balkonske stijene') or n=='Stolarija' and 7.24<x<8.07 and 2.45<y<2.77):continue
 if n=='Balkonski profil' and y<3.77 and o.dimensions.z<1.8:continue
 for m in o.modifiers:
  if m.type=='BEVEL' and not o.get('R02'):m.width=.0018;m.segments=2;m.limit_method='ANGLE';m.harden_normals=True
 root=['00 Prizemlje','01 Kat','02 Tavan','03 Krov'][l] if n else 'Rasvjeta'
 if o.get('R02'):root=o['R02']
 groups[(root,o.active_material.name,n.split(' · ')[-1].split(' ')[0])].append(o)
b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
b.ops.object.select_all(action='DESELECT')
import bmesh
print('Processing',len(groups),flush=True)
for (root,mat,name),items in groups.items():
 bm=bmesh.new()
 for o in items:
  data=b.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg)
  data.transform(o.matrix_world)
  bm.from_mesh(data)
  b.data.meshes.remove(data)
 data=b.data.meshes.new(name)
 bm.to_mesh(data);bm.free()
 data.materials.append(b.data.materials[mat])
 a=b.data.objects.new(name+' '+mat,data);s.collection.objects.link(a);a.parent=folder(root)
print('Merged',flush=True)
for m in b.data.materials:
 if not m.use_nodes:continue
 p=m.node_tree.nodes.get('Principled BSDF')
 if not p:continue
 if m.name in ['glass','glassblock','flutedglass']:
  p.inputs['Transmission Weight'].default_value=0
  p.inputs['Alpha'].default_value={'glass':.115,'glassblock':.47,'flutedglass':.75}[m.name]
  m.surface_render_method='BLENDED'
 if m.name in ['opal','Mlijecno staklo','Svila']:
  p.inputs['Emission Color'].default_value=(1,.86,.64,1);p.inputs['Emission Strength'].default_value=8.0
for o in s.objects:
 o.select_set(o in roots.values() or o.parent in roots.values())
b.ops.export_scene.gltf(filepath=str(dst),export_format='GLB',use_selection=True,export_lights=True,export_yup=True,export_cameras=False,export_extras=False)
print('WALK OK',len(groups),dst.stat().st_size)





