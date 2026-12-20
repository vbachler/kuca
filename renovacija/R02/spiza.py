from pathlib import Path
src=Path('maslina.py').read_text(encoding="utf-8-sig")
src=src.replace("len(s.objects)>5500","Path(b.data.filepath).name.startswith('Imanje')")
exec(src[:src.index("for n,h in [('AXSTAD'")])
def change(o,m):o.data.materials[0]=b.data.materials[m]
for n,c in [('KamenP','ded9ca'),('Brasno','eee6d4'),('Krumpir','b1814b'),('Zemlja','89643d'),('Krumpir2','c9995d'),('Oznaka','f1eada'),('ListP','3f6448'),('Tinta','334436'),('StakloP','68856c'),('PijesakP','c39268'),('Mak','883d28'),('Jezgra','d4ac63')]:
 mat(n,c,.25 if n in ['StakloP','KamenP'] else .61)
for m in ['KamenP','Lak','AXSTAD','Krumpir','Krumpir2','Bijeli lim']:
 nt=b.data.materials[m].node_tree;bs=nt.nodes['Principled BSDF']
 t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=92 if m.startswith('Krumpir') else 245;t.inputs['Detail'].default_value=3
 bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.0018 if m.startswith('Krumpir') else .00029;bump.inputs['Strength'].default_value=.23
 nt.links.new(nt.nodes.new('ShaderNodeNewGeometry').outputs['Position'],t.inputs[0]);nt.links.new(t.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
# Keep actual sources outside opaque shades and preserve them for GLB
lights=[]
for o in list(s.objects):
 n=o.get('part','');g=o.get('R02','');x,y,z=o.location
 if o.type=='LIGHT' and o.data.type=='AREA':o.data.energy*=.47
 if g in ['Vintage Heritage','IVAR 2','Liebherr CFe 2500'] or (n=='Letvica' and g in ['Ulaz','R02 • Otok']) or (n=='Rebro' and g=='R02 • Blagovaonica'):
  b.data.objects.remove(o,do_unlink=True);continue
 if g=='R02 • Kuhinja' and n=='Obloga':change(o,'KamenP')
 if n in ('Kugla','Opal','Laneni abažur') and o.active_material and o.active_material.name=='Svila':
  h=o.dimensions.z/2
  lights.append((x,y,z-h-.056,2.2 if n=='Opal' else (5.6 if z-dz<2 and x<6 else 8.5),g))
 if g=='R02 • Kuhinja' and n=='Traka':lights.append((x+.05,y,z-.052,3.8,g))
 if g=='R02 • Blagovaonica' and n=='Baza':change(o,'walnut')
# Smooth kitchen and entry
group('Glatka obloga')
box('Poleđina','Lak',2.45,5.257,.103,2.47,6.986,.876,.003)
box('Podloga kuka','wood',7.211,4.668,.473,7.242,5.597,2.29,.005)
# Smaller chest, true outer envelope
src=Path('maslina.py').read_text(encoding='utf-8-sig');f=src[src.index("group('Liebherr"):src.index("group('AXSTAD")]
exec(f.replace("Liebherr CFe 2500","Liebherr CFe 2080").replace("1.774","2.108"))
for o in col.objects:
 o.location.y=2.108+(o.location.y-2.108)*1.25/1.67
 if o['part'] not in ['Znak','Tipka','Držač','Pant']:o.scale.x*=1.25/1.67
# Back wall low run, two tall runs, 1.8 m clear floor width between shelves
random.seed(72)
def label(x,y,z,word,scale=.014):
 font=b.data.curves.new('Tekst','FONT');font.body=word;font.size=scale;font.align_x='CENTER';font.align_y='CENTER';font.extrude=.00018
 o=b.data.objects.new('Tekst',font);col.objects.link(o)
 font.materials.append(b.data.materials['Tinta'])
 mesh=b.data.meshes.new_from_object(o.evaluated_get(b.context.evaluated_depsgraph_get()))
 a=b.data.objects.new('Etiketa',mesh);col.objects.link(a);a['part']='Etiketa';a['level']=0;a['R02']=col.name
 a.matrix_world=tr@Matrix.Translation((x,y,z))@Matrix.Rotation(pi,4,'Z')@Matrix.Rotation(pi/2,4,'X')
 b.data.objects.remove(o,do_unlink=True)
def crate(x,z):
 box('KNAGGLIG','wood',x-.115,-.15,z,x+.115,.16,z+.017)
 for sg in [-1,1]:
  v=.148*sg+.005
  for h in [.023,.093]:box('KNAGGLIG','wood',x-.115,v-.006,z+h,x+.115,v+.006,z+h+.056)
  box('KNAGGLIG','wood',x+sg*.105-.009,-.144,z,x+sg*.105+.009,.149,z+.15)
exec(Path('zrno.py').read_text(encoding='utf-8-sig'))
def tub(x,z,large,word,m,seed):
 if large and seed%2:
  word,m=('PALENTA','Jezgra') if seed==1 else ('RIŽA','Zrno')
 w=.075 if large else .04;d=.105 if large else .085;h=.23 if large else .30;y=random.uniform(-.003,.022)
 box('365 posuda','glass',x-w,y-d,z,x+w,y+d,z+h-.012,.012)
 top=h*(.38+.48*random.random())
 if m!='Brasno':grains(x,y,z+top,m,w-.014,d-.013)
 box('Sadržaj',m,x-w+.005,y-d+.005,z+.006,x+w-.005,y+d-.005,z+top,.011)
 box('365 poklopac','Slonovaca',x-w-.002,y-d-.002,z+h-.013,x+w+.002,y+d+.002,z+h,.004)
 if large:
  for side in (-1,1):box('Kopča','Kvarc',x-.041,y+side*d-.004,z+h-.036,x+.041,y+side*d+.004,z+h-.006)
 else:box('Preklop','Kvarc',x-.03,y+.016,z+h,x+.03,y+.075,z+h+.005)
 if seed%2 or large:
  box('Papir','Oznaka',x-w*.77,y+d,z+.069,x+w*.77,y+d+.001,z+.12,.001)
  label(x,y+d+.002,z+.097,word,.015 if large else .009)
  box('Crta','Tinta',x-w*.42,y+d+.002,z+.078,x+w*.42,y+d+.0023,z+.079,0)
def bin(x):
 for a in [-.323,.323]:
  for y in [-.099,.099]:rod('Kotač','Grafit',(x+a-.011,y,.028),(x+a+.011,y,.028),.028)
 box('Dno','wood',x-.39,-.15,.053,x+.39,.15,.07)
 for sg in [-1,1]:
  box('IVAR bok','wood',x+.38*sg-.01,-.15,.06,x+.38*sg+.01,.15,.37)
  box('IVAR sanduk','wood',x-.37,sg*.141-.009,.066,x+.37,sg*.141+.009,.368)
 box('Prihvat','walnut',x-.064,.15,.322,x+.064,.152,.348,.007)
def potato(x,y,z):
 r=random.uniform(.032,.047)
 o=ball('Gomolj',random.choice(['Krumpir','Krumpir2']),x,y,z,r*1.19,r*.84,r*.79,random.uniform(0,3))
 for v in o.data.vertices:
  p=v.co;v.co*=1+.056*sin(114*p.x+42*p.z)*cos(125*p.y-20*p.z)+.018*sin(p.z*170+p.y*146)
 for i in range(3):
  a=random.random()*6.28
  ball('Okce','Zemlja',x+.016*cos(a),y+.016*sin(a),z+r*.684,.0031,.0026,.0018)
def rack(name,x,y,ang,bays,H):
 group('IVAR '+name,0,x,y,ang)
 start=0
 for j,(w,levels,load) in enumerate(bays):
  for u in ([start+.015,start+.045+w] if j==0 else [start+.045+w]):
   for v in [-.128,.128]:
    box('Stup IVAR','wood',u-.015,v-.022,0,u+.015,v+.022,H,.0016)
    if v>0:
     for k in range(int(H/.096)-1):rod('Provrt','walnut',(u,.149,.092+k*.096),(u,.1505,.092+k*.096),.0025,k=8)
   for h in [.075,H*.49,H-.074]:box('Vez','wood',u-.011,-.11,h,u+.011,.11,h+.043)
  cx=start+.03+w/2
  if w>.8:
   for k in [-1,1]:rod('OBSERVATÖR','Celik',(cx-.42,-.151,H*.58-k*.271),(cx+.42,-.151,H*.58+k*.271),.004)
  for h in levels:box('Polica','wood',cx-w/2,-.15,h-.018,cx+w/2,.15,h,.002)
  if load in ['krumpir','povrće']:
   if load=='krumpir':tr.translation.y+=.21
   bin(cx)
   if load=='krumpir':
    rng=random.getstate()
    for layer in range(4):
     for k in range(8):
      for i in range(3):potato(cx-.313+k*.089+random.uniform(-.009,.009),-.078+i*.079+random.uniform(-.009,.009),.098+layer*.058+random.random()*.009)
    random.setstate(rng)
    for k in range(8):
     for i in range(3):potato(cx-.313+k*.089+random.uniform(-.012,.012),-.078+i*.079,.324+random.random()*.033)
    for a,c,h in [(-.216,.034,.379),(-.088,-.028,.393),(.011,.052,.377),(.184,-.031,.382),(.109,.015,.384),(.258,.036,.375)]:potato(cx+a,c,h)
   if load=='krumpir':
    tr.translation.y-=.21
    for ii in range(5):jar(cx-.309+.155*ii,levels[1],ii)
   for pos in (-.26,0,.26):crate(cx+pos,levels[0])
   if load=='povrće':
    for j1 in range(4):tub(cx-.29+j1*.189,levels[1],True,'BRAŠNO','Brasno',j1)
  elif load=='usko':
   for j1 in range(2):
    for k in range(2):tub(cx-.101+k*.202,levels[j1+1],True,'BRAŠNO','Brasno',k)
  elif load=='istok':
   closed(cx,1.25)
   for ii in range(5):jar(cx-.302+.148*ii,levels[1],ii)
   for pos in [-.253,0,.253]:crate(cx+pos,levels[0])
   for i in range(8):tub(cx-.35+.099*i,levels[2],False,'ZOB' if i%2 else 'RIŽA','Zob' if i%2 else 'Zrno',i)
  else:
   for ii in range(5):jar(cx-.303+.148*ii,levels[3],ii)
   for j2 in (0,5):
    for pos in [-.26,0,.26]:crate(cx+pos,levels[j2])
   for i in range(8):tub(cx-.35+.099*i,levels[1],False,'RIŽA' if i%2 else 'ZOB','Zrno' if i%2 else 'Zob',i)
   for k in range(4):tub(cx-.295+k*.194,levels[2],True,'BRAŠNO','Brasno',k)
  start+=w+.03
rack('prozor',7.561,.473,0,[(.83,[.47,.823,1.207],'krumpir'),(.83,[.47,.823,1.207],'povrće')],1.241)
rack('zapad',7.373,1.968,-pi/2,[(.83,[.132,.486,.828,1.171,1.49,1.805,2.139],'zapad'),(.42,[.132,.486,.828,1.171,1.49,1.805,2.139],'usko')],2.264)
rack('istok',9.476,.382,pi/2,[(.83,[.155,.504,.855,1.25,2.164],'istok')],2.264)
exec(Path('blag.py').read_text(encoding='utf-8-sig'))




