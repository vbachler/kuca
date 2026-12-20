import bpy as b, bmesh,math,random,sys
from math import sin,cos,pi
from mathutils import Matrix,Vector
from pathlib import Path
s=b.context.scene
random.seed(13)
def mat(n,hex,r=.46,m=0,cloth=False):
 a=b.data.materials.new(n);a.use_nodes=True
 p=a.node_tree.nodes.get('Principled BSDF')
 c=tuple((u/255)**2.2 for u in bytes.fromhex(hex))+(1,)
 a.diffuse_color=c;p.inputs[0].default_value=c;p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 if cloth:
  nt=a.node_tree;t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=380;t.inputs['Detail'].default_value=3
  bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.0009;bump.inputs['Strength'].default_value=.37
  nt.links.new(nt.nodes.new('ShaderNodeNewGeometry').outputs['Position'],t.inputs[0]);nt.links.new(t.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],p.inputs['Normal'])
  p.inputs['Sheen Weight'].default_value=.24
 return a
mat('Kadulja','848975');mat('Slonovaca','eee9dc');mat('Kvarc','ddd5c5',.31);mat('Bronca','957044',.31,.76)
mat('Grafit','343534',.34,.52);mat('Brtva','171912');mat('Indukcija','111619',.13,.37);mat('Displej','20272a',.19,.42);mat('Celik','b4b1a7',.3,.8)
mat('Lan','cfbda5',.86,0,True);mat('Tkanje','a49a81',.81,0,True);mat('Boucle','f1e8d5',.84,0,True);mat('Maslina','616944',.83,0,True);mat('Glina','ac5c3c',.8,0,True);mat('Rub','b0997e',.86);mat('List','50673a')
for a in ('glass',):
 p=b.data.materials[a].node_tree.nodes.get('Principled BSDF');p.inputs['Roughness'].default_value=.052;p.inputs['Alpha'].default_value=.145
def group(n,level=0,x=0,y=0,r=0):
 global col,L,tr
 L=level;col=b.data.collections.get(n)
 if not col:
  col=b.data.collections.new(n);s.collection.children.link(col)
 tr=Matrix.Translation((x,y,0))@Matrix.Rotation(r,4,'Z')
def obj(n,m,bm,co,rot=None,rad=0,smooth=False):
 data=b.data.meshes.new(n);bm.to_mesh(data);bm.free();data.update()
 o=b.data.objects.new(n,data);col.objects.link(o);o['level']=L;o['part']=n;o['R02']=col.name
 o.matrix_world=tr@Matrix.Translation(co)@(rot or Matrix.Identity(4))
 data.materials.append(b.data.materials[m])
 uv=data.uv_layers.new();offset=random.random()
 for f in data.polygons:
  f.use_smooth=smooth
  a=max(range(3),key=lambda j:abs(f.normal[j]))
  for j in f.loop_indices:
   v=data.vertices[data.loops[j].vertex_index].co
   u,w=v[1 if a==0 else 0],v[1 if a==2 else 2]
   if a!=2 and n.startswith(('Fronta','Letvica','Ormar')):u,w=w,u
   uv.data[j].uv=(offset+u*.88,w*.88+offset*.31)
 if rad:
  bev=o.modifiers.new('Zaobljenje','BEVEL');bev.width=rad;bev.segments=6 if rad>.016 else 3;bev.harden_normals=True
  o.modifiers.new('Normale','WEIGHTED_NORMAL')
 return o
def box(n,m,x,y,z,X,Y,Z,r=.002,angle=0,tilt=0):
 size=abs(X-x),abs(Y-y),abs(Z-z)
 bm=bmesh.new();bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((*size,1)))
 return obj(n,m,bm,((x+X)/2,(y+Y)/2,(z+Z)/2),Matrix.Rotation(angle,4,'Z')@Matrix.Rotation(tilt,4,'X'),min(r,min(size)*.487))
def rod(n,m,a,c,r,R=None,k=20):
 v=Vector(c)-Vector(a);bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=k,radius1=r,radius2=r if R is None else R,depth=v.length)
 return obj(n,m,bm,(Vector(c)+Vector(a))*.5,v.to_track_quat('Z','Y').to_matrix().to_4x4(),min(r*.12,.003))
