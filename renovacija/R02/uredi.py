from pathlib import Path
src=Path('oprema.py').read_text(encoding="utf-8-sig")
exec(src[:src.index("mat('Kadulja'")]+src[src.index('def group('):src.index('# Windows')].replace('(x,y,0))@','(x,y,level*2.75))@'))
src=Path('kuhinja.py').read_text(encoding='utf-8-sig')
exec(src[src.index('def chair('):src.index('for j in range(3):\n chair')].replace('group(n,0,x,y,a)','group(n,int(y>0),x,y,a);tr.translation.z-=.024 if y<0 else 0'))
for n,c in [('More','405f65'),('Magla','96adb0'),('Papir','faf4e7'),('Med','d59853'),('Pijesak','e4cbae'),('Ruzmarin','44513a')]:mat(n,c,.79,0,True)
p=mat('Svila','fff2d6').node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(1,.76,.49,1);p.inputs['Emission Strength'].default_value=3
def art(l,x,y,z,w,h,a=0,i=0):
 group('Galerija '+str(l),l,x,y,a)
 box('Okvir','walnut',-w/2,-.038,-h/2,w/2,-.002,h/2,.003).location.z+=z
 box('Platno','Papir',-.48*w,-.04,-.48*h,.48*w,-.037,.48*h,.001).location.z+=z
 colors=[('Med','Pijesak','Glina','More'),('Glina','Lan','Kadulja','Ruzmarin'),('Papir','Magla','More','Bronca'),('Med','Glina','Lan','Maslina')][i%4]
 def disc(u,v,r,m,d):rod('Krug',m,(u*w,-d,z+v*h),(u*w,-d-.001,z+v*h),r*min(w,h),k=72)
 if i%4==2:box('Nebo','Pijesak',-.427*w,-.041,-.42*h,.427*w,-.04,.42*h,0).location.z+=z
 disc(.17*(-1)**i,.204,.144,colors[0],.042)
 for j in range(3):
  bm=bmesh.new();d=-.044-j*.002
  pts=[(-.425,-.42),(.425,-.42)]+[(u,.04-.147*j+.104*sin(u*6+i*2+j*3)+.038*sin(u*9+j)) for u in [.425-.85*k/56 for k in range(57)]]
  bm.faces.new([bm.verts.new((u*w,d,z+v*h)) for u,v in pts]);bmesh.ops.triangulate(bm,faces=list(bm.faces));obj('Obzor',colors[j+1],bm,(0,0,0))
 for j in range(3):
  u=.145*(-1)**(i+1)+j*.043
  line('Trska','Grafit',[(u*w,-.052,z-.27*h),((u+.046)*w,-.052,z+.19*h-j*.054)],.0024)
  ball('Klas','Grafit',(u+.046)*w,-.052,z+.19*h-j*.054,.008,.003,.037)
def lamp(l,x,y,z=2.41,r=.125):
 group('Visilice '+str(l),l,x,y)
 disk('Rozeta','Bronca',0,0,2.553,2.60,.07)
 disk('Ovjes','Grafit',0,0,z,2.565,.004)
 disk('Grlo','Bronca',0,0,z,z+r+.043,.026)
 ball('Kugla','Svila',0,0,z,r,r,r*.91)
def table(x,y,z):
 disk('Stopa','walnut',x,y,z,z+.034,.096)
 disk('Vrat','Bronca',x,y,z+.03,z+.254,.013)
 ball('Opal','Svila',x,y,z+.233,.115,.115,.087)
 disk('Klobuk','Kadulja',x,y,z+.239,z+.31,.145,.063)
def plant(x,y,z,t=1):
 disk('Vaza','Glina',x,y,z,z+.22*t,.08*t,.121*t);ring('Obod','Glina',x,y,z+.22*t,.117*t,.009*t)
 disk('Supstrat','darkwood',x,y,z+.21*t,z+.222*t,.11*t)
 for i in range(15):
  a=i*2.4;r=(.06+i*.013)*t;h=z+t*(.74-i*.028+random.random()*.09)
  u=x+r*cos(a);v=y+r*sin(a)
  rod('Stabljika','List',(x,y,z+t*.21),(u,v,h),.003*t)
  o=ball('List',['List','Maslina','Ruzmarin'][i%3],u,v,h,.104*t,.042*t,.009*t,a);o.matrix_world=o.matrix_world@Matrix.Rotation(-.94+i*.073,4,'Y')
def books(x,y,z):
 for j,c in enumerate(['More','Papir','Glina']):
  box('Monografija',c,x-.094,y-.124,z+j*.032,x+.094,y+.124,z+.03+j*.032,.004,j*.093)
