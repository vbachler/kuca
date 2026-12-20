from pathlib import Path
src=Path('uredi.py').read_text(encoding="utf-8-sig")
exec(src[:src.index("src=Path('kuhinja")])
full=len(s.objects)>5500
dz=.035 if full else 0
basegroup=group
def group(*args):
 basegroup(*args);tr.translation.z+=dz
def surface(n,m,v,f,smooth=True):
 bm=bmesh.new();vs=[bm.verts.new(p) for p in v]
 for q in f:bm.faces.new([vs[i] for i in q])
 return obj(n,m,bm,(0,0,0),smooth=smooth)
def cloth(n,m,w,h,fn):
 v=[fn(i/w,j/h) for j in range(h+1) for i in range(w+1)]
 return surface(n,m,v,[(i,i+1,i+w+2,i+w+1) for j in range(h) for i in range(j*(w+1),j*(w+1)+w)])
for n,h in [('AXSTAD','758878'),('Lak','244d3d'),('Kreda','ede6d7'),('Glazura','f5eedb'),('Modra','456777'),('Zrno','e5cd93'),('Zob','bb8e58'),('Bijeli lim','f4f4f3'),('Elho','b85a38'),('Tamni list','244727'),('Svjezi list','5b873c')]:mat(n,h,.3 if n in ['Lak','Glazura','Bijeli lim'] else .51)
for n,h in [('Boucle pijesak','d1bda7'),('Percale','ebdfcb'),('Indira','899180'),('Froeson','d9cdb7')]:mat(n,h,.84,0,True)
def replace(o,m):o.data.materials[0]=b.data.materials[m]
for o in list(s.objects):
 if not o.get('part'):continue
 n=o['part'];g=o.get('R02','');x,y,z=o.location;z-=dz
 rem=g in ('Vrtni stol','Terasa','Praonica','Mali WC','Sanitarije 0','Umivaonik 0') or g.startswith('Soba ·') or n=='Parapet WC'
 if g=='Ulaz':
  if x>9:rem=True
  elif y>6.14:rem=True
  else:o.location.y+=.348
 if g=='Galerija 0' and 7.19<x<7.38:o.location.z+=.172
 if g=='Lođa':
  if x<8.30:rem=True
  else:o.location.x-=.464
 if g=='R02 • Kuhinja':
  if n=='Ormar':replace(o,'AXSTAD')
  if n=='Fronta' or n in ('Ručka','Nosač') and abs(z-1.14)>.01:rem=True
  if n=='Pećnica':o.location.z+=.031
  if n in ('Regulator','Staklo pećnice') or n=='Ručka' and abs(z-1.14)<.01:o.location.z+=.031
 if g=='R02 • Otok' and o.active_material.name=='wood':replace(o,'Lak')
 if z<2.61 and x>7.19 and (n.startswith('Vjetrobran ') or n in ['Rukohvat vrata','Spoj kvake'] and 5.1<y<5.3 or n in ['Zid','Sokl'] and x>9.2 and 6.05<y<6.19):rem=True
 if rem:b.data.objects.remove(o,do_unlink=True)
# reuse the two runs of entry cabinetry as one continuous run
src=Path('uredi.py').read_text(encoding='utf-8-sig')
exec(src[src.index("def run("):src.index("def rug(")])
group('Ponovno složeni ormari')
run(9.05,3.094,3.733,'Kadulja',N=2);run(9.05,5.36,7.752,'Kadulja',N=5)
# full width entrance, two parallel panels parked left
group('AluGlass • Zagreb')
box('Vodilica','Grafit',7.2,4.46,2.526,9.64,4.586,2.60,.004)
for x,y,w in [(7.21,4.555,1.235),(7.247,4.49,1.226)]:
 box('Staklo','glass',x,y-.006,.022,x+w,y+.006,2.53)
 for a in [x,x+w-.024]:box('Profil','Grafit',a,y-.016,.014,a+.024,y+.016,2.54)
 for z in [.014,2.49]:box('Profil','Grafit',x,y-.016,z,x+w,y+.016,z+.033)
for y in [4.444,4.538]:
 # recessed pull at the leading edge
 rod('Prihvat','Bronca',(8.423,4.482,1.105),(8.423,4.498,1.105),.032)
 break
for i in range(2):
 group('BISSA 70530218',0,7.22,6.434+i*.495)
 box('Korpus','wood',0,0,.074,.251,.49,.93)
 box('Postolje','wood',.007,0,0,.205,.49,.084)
 for h in [.078,.493]:
  box('Preklop','wood',.248,.004,h,.279,.486,h+.392,.004)
  box('Utor','walnut',.251,.006,h+.394,.254,.484,h+.411)
 box('Polica','wood',0,0,.908,.28,.49,.93)
