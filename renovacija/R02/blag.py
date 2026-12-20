group('Blagovaonica • BERGSHULT')
def pottery(x,y,z,profile,m='Glazura'):
 v=[];f=[];K=48
 for j,(r,h) in enumerate(profile):
  for i in range(K):
   a=i*pi*2/K;v.append((x+r*cos(a),y+r*sin(a),z+h))
   if j:
    k=(j-1)*K;u=k+i;w=k+(i+1)%K
    f.append((u,w,w+K,u+K))
 surface('Keramika',m,v,f)
for h in [1.357,1.774]:
 box('BERGSHULT','Slonovaca',5.387,4.372,h-.025,6.587,4.572,h,.004)
 for x in [5.492,5.987,6.482]:
  box('TOMTHULT','Slonovaca',x-.013,4.372,h-.241,x+.013,4.391,h-.025)
  box('Potpora','Slonovaca',x-.013,4.391,h-.038,x+.013,4.55,h-.025)
  rod('Spoj','Slonovaca',(x,4.386,h-.164),(x,4.49,h-.031),.005)
  for t in [.086,.215]:rod('Vijak','Celik',(x,4.391,h-t),(x,4.393,h-t),.004)
for x,z,n in [(5.575,1.357,4),(6.341,1.774,2)]:
 for j in range(n):
  pottery(x,4.467,z+.018*j,[(0,0),(.036,0),(.038,.006),(.055,.014),(.074,.042),(.08,.069),(.079,.071),(.076,.07),(.071,.044),(.052,.019),(.031,.01),(0,.009)])
for i in range(4):
 x=5.948+i*.146
 pottery(x,4.474,1.357,[(0,0),(.031,0),(.033,.007),(.042,.068),(.04,.071),(.038,.067),(.03,.009),(0,.008)])
 line('Uho','Glazura',[(x+.036+.027*sin(j*pi/14),4.474,1.396+.021*cos(j*pi/14)) for j in range(15)],.0046)
pottery(5.647,4.47,1.774,[(0,0),(.049,0),(.064,.021),(.067,.098),(.051,.149),(.024,.167),(.023,.2),(.019,.2),(.019,.162),(.047,.14),(.053,.01),(0,.008)],'StakloP')
for i in range(3):
 x=5.64+.132*(i-1);z=2.239+.033*i
 rod('Maslina','Tinta',(5.647,4.47,1.94),(x,4.488,z),.002)
 for j in range(8):
  t=.18+j*.111;u=5.647+t*(x-5.647);h=1.94+t*(z-1.94)
  o=ball('List masline','ListP' if j%2 else 'Kadulja',u+(-1)**j*.024,4.476,h,.034,.008,.003)
  o.matrix_world=o.matrix_world@Matrix.Rotation(-.61*(-1)**j,4,'Y')
# Herbarium prints, built as relief to avoid one-sided rendering
group('RÖDALM • Herbarium')
for j,x in enumerate([4.659,5.033]):
 z=1.681
 box('Okvir','wood',x-.16,4.371,z-.21,x+.16,4.401,z+.21)
 box('Paspartu','Papir',x-.152,4.40,z-.202,x+.152,4.404,z+.202)
 box('Grafika','KamenP' if not j else 'Pijesak',x-.098,4.404,z-.145,x+.098,4.406,z+.145)
 rod('Sunce','Glina' if not j else 'Papir',(x-.036,4.406,z+.081),(x-.036,4.407,z+.081),.042,k=52)
 line('Grančica','Tinta',[(x-.042,4.408,z-.115),(x+.01,4.408,z-.03),(x+.041,4.408,z+.111)],.0014)
 for i in range(9):
  u=.01+.004*i if i>=3 else -.036+.014*i
  o=ball('Maslina','Tinta' if not j else 'Ruzmarin',x+u+(-1)**i*.017,4.408,z-.083+i*.022,.028,.001,.006)
  o.matrix_world=o.matrix_world@Matrix.Rotation(-.737*(-1)**i,4,'Y')
# Warm practicals
group('Rasvjeta • Maslinik 02')
for i,(x,y,z,w,g) in enumerate(lights):
 data=b.data.lights.new('M02 '+str(i+1).zfill(2)+' '+g,'POINT')
 data.color=(1,.76,.53);data.energy=w;data.shadow_soft_size=.073
 o=b.data.objects.new(data.name,data);col.objects.link(o);o.location=(x,y,z)
p=b.data.materials['Svila'].node_tree.nodes['Principled BSDF']
p.inputs['Emission Strength'].default_value=1.9
b.context.view_layer.update()
print('IZVORI',len(lights),flush=True)
b.context.preferences.filepaths.save_version=0
if not full:
 b.ops.wm.save_as_mainfile(filepath=str(Path('Kuca_Spiza.blend').resolve()))
else:exec(Path('kadriS.py').read_text(encoding="utf-8-sig"))


