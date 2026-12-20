exec(open("spiza.py",encoding="utf-8-sig").read().split("for n,c in [('KamenP'")[0])
mat('Terakota','b5573e',.76,0,True);mat('Obrub','954535',.7);mat('SivaMaslina','71796d',.41)
def move(o,x,y,X,Y,r):
 o.matrix_world=Matrix.Translation((X,Y,0))@Matrix.Rotation(r,4,'Z')@Matrix.Translation((-x,-y,0))@o.matrix_world
for o in list(s.objects):
 g=o.get('R02','');n=o.get('part','')
 if g=='IVAR 1':b.data.objects.remove(o,do_unlink=True);continue
 if g=='R02 • Garnitura' and o.active_material.name in ['Lan','Rub']:change(o,'Terakota' if o.active_material.name=='Lan' else 'Obrub')
 if g=='R02 • TV' and n in ['Komoda','Fronta']:change(o,'SivaMaslina')
 if g=='R02 • Fotelja':move(o,2.196,1.13,1.647,.96,.43)
 if g=='R02 • Tabure':move(o,2.532,1.654,.742,.884,.627)
 if g=='Umivaonik 1' and o.location.x>3:move(o,4.209,2.883,4.432,2.46,-pi/2)
 if n=='Rukohvat':print(n,list(o.location),list(o.dimensions))
q=Path('kat.py').read_text(encoding="utf-8-sig")
exec(q[q.index("def wc("):q.index("group('Kupaonica',1)",q.index("def wc("))].replace(';wc(1,4.433,1.607,pi)',''))
group('Mali WC')
box('Parapet WC','KamenP',4.46,1.385,0,4.675,2.88,1.2)
box('Polica','Kvarc',4.46,1.385,1.2,4.69,2.88,1.223)
ball('Plafonjera','Svila',5.128,2.12,2.39,.141,.141,.088)
group('Umivaonik 1',1)
box('Predzid','KamenP',4.433,2.12,0,4.615,2.883,2.53)
def light(x,y,z,w,r):
 d=b.data.lights.new('Toplo svjetlo','POINT');d.energy=w;d.color=(1,.69,.413);d.shadow_soft_size=r
 o=b.data.objects.new('Izvor',d);col.objects.link(o);o.location=(x,y,z+dz)
light(5.128,2.12,2.259,14,.18)
p=mat('Difuzor','fff1d2').node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(1,.61,.298,1);p.inputs['Emission Strength'].default_value=4.2
group('LED ispod rukohvata')
for a,c in [((4.38,1.19,1.108),(5.76,1.19,1.938)),((5.92,1.325,2.468),(5.92,2.96,3.468))]:
 rod('Difuzor','Difuzor',a,c,.008)
 for i in range(8):
  x,y,z=Vector(a).lerp(Vector(c),(i+.5)/8);light(x,y,z-.063,.62,.135)
group('Prijelaz u vrt')
for j in range(3):
 y=-3-j*.357;z=-.025-(j+1)*.142
 box('Čelo','KamenP',3.31,y-.337,-.695,4.846,y,z-.046,.007)
 for i in range(2):
  x=3.28+.8*i;box('Vapnenac','Kvarc',x,y-.358,z-.046,x+.797,y+.013,z,.008)
for name,h in [('Sedra','b6a48c'),('Sivi kamen','948c7b'),('Kadulja vrt','73855f'),('Cvijet','967da3'),('Humus','524033')]:mat(name,h,.85)
R=random.uniform
for i in range(15):
 x=.092+.215*i
 ball('Gredica','Humus',x,-3.22,-.51,.35,.59,.409)
 for j in range(3):
  y=-3.11-j*.282;z=-.19-.145*j
  bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
  for v in bm.verts:v.co*=R(.84,1.12);v.co.x*=.235;v.co.y*=.225;v.co.z*=.174
  obj('Kamen',random.choice(['Sedra','Sivi kamen'] ),bm,(x+R(-.07,.07),y,z),smooth=True)
 if i%2:continue
 for j in range(49):
  a=R(0,6.28);r=R(.02,.24);u=x+r*cos(a);v=-3.31+r*sin(a);z=R(.025,.205)-r*.46
  rod('Vlat','Kadulja vrt',(x,-3.31,-.23),(u,v,z),.014,.003,k=5)
  if j%3==0:rod('Lavanda','Cvijet',(u,v,z),(u+.1*(u-x),v+.1*(v+3.31),z+.083),.013,.007,k=6)
b.context.view_layer.update()
for g in ['R02 • Fotelja','R02 • Tabure','Umivaonik 1','IVAR 1','R02 • Garnitura']:
 vs=[o.matrix_world@Vector(v) for o in s.objects if o.get('R02')==g for v in o.bound_box]
 if vs: print(g,[(round(min(x[i] for x in vs),3),round(max(x[i] for x in vs),3)) for i in range(3)])
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(Path(('Imanje' if full else 'Kuca')+'_Terakota.blend').resolve()))
