group('R02 • Kuhinja')
box('Sokl','Grafit',.31,4.52,.005,.822,7.74,.109)
box('Korpus','Brtva',.31,4.52,.106,.855,7.75,.868)
box('Pult','Kvarc',.304,5.115,.863,.90,7.164,.902,.006)
box('Obloga','Kvarc',.302,5.111,.90,.319,7.16,1.52)
for side,a in enumerate((4.518,7.154)):
 box('Ormar','wood',.307,a,.102,.858,a+.596,2.52)
 for z,Z in ([(.114,.663),(1.283,1.94),(1.947,2.519)] if side==0 else [(.114,.798),(.805,2.017),(2.024,2.519)]):
  box('Fronta','wood',.856,a+.002,z,.886,a+.593,Z,.004)
  rod('Ručka','Bronca',(.909,a+.101,z+.055),(.909,a+.495,z+.055),.007)
  for t in (a+.115,a+.48):rod('Nosač','Bronca',(.886,t,z+.055),(.91,t,z+.055),.007)
box('Pećnica','Indukcija',.854,4.522,.671,.889,5.108,1.276,.009)
box('Staklo pećnice','Displej',.889,4.573,.741,.895,5.057,1.106,.004)
for a in [4.625,5.005]:rod('Regulator','Celik',(.887,a,1.213),(.916,a,1.213),.026)
rod('Ručka','Celik',(.94,4.574,1.14),(.94,5.056,1.14),.013)
for a in (4.60,5.03):rod('Ručka','Celik',(.881,a,1.14),(.94,a,1.14),.012)
for i in range(3):
 y=5.117+i*.678
 for z,Z in ((.119,.396),(.415,.69),(.709,.854)):
  box('Ladica','Kadulja',.852,y,z,.887,y+.672,Z,.004)
 for j in range(2):
  u=y+j*.339;box('Viseći','Slonovaca',.32,u,1.50,.637,u+.335,2.52,.004)
box('Napa','Grafit',.32,5.82,1.481,.644,6.45,1.50)
box('Indukcija','Indukcija',.36,5.79,.902,.865,6.542,.909,.003)
for u,v,r in [(.48,5.938,.097),(.718,5.928,.109),(.48,6.385,.106),(.72,6.4,.09),(.60,6.17,.102)]:
 ring('Polje','Celik',u,v,.909,r,.0008)
for i in range(5):box('Dodir','Slonovaca',.834,6.092+i*.031,.909,.841,6.109+i*.031,.910,.0004)
for y,Y in [(5.15,5.818),(6.46,7.12)]:
 box('Profil','Celik',.543,y,1.485,.574,Y,1.5)
 box('Traka','opal',.547,y,1.482,.570,Y,1.486,.001)
group('R02 • Otok')
box('Sokl','Grafit',1.913,5.308,.004,2.41,6.93,.105)
box('Otok','wood',1.885,5.259,.103,2.451,6.982,.876)
for i in range(3):
 a=5.264+i*.572
 for z,Z in ([(.11,.86)] if i==1 else [(.11,.452),(.473,.86)]):
  box('Fronta','Kadulja',1.85,a,z,1.89,a+.566,Z,.005)
for i in range(56):
 y=5.276+i*.0305
 box('Letvica','wood',2.45,y,.108,2.466,y+.021,.87,.004)
for y in [5.247,6.97]:box('Bok','wood',1.841,y,.009,2.46,y+.027,.88)
# Flush cut-out and recessed stainless steel basin
for x,y,X,Y in [(1.831,5.247,2.731,5.923),(1.831,6.397,2.731,6.997),(1.831,5.923,1.911,6.397),(2.36,5.923,2.731,6.397)]:
 box('Ploha','Kvarc',x,y,.876,X,Y,.91,.0012)
# Recess the carcass under the basin.
for o in col.objects:
 if o['part']=='Otok':
  for v in o.data.vertices:
   if v.co.z>0:v.co.z-=.21
