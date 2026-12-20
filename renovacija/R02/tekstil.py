src=Path('kat.py').read_text(encoding="utf-8-sig");exec(src[:src.index('def bed(')])
def bed(x,y,a,double):
 group('MID.YOU 0298015903' if double else 'MID.YOU 0298025701',1,x,y,a)
 W,D,H,base=(1.91,2.17,1.06,.12) if double else (1,2.1,.92,.015)
 w=W/2;m=.9 if double else .45;z=.54 if double else .531
 for u in [-w+.067,w-.067]:
  for v in [-D+.074,-.1]:disk('Noga','Grafit',u,v,0,base+.003,.023,.032)
 box('Sanduk','Boucle pijesak',-w,-D,base,w,-.067,.34,.031)
 box('Uzglavlje','Boucle pijesak',-w,-.123 if double else -.09,base,w,-.005,H,.036)
 for j in range(2 if double else 1):
  u=-w+.011+j*(W-.022)/(2 if double else 1)
  box('Šav','Boucle pijesak',u,-.15 if double else -.096,.343,u+(W-.022)/(2 if double else 1)-.003,-.039,H-.014,.027)
 box('VATNESTRÖM','Percale',-m,-D+.015,z-.26,m,-D+2.015,z,.038)
 for sign in [-1,1]:
  rod('Pasica','Lan',(sign*m,-D+.045,z-.046),(sign*m,-D+1.952,z-.046),.003)
 for u in ([-.393,.393] if double else [0]):
  pillow(u,-.389,z+.168,.613,.473,.187,'Percale',.07+u*.16,.49+u*.32)
  for j in range(2):
   pillow(u+.018,-.376,z+.166,.619,.478,.026,'Percale',.07+u*.16,.49+u*.32)
   break
 def layer(kind):
  half=([1,1,1.15] if double else [.746,.745,.749])[kind]
  def shape(u,v):
   raw=(2*u-1)*half;offset=abs(raw)-m+.047
   t=max(0,offset);ex=1-math.exp(-t*15)
   X=(1 if raw>=0 else -1)*(abs(raw)-t+.087*ex)
   Y=[-2.067,-.855,-1.936][kind]+v*[1.538,.326,.607][kind]-.038*sin(4*raw+.4)*(.35+v)-.021*cos(5*raw+v*2)+(.048*raw if kind==2 else 0)
   if double:Y-=.064
   fold=.009*sin(18*raw+Y*6+sin(Y*7))+.008*cos(25*Y+raw*8)+.004*sin(47*raw+16*Y)
   A=sin(33*raw-7*Y+sin(Y*8)*1.8);B=sin(15*Y+raw*3)
   pleat=.019*math.exp(-13*A*A)*(.4+.55*B)+.007*sin(64*raw+Y*12)*v**4
   Z=z+.076+.82*fold+.74*pleat+.011*cos(6*raw+5*Y)-t+.037*ex
   if kind==0:Z-=.058*(abs(2*v-1)**11+abs(2*u-1)**20)
   if kind==1:Z+=.012+.058*sin(pi*v)**.47+.009*cos(30*raw)
   if kind==2:Z+=.037+.007*sin(Y*31+raw*2)+.0023*cos(Y*340)-.024*ex
   X+=ex*(.025*sin(22*Y)+.009*cos(47*Y)+.009*kind)
   return X,Y,Z
  ob=cloth(['ÄNGSLILJA','Preklop','INDIRA'][kind],'Percale' if kind!=2 else 'Indira',128,[113,33,83][kind],shape)
  md=ob.modifiers.new('Debljina','SOLIDIFY');md.thickness=[.027,.023,.012][kind]
  if kind==2:
   for v in [.021,.046,.967]:
    pts=[Vector(shape(i/57,v))+Vector((0,0,.002)) for i in range(58)]
    line('Vez','Lan',pts,.0019)
 for j in range(3):layer(j)