# pantry: two units under window? keep window completely free, shelves on side and back
def shelf(i,x,y,a):
 group('IVAR '+str(i),0,x,y,a)
 for u in [-.43,.43]:
  for v in [-.128,.128]:box('Stup','wood',u-.015,v-.022,0,u+.015,v+.022,1.79)
  for z in [.105,.531,.97,1.43,1.742]:box('Vez','wood',u-.014,-.132,z,u+.014,.132,z+.038)
 for k in [-1,1]:rod('Ukriženje','Celik',(-.426,-.146,.84-k*.272),(.426,-.146,.84+k*.272),.004)
 for j,z in enumerate([.177,.642,1.094,1.553]):
  box('Polica','wood',-.414,-.15,z-.021,.414,.15,z)
  if j in (0,3):
   for u in [-.27,0,.27]:
    box('KNAGGLIG','wood',u-.115,-.15,z,u+.115,.16,z+.017)
    for sg in [-1,1]:
     v=.148*sg+.005
     for h in [.023,.093]:box('KNAGGLIG','wood',u-.115,v-.006,z+h,u+.115,v+.006,z+h+.056)
     box('KNAGGLIG','wood',u+sg*.105-.009,-.144,z,u+sg*.105+.009,.149,z+.15)
  if j in (1,2):
   for k in range(8):
    u=-.352+.101*k
    box('365 posuda','glass',u-.039,-.085,z,u+.039,.085,z+.174,.013)
    box('K Plus' if k%2 else 'Rise Smile','Zrno' if k%2 else 'Zob',u-.035,-.08,z+.005,u+.035,.08,z+.135+.018*sin(k+i),.012)
    box('365 poklopac','Slonovaca',u-.04,-.085,z+.161,u+.04,.085,z+.18,.007)
    box('365 preklop','Kvarc',u-.027,.013,z+.18,u+.027,.073,z+.184)
shelf(1,5.096,1.56,0)
shelf(2,7.372,1.267,-pi/2)
# second shelf approaches door, check door in plan
group('Liebherr CFe 2500',0,9.174,1.774,pi/2)
box('Podnožje','Grafit',-.781,-.324,.008,.781,.319,.065,.016)
box('Kućište','Bijeli lim',-.834,-.345,.055,.834,.35,.746,.018)
box('Brtva','Grafit',-.819,-.332,.742,.819,.34,.756,.006)
box('Poklopac','Bijeli lim',-.835,-.355,.753,.835,.355,.82,.018)
for u in [-.68,.68]:box('Pant','Bijeli lim',u-.053,-.369,.628,u+.053,-.336,.791,.011)
for u in [-.118,.118]:box('Držač','Bijeli lim',u-.018,.335,.768,u+.018,.403,.808,.01)
box('Ručka','Bijeli lim',-.133,.389,.766,.133,.419,.809,.013)
box('Zaslon','Displej',-.717,.35,.601,-.529,.357,.668,.005)
for u in [-.678,-.635,-.595]:box('Tipka','Celik',u,.357,.633,u+.021,.358,.64)
for j in range(8):box('Ventilacija','Rub',.483,.349,.124+.012*j,.762,.351,.129+.012*j)
font=b.data.curves.new('Oznaka','FONT');font.body='LIEBHERR';font.size=.027;font.align_x='CENTER';font.extrude=.0007
font.materials.append(b.data.materials['Grafit']);o=b.data.objects.new('Oznaka Liebherr',font);col.objects.link(o);o.matrix_world=tr@Matrix.Translation((0,.352,.657))@Matrix.Rotation(pi,4,'Z')@Matrix.Rotation(pi/2,4,'X')
o['part']='Oznaka';o['R02']=col.name;o['level']=0
dg=b.context.evaluated_depsgraph_get();mesh=b.data.meshes.new_from_object(o.evaluated_get(dg));tag=b.data.objects.new('Znak',mesh);col.objects.link(tag);tag.matrix_world=o.matrix_world.copy();tag['part']='Znak';tag['level']=0;tag['R02']=col.name;b.data.objects.remove(o,do_unlink=True)
group('AXSTAD • BAGGANÄS')
for a,heights in [(4.518,[.6,0,.6,.6]),(7.154,[.8,1.2,.4])]:
 z=.103
 for H in heights:
  if not H:z+=.60;continue
  box('Fronta','AXSTAD',.856,a,z,.87,a+.597,z+H-.003,.0015)
  for v in [a,a+.531]:box('Okvir','AXSTAD',.868,v,z,.878,v+.066,z+H-.003,.002)
  for h in [z,z+H-.069]:box('Okvir','AXSTAD',.868,a+.065,h,.878,a+.532,h+.066,.002)
  h=z+(.034 if z>1 else H-.037)
  rod('BAGGANÄS','Bronca',(.904,a+.131,h),(.904,a+.466,h),.0045)
  for v in [a+.1385,a+.4585]:rod('Nosač','Bronca',(.877,v,h),(.904,v,h),.005)
  z+=H
group('Vintage Heritage')
# patterned glazed porcelain, cut against tall units and wall cabinets
for j in range(3):
 for i in range(9):
  y=5.117+i*.25;z=.904+j*.25
  box('Pločica','Glazura',.319,y,z,.328,min(y+.248,7.151),min(z+.248,1.499))
  if i==8:continue
  y+=.124;z+=.124
  for k in range(8):
   a=k*pi/4;u=y+.074*cos(a);v=z+.074*sin(a)
   if v>1.474:continue
   ob=ball('Latica',['Modra','AXSTAD','Glina','Modra'][(i+j+k%2)%4],.3285,u,v,.001,.038,.015)
   ob.matrix_world=ob.matrix_world@Matrix.Rotation(a,4,'X')
  if j<2:rod('Rozeta','Glina' if i%2 else 'Modra',(.328,y,z),(.33,y,z),.026)
exec(Path('tekstil.py').read_text(encoding='utf-8-sig'))