box('Dno sudopera','Celik',1.91,5.922,.694,2.363,6.398,.71,.006)
for x in [1.911,2.348]:box('Sudoper','Celik',x,5.923,.70,x+.012,6.397,.911)
for y in [5.923,6.385]:box('Sudoper','Celik',1.923,y,.70,2.348,y+.012,.911)
disk('Odvod','Brtva',2.218,6.16,.71,.713,.043);disk('Odvod','Celik',2.218,6.16,.713,.715,.036)
disk('Mješalica','Bronca',2.413,6.16,.91,1.082,.025)
line('Slavina','Bronca',[(2.413,6.16,1.08)]+[(2.304+.109*cos(i*pi/18),6.16,1.154+.109*sin(i*pi/18)) for i in range(19)]+[(2.195,6.16,1.102)],.013)
rod('Poluga','Bronca',(2.41,6.16,1.024),(2.41,6.09,1.024),.014)
rod('Poluga','Bronca',(2.41,6.09,1.024),(2.39,6.09,1.118),.006)
# Dining table, racetrack outline and twin fluted pedestals.
group('R02 • Blagovaonica',0,4.998,6.177)
def oval(n,m,x,y,z,h,w,d):
 bm=bmesh.new();pts=[(x+(w-d)*side/2+d*cos(t)/2,y+d*sin(t)/2) for side in [1,-1] for t in [(i/40-.5)*pi+(0 if side==1 else pi) for i in range(41)]]
 v=[[bm.verts.new((u,q,k)) for u,q in pts] for k in [z,z+h]]
 bm.faces.new(v[0][::-1]);bm.faces.new(v[1])
 for i in range(len(pts)):bm.faces.new([v[0][i-1],v[0][i],v[1][i],v[1][i-1]])
 obj(n,m,bm,(0,0,0),rad=.012)
oval('Stol','wood',0,0,.718,.044,2.2,1)
for x in [-.54,.54]:
 disk('Baza','walnut',x,0,.008,.72,.167,.147)
 for j in range(32):
  a=j*pi/16
  rod('Rebro','wood',(x+.165*cos(a),.165*sin(a),.02),(x+.145*cos(a),.145*sin(a),.72),.012,k=10)
def chair(n,x,y,a,bar=False):
 group(n,0,x,y,a)
 h=.664 if bar else .458;w=.18 if bar else .201
 for i in [-1,1]:
  for j in [-1,1]:
   rod('Noga','walnut',(i*w,j*w,.007),(i*w*.77,j*w*.76,h-.041),.014,.024)
 box('Sjedalo','Boucle',-w-.018,-w-.02,h-.077,w+.018,w+.02,h,.036)
 box('Podnica','walnut',-w,-w,h-.105,w,w,h-.076,.012)
 if bar:ring('Oslonac','Bronca',0,0,.231,.230,.011)
 for i in [-1,1]:rod('Nosač','walnut',(i*w*.86,-w*.83,h-.091),(i*w*.92,-w+.036,h+.204),.013)
 bm=bmesh.new();rows=[]
 for j in range(25):
  u=(j-12)/12
  rows.append([bm.verts.new((u*(w+.014),-w+.069*u*u+dy,h+dz)) for dy,dz in [(-.033,.108),(.006,.108),(.006,.236 if bar else .304),(-.033,.236 if bar else .304)]])
 for j in range(1,len(rows)):
  a,c=rows[j-1],rows[j]
  for k in range(4):bm.faces.new([a[k-1],a[k],c[k],c[k-1]])
 bm.faces.new(rows[0][::-1]);bm.faces.new(rows[-1])
 obj('Naslon','Kadulja' if bar else 'walnut',bm,(0,0,0),rad=.011)
for j in range(3):
 chair('R02 • Bar '+str(j+1),2.785,5.59+j*.53,pi/2,True)
 for k in [-1,1]:chair('R02 • Stolac '+str(j*2+(k+3)//2),4.35+j*.645,6.177+k*.591,pi if k>0 else 0)