bed(.307,6.12,pi/2,True);bed(4.649,7.752,0,False);bed(7.757,7.456,0,False)
# Acacia frames 
for side in [-1,1]:
 for j in range(2):
  group('NÄMMARÖ 59607474',0,1.955+1.226*side,-1.5+(j-.5)*.949,side*pi/2)
  tr.translation.z-=.024
  for i in [-1,1]:
   for k in [-1,1]:box('Noga','walnut',i*.369-.028,k*.353-.028,.002,i*.369+.028,k*.353+.028,.267,.005)
   box('Vez','walnut',-.401,i*.364-.024,.197,.401,i*.364+.024,.269,.006)
   box('Vez','walnut',i*.373-.02,-.331,.195,i*.373+.02,.331,.267)
   rod('Naslon','walnut',(i*.357,-.309,.212),(i*.357,-.493,.783),.022)
  for k in range(11):box('Letvica','walnut',-.404,-.403+k*.074,.267,.404,-.338+k*.074,.299,.004)
  for k in range(5):box('Naslon','walnut',-.405,-.376-.023*k,.378+.083*k,.405,-.342-.023*k,.451+.083*k,.005,0,.29)
  box('FRÖSÖN','Froeson',-.402,-.393,.302,.402,.411,.434,.049)
  pillow(0,-.294,.628,.793,.49,.204,'Froeson',0,1.277)
  for h in [.331,.409]:rod('Šav','Lan',(-.356,.41,h),(.356,.41,h),.0025)
group('NÄMMARÖ 60594932',0,1.955,-1.5);tr.translation.z-=.024
for i in [-1,1]:
 for k in [-1,1]:box('Noga','walnut',i*.369-.028,k*.353-.028,0,i*.369+.028,k*.353+.028,.267,.004)
 box('Vez','walnut',-.401,i*.364-.024,.196,.401,i*.364+.024,.268)
 box('Vez','walnut',i*.369-.023,-.34,.192,i*.369+.023,.34,.268)
for k in range(11):box('Letvica','walnut',-.405,-.402+k*.074,.268,.405,-.339+k*.074,.30,.005)
group('Jasmin • Elho • Sevilla',1)
for y in [.91,1.721]:
 box('Elho','Elho',9.179,y-.383,.001,9.553,y+.383,.326,.024)
 box('Rub posude','Elho',9.17,y-.39,.299,9.56,y+.39,.34,.011)
 box('Substral','darkwood',9.192,y-.369,.339,9.539,y+.369,.342,.01)
for j in range(3):
 y=.411+.6*j
 for u in [y+.017,y+.58]:box('Sevilla','wood',9.565,u-.016,0,9.608,u+.016,1.80)
 for h in [.015,1.771]:box('Sevilla','wood',9.565,y,h,9.607,y+.6,h+.029)
 for sg in [-1,1]:
  for k in range(-4,15):
   a=max(.019,.026-.144*k);c=min(.58,1.774-.144*k)
   if a>=c:continue
   rod('Rešetka','wood',(9.585+.008*sg,y+.3+sg*(a-.3),a+.144*k),(9.585+.008*sg,y+.3+sg*(c-.3),c+.144*k),.008,k=6)
# combine foliage per material
leaves={m:([],[]) for m in ['Tamni list','Svjezi list','List','Glazura']}
def leaf(center,d,e,m):
 v,f=leaves[m];i=len(v);p=Vector(center)
 v.extend([p-d,p+e,p+d,p-e,p+Vector((-.006,0,.007))])
 for k in range(4):f.append((i+k,i+(k+1)%4,i+4))
random.seed(77)
for j in range(4):
 for k in range(5):
  path=[]
  for h in range(15):
   u=h/14;v=.712+j*.404+.107*sin(10*u+j+k)+.113*(k-2)*u
   path.append(Vector((9.37+.145*u+.019*cos(16*u+k),v,.34+(1.417+.088*sin(k+j))*u)))
  line('Trs','Ruzmarin',path,.004)
  for h in range(86):
   p=path[h//7].lerp(path[h//7+1],(h%7)/7)
   a=random.random()*6.28;p+=Vector((random.uniform(-.135,.038),.112*cos(a),.106*sin(a)))
   leaf(p,Vector((random.uniform(-.03,.026),.062*cos(a),.061*sin(a))),Vector((-.012,-.025*sin(a),.025*cos(a))),random.choice(['Tamni list','Svjezi list','List']))
   if h%10==1:
    p.x-=.16
    for i in range(5):
     th=i*1.257;d=Vector((.001,.014*cos(th),.014*sin(th)));leaf(p+d,d,Vector((-.002,-.005*sin(th),.005*cos(th))),'Glazura')
for n,(v,f) in leaves.items():surface('Jasmin',n,v,f,False)
b.context.view_layer.update()
exec(Path('vizM.py').read_text(encoding='utf-8-sig'))