def run(x,y,Y,m='Slonovaca',depth=.59,H=2.54,N=4):
 box('Ormar','wood',x+.034,y,.078,x+depth,Y,H,.008);box('Sokl','walnut',x+.07,y+.024,0,x+depth,Y-.024,.08)
 for i in range(N):
  a=y+(Y-y)*i/N;b1=a+(Y-y)/N
  box('Fronta',m,x,a+.002,.082,x+.034,b1-.002,H-.003,.004)
  u=a+.042 if i%2 else b1-.042
  box('Profil','Bronca',x-.025,u-.009,.87,x+.002,u+.009,1.31 if H>1.31 else H-.04,.006)
def rug(x,y,X,Y):
 box('Tepih','Rub',x,y,.002,X,Y,.014,.006);box('Tepih','Lan',x+.022,y+.022,.014,X-.022,Y-.022,.018)
 for i in range(5):
  for u in (x+.064+i*.021,X-.064-i*.021):box('Potka','Boucle',u,y+.055,.018,u+.009,Y-.055,.019,0)
def seat(x,y,X,Y):
 box('Postolje','walnut',x+.04,y+.04,0,X-.04,Y-.04,.34,.02);box('Klupa','wood',x,y,.32,X,Y,.374,.013);box('Sjedište','Lan',x,y,.375,X,Y,.475,.049)
group('Ulaz')
run(9.05,3.09,6.052,'Kadulja',N=6);run(9.05,6.184,7.75,'Kadulja',N=3)
seat(7.218,4.32,7.65,5.99)
for i in range(29):box('Letvica','wood',7.211,4.32+i*.032,.474,7.242,4.342+i*.032,2.29)
for i in range(4):rod('Kuka','Bronca',(7.23,4.43+i*.212,1.58),(7.32,4.43+i*.212,1.616),.017)
box('Ogledalo','mirror',7.215,5.28,.49,7.25,5.99,2.29);plant(7.448,5.808,.475,.92)
disk('Tabure','walnut',7.618,6.75,0,.13,.224);disk('Tabure','Glina',7.618,6.75,.116,.421,.267);ring('Pasica','Lan',7.618,6.75,.398,.265,.004)
art(0,7.21,6.91,1.49,.78,1.06,pi/2,1)
art(0,.302,2.575,1.58,1.64,.94,pi/2)
art(0,6.924,6.2,1.53,.91,1.29,-pi/2,2)
for y in [5.66,6.608]:lamp(0,2.27,y,1.786,.152)
for i in range(5):lamp(0,4.27+i*.361,6.17+.083*(-1)**i,1.712+.14*cos(i*2),.129)
for x,y in [(8.32,3.74),(8.32,5.21),(8.32,6.98),(8.26,1.63),(5.16,2.23),(2.4,2.39),(3.45,3.54)]:lamp(0,x,y)
group('Čitanje');disk('Baza','walnut',.61,.791,.001,.038,.187);disk('Stalak','Bronca',.61,.791,.036,1.506,.014);disk('Laneni abažur','Svila',.61,.791,1.22,1.53,.22,.151)
group('Praonica')
run(9.05,1.57,2.93,'Slonovaca',N=3)
run(7.223,-1.81,-.01,'Kadulja',H=.854,N=4) if False else None
box('Radna ploča','Kvarc',7.213,.307,.86,9.035,.924,.91,.01)
for j in range(4):
 x=7.224+j*.449;box('Fronta','Kadulja',x,.307,.07,x+.444,.91,.855,.005);rod('Ručka','Bronca',(x+.22,.906,.79),(x+.22,.945,.79),.016)
box('Sokl','wood',7.245,.32,0,9,.85,.08)
for j in range(2):
 z=j*.859
 box('Sušilica' if j else 'Perilica','Slonovaca',9.054,.94,z+.009,9.637,1.548,z+.858,.014)
 for x,r,m in [(9.04,.225,'Celik'),(9.023,.21,'Grafit'),(9.012,.161,'Displej')]:rod('Bubanj',m,(x,1.244,z+.389),(x+.019,1.244,z+.389),r,k=56)
 box('Zaslon','Displej',9.042,1.022,z+.713,9.06,1.22,z+.8);rod('Regulator','Celik',(9.025,1.315,z+.76),(9.061,1.315,z+.76),.044)
plant(7.512,.57,.91,.83)
group('Smočnica')
for j in range(4):
 z=.107+j*.309
 box('Polica','wood',5.81,1.56,z,6.901,1.913,z+.029)
 for i in range(5):
  x=5.927+.192*i;h=z+.14+.04*((i+j)%3);disk('Posuda','Kvarc',x,1.796,z+.03,h,.073);disk('Poklopac','walnut',x,1.796,h,h+.02,.076)
for x in [5.838,6.884]:box('Bok','wood',x-.018,1.56,0,x+.018,1.91,1.153)

exec(Path('kat.py').read_text(encoding='utf-8-sig'))
