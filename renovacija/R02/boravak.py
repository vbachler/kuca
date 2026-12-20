group('R02 • Garnitura')
# Two connected runs, deep cushions and welt piping
def seat(n,m,x,y,X,Y,z=.242,Z=.453):
 box(n,m,x,y,z,X,Y,Z,.079)
 for h in [z+.036,Z-.036]:
  r=.06;pts=[]
  for u,v,a in [(X-r,Y-r,0),(x+r,Y-r,pi/2),(x+r,y+r,pi),(X-r,y+r,1.5*pi)]:
   pts.extend([(u+(r-.009)*cos(a+j*pi/10),v+(r-.009)*sin(a+j*pi/10),h) for j in range(6)])
  line('PasPul','Rub',pts+[pts[0]],.0021)
for x,y,X,Y in [(.318,1.19,1.10,4.059),(1.095,3.28,2.44,4.059)]:
 box('Postolje','walnut',x+.046,y+.037,.026,X-.042,Y-.041,.108,.02)
 box('Baza','Lan',x,y,.095,X,Y,.254,.052)
box('Leđa','Lan',.315,1.196,.2,.47,4.058,.798,.061)
box('Leđa','Lan',.414,3.908,.2,2.44,4.058,.798,.061)
box('Rukonaslon','Lan',.348,1.19,.179,1.1,1.365,.633,.067)
box('Rukonaslon','Lan',2.271,3.28,.179,2.443,4.044,.633,.068)
for i in range(3):
 y=1.365+i*.639
 seat('Sjedište','Lan',.464,y,1.106,y+.635)
 box('Jastuk','Lan',.429,y,.42,.604,y+.636,.87,.079).rotation_euler.y=-.14
seat('Kut','Lan',.47,3.282,1.103,3.91)
box('Jastuk','Lan',.435,3.28,.42,.584,3.89,.874,.07)
for j in range(3):
 x=.594+j*.557
 if j>0:seat('Povrat','Lan',x-.04,3.28,x+.514,3.91)
 box('Jastuk','Lan',x,3.748,.42,x+.553,3.92,.874,.081,0,-.17)
for x,y,m,a in [(.698,1.625,'Maslina',-.27),(.702,3.45,'Glina',.22),(1.991,3.644,'Boucle',1.33)]:
 o=box('Ukrasni jastuk',m,x-.10,y-.213,.433,x+.10,y+.213,.851,.096,a)
 o.rotation_euler.y=-.33;o.rotation_euler.x=.16
group('R02 • Klub stolići')
for x,y,r,h,m in [(1.638,2.46,.396,.411,'wood'),(1.663,1.847,.248,.497,'Kvarc')]:
 disk('Postolje','walnut',x,y,.006,h-.031,r*.55,r*.335)
 disk('Klub','Grafit',x,y,h-.051,h-.03,r*.80)
 disk('Ploha',m,x,y,h-.031,h,r)
group('R02 • Fotelja',0,2.196,1.13,-.627)
disk('Baza','Grafit',0,0,.012,.06,.232)
disk('Noga','Grafit',0,0,.06,.194,.074)
box('Školjka','Maslina',-.365,-.38,.167,.365,.346,.362,.09)
box('Sjedalo','Maslina',-.298,-.278,.332,.298,.352,.455,.058)
box('Leđni jastuk','Maslina',-.31,-.396,.335,.31,-.22,.866,.086,0,.145)
for side in [-1,1]:
 x=side*.311
 box('Rukonaslon','Maslina',x-.061,-.349,.239,x+.061,.298,.633,.06,side*.025,-.116)
group('R02 • Tabure',0,2.532,1.654,-.627)
box('Baza','walnut',-.244,-.137,.026,.244,.137,.207,.052)
box('Tabure','Maslina',-.304,-.18,.153,.304,.18,.425,.106)
group('R02 • TV')
box('Komoda','wood',4.055,1.27,.184,4.392,3.004,.495,.009)
for i in range(3):
 y=1.279+i*.574;box('Fronta','wood',4.038,y,.195,4.056,y+.567,.474,.004)
box('Nosač','Grafit',4.282,1.717,.96,4.405,2.497,1.29)
box('Televizor','Brtva',4.24,1.356,.722,4.284,2.914,1.603,.008)
box('Zaslon','Displej',4.236,1.369,.736,4.24,2.901,1.594,.002)
# Hand-thrown vase and cut stems
group('R02 • Keramika')
x,y=4.96,6.17
disk('Vaza','Glina',x,y,.763,.923,.057,.086)
disk('Vaza','Glina',x,y,.923,.99,.086,.036)
disk('Grlo','Glina',x,y,.99,1.032,.036)
disk('Otvor','Brtva',x,y,1.031,1.033,.031)
for i in range(6):
 a=i*2.39;r=random.uniform(.07,.22)
 tip=Vector((x+r*cos(a),y+r*sin(a),1.25+random.random()*.17))
 start=Vector((x,y,1.018))
 rod('Stabljika','List',start,tip,.002)
 for j in range(6):
  p=start.lerp(tip,.27+.14*j)
  u=a+(-1)**j*.92
  o=ball('List','List',p.x+.032*cos(u),p.y+.032*sin(u),p.z,.046,.017,.005,u);o.rotation_euler.y=random.uniform(-.57,.22);o.rotation_euler.x=random.uniform(-.71,.72)