def disk(n,m,x,y,z,Z,r,R=None):return rod(n,m,(x,y,z),(x,y,Z),r,R,52)
def line(n,m,P,r=.003):
 for a,c in zip(P,P[1:]):rod(n,m,a,c,r,k=10)
def ball(n,m,x,y,z,a,d,h,angle=0):
 bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=1,matrix=Matrix.Diagonal((a,d,h,1)))
 return obj(n,m,bm,(x,y,z),Matrix.Rotation(angle,4,'Z'),smooth=True)
def ring(n,m,x,y,z,r,w=.002):
 bm=bmesh.new();v=[[bm.verts.new(((r+w*cos(t*pi/4))*cos(i*pi/24),(r+w*cos(t*pi/4))*sin(i*pi/24),w*sin(t*pi/4))) for t in range(8)] for i in range(48)]
 for i in range(48):
  for j in range(8):bm.faces.new([v[i-1][j-1],v[i][j-1],v[i][j],v[i-1][j]])
 obj(n,m,bm,(x,y,z),smooth=True)
# Windows and old wall lights
for o in list(s.objects):
 if o.type!='MESH':continue
 n=o['part'];l=o['level'];x,y,z=o.location
 remove=n in ('Nosac zidne lampe','Cijev sjenila','Štit svjetiljke','Roleta','Kutija rolete','Utor','Vodilica')
 if l<2 and n=='Stolarija' and not (5.64<x<6.86 and y<.3) and not (2.4<y<2.8):remove=True
 if l==2 and n.startswith(('Doprozornik','Krilo L','Krilo D','Cijev oliva','Cijev vijka')):remove=True
 if l==2 and n=='Cijev panta' and x<.35:remove=True
 if remove:b.data.objects.remove(o,do_unlink=True)
 elif l==1 and (n in ('Stolarija','Kvaka balkonske stijene') and 2.4<y<2.8) and o.active_material.name!='glass':o.data.materials[0]=b.data.materials['Grafit']
 elif l==2 and n in ('Balkonski profil','Balkonski okvir','Prečka'):o.data.materials[0]=b.data.materials['Grafit']
def window(l,x,y,z,w,h,ang=0):
 group('R02 • Prozori '+str(l),l,x,y,ang)
 sign=-1 if y>7 else 1
 if ang:sign=-1
 def frame(a,c,t,T,d,r,m,n):
  for u in (a,c-r):box(n,m,u,d-.036,t,u+r,d+.036,T)
  for v in (t,T-r):box(n,m,a+r,d-.036,v,c-r,d+.036,v+r)
 frame(0,w,z,z+h,0,.044,'Grafit','Okvir')
 mid=w*.59 if w>1.4 else w*.50
 for i,(a,c) in enumerate([(.045,mid-.001),(mid+.001,w-.045)] if w>=1.19 else [(.045,w-.045)]):
  frame(a,c,z+.045,z+h-.045,sign*.023,.036,'Grafit','Krilo')
  frame(a+.036,c-.036,z+.081,z+h-.081,sign*.012,.006,'Brtva','Spoj')
  box('Ostakljenje','glass',a+.041,-.005,z+.085,c-.041,.005,z+h-.085,0)
  if i==0:
   u=c-.019;t=z+h*.45
   box('Kvaka prozora','Grafit',u-.014,.06*sign,t-.036,u+.014,.073*sign,t+.036)
   rod('Kvaka prozora','Celik',(u,.071*sign,t),(u,.119*sign,t),.009)
   rod('Kvaka prozora','Celik',(u,.119*sign,t),(u,.119*sign,t-.119),.01)
for l in (0,1):
 for a,z,w in [(.928+l*.054,.78,1.79),(4.258+l*.054,.78+.01*l,1.78)]+([(7.51,.80,1.73)] if l else []):
  window(l,a,7.91,l*2.75+z,w,1.36 if a==7.51 else 1.35)
window(0,7.79,.15,1.28,1.18,.78)
window(1,1.04,.15,3.55,1.18,1.35);window(1,3.08,.15,3.53,.96,1.35)
for y in [2.521,4.266]:window(2,.146,y,6.245,1.2,1.375,pi/2)
group('R02 • Prozori 1',1)
box('Ispuna balkona','plaster',7.25,2.46,5.03,9.64,2.76,5.35)

