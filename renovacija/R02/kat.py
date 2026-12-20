def pillow(x,y,z,w,d,h,m,a=0,t=0):
 bm=bmesh.new();rows=[]
 for j in range(25):
  v=pi*(j+.018)/24.036-pi/2;row=[]
  for i in range(48):
   u=i*pi/24
   def curve(k,q=.38):return math.copysign(abs(k)**q,k)
   X=curve(cos(v))*curve(cos(u));Y=curve(cos(v))*curve(sin(u));Z=curve(sin(v),.7)
   row.append(bm.verts.new((w*X*.5,d*Y*.5,h*Z*.5*(1-.38*(X*Y)**2+.036*sin(24*X+Y)*Y**6+.027*cos(31*Y)*X**6))))
  rows.append(row)
  if j:
   for i in range(48):bm.faces.new([rows[j-1][i-1],rows[j-1][i],row[i],row[i-1]])
 bm.faces.new(rows[0][::-1]);bm.faces.new(rows[-1])
 obj('Jastuk',m,bm,(x,y,z),Matrix.Rotation(a,4,'Z')@Matrix.Rotation(t,4,'X'),smooth=True)
def bed(x,y,w,a,m,c):
 group('Soba · '+m,1,x,y,a)
 box('Podnožje','walnut',-w/2+.065,-1.96,.012,w/2-.065,-.14,.229,.024)
 box('Okvir','wood',-w/2,-2.1,.19,w/2,-.05,.334,.026)
 box('Madrac','Boucle',-w/2+.01,-2.073,.302,w/2-.01,-.086,.526,.082)
 for j in range(round(5*w)):
  u=-w/2+w*j/round(5*w)
  box('Uzglavlje',c,u+.001,-.102,.24,u+w/round(5*w)-.001,-.004,1.08 if w>1 else .755,.043)
 pillow(0,-1.286,.543,w+.053,1.634,.184,'Papir')
 for i in [-1,1]:box('Preklop','Papir',i*(w/2+.005)-.035,-2.049,.323,i*(w/2+.005)+.035,-.539,.566,.033)
 pillow(0,-.651,.607,w+.071,.328,.142,'Boucle')
 pillow(0,-1.682,.638,w+.101,.611,.073,m)
 for i in [-1,1]:
  box('Prekrivač',m,i*(w/2+.04)-.019,-1.962,.262,i*(w/2+.04)+.019,-1.403,.64,.018)
  for j in range(3):box('Vez',c,-w/2,-1.687+i*(.164+j*.024),.674,w/2,-1.679+i*(.164+j*.024),.676,0)
 for u in ([-.443,.443] if w>1 else [0]):
  pillow(u,-.298,.693,.787,.521,.226,'Boucle',.03,.96)
  pillow(u+.039,-.468,.693,.55,.44,.187,c,-.03,1.23)
 pillow(.0,-.654,.74,.57,.289,.148,m,0,1.13)
def night(x,y):
 disk('Noćni ormarić','walnut',x,y,.013,.444,.157,.143);disk('Ploča','Kvarc',x,y,.444,.492,.201)
bed(.308,6.12,1.9,pi/2,'Maslina','Lan')
group('Apartman',1);rug(.95,4.797,3.239,7.435);seat(2.518,5.27,3.005,6.938);books(2.769,5.6,.475)
for y in [4.899,7.42]:group('Apartman',1);night(.627,y);lamp(1,.627,y,1.219,.118)
art(1,.303,6.12,1.722,1.485,.887,pi/2,1)
lamp(1,2.483,6.1,2.318,.214)
group('Garderoba',1);run(2.38,2.222,4.051,'Kadulja')
group('Garderoba',1,.897,4.051,pi);run(0,0,1.829,'Slonovaca')
lamp(1,1.627,3.212)
for i,(x,y,d,m,c) in enumerate([(4.649,7.752,6.387,'More','Magla'),(7.757,7.456,9.047,'Glina','Pijesak')]):
 bed(x,y,1,0,m,c)
 group('Radni kutak '+str(i),1)
 night(x+.75,7.496);table(x+.75,7.496,.492)
 rug(x+.128,y-2.423,x+1.392,y-.688)
 start=6.17 if i else 6.32
 run(d,3.871 if i else 4.389,start-.01,'Slonovaca',N=5 if i else 4)
 box('Stol','wood',d,start,.708,d+.586,7.749,.754,.01)
 box('Noga','wood',d,7.697,.002,d+.569,7.736,.716)
 for j in range(3):box('Ladica','Kadulja',d,start,.102+j*.201,d+.568,start+.372,.297+j*.201,.008)
 box('Sokl','wood',d+.04,start+.04,0,d+.553,start+.31,.103)
 books(d+.25,start+.169,.754);table(d+.33,7.544,.754)
 for z in [1.341,1.745]:
  box('Polica','wood',d+.331,start,z,d+.59,7.727,z+.039)
  for j in range(7):
   v=start+.083+j*.044;box('Knjiga',['Lan',m,'Papir','Kadulja','walnut'][j%5],d+.352,v,z+.04,d+.558,v+.041,z+.249+random.random()*.094)
  plant(d+.449,7.416,z+.04,.418 if z<1.6 else .678)
 if i:
  seat(9.071,2.796,9.63,3.845);box('Komoda','wood',7.26,7.474,0,8.245,7.752,.691)
  plant(7.465,7.588,.691,.637)
 chair('Radna stolica '+str(i),d-.282,7.042,-pi/2)
 lamp(1,x+1.054,5.571,2.298,.188)
 art(1,x-.499,y-1.433,1.502,.837,1.057,pi/2,3 if i else 2)
lamp(1,5.08,3.553);lamp(1,3.733,3.553)
def wc(l,x,y,a):
 group('Sanitarije '+str(l),l,x,y,a)
 box('Konzola','porcelain',0,-.172,.152,.27,.172,.41,.054)
 ball('Školjka','porcelain',.282,0,.303,.229,.185,.144)
 ball('Poklopac','Slonovaca',.277,0,.446,.238,.186,.026)
 box('Tipka','Bronca',.003,-.115,.91,.023,.115,1.05,.007)
 for j in [-1,1]:rod('Ispiranje','Celik',(.021,j*.047,.98),(.028,j*.047,.98),.029+j*.007)
wc(0,4.676,1.788,0);wc(1,4.433,1.607,pi)
def sink(l,x,y,a,t):
 group('Umivaonik '+str(l),l,x,y,a)
 if t<1:box('Ormarić','wood',.007,-.314,.243,.319,.314,.81,.014)
 bm=bmesh.new();rows=[]
 for r,z in [(.001,.81),(.142,.81),(.156,.819),(.189,.905),(.20,.934),(.199,.94),(.19,.942),(.184,.939),(.178,.919),(.15,.866),(.131,.849),(.107,.84),(.015,.834)]:
  row=[bm.verts.new((t*(.302+r*cos(i*pi/32)),r*t*sin(i*pi/32),z)) for i in range(64)]
  if rows:
   for j in range(64):bm.faces.new([rows[-1][j-1],rows[-1][j],row[j],row[j-1]])
  rows.append(row)
 obj('Zdjela','porcelain',bm,(0,0,0),smooth=True)
 disk('Odvod','Bronca',.302*t,0,.833,.838,.021)
 line('Slavina','Bronca',[(.052*t,0,.811),(.052*t,0,1.099),(.262*t,0,1.099),(.262*t,0,1.056)],.012)
 for r,u,m in [(.29,.012,'Bronca'),(.277,.03,'mirror')]:rod('Ogledalo',m,(u,0,1.574),(u+.02,0,1.574),r,k=72)
sink(0,5.661,2.527,pi,.62)
group('Kupaonica',1)
box('Pult','Kvarc',.306,.31,.752,.891,2.077,.81,.009)
for i in range(3):
 for j in range(2):box('Fronta','wood',.31,.31+i*.589,.217+j*.268,.867,.894+i*.589,.479+j*.268,.005)
plant(.615,.57,.81,.76)
for y in [1.194,1.818]:sink(1,.31,y,0,1)
sink(1,4.209,2.883,-pi/2,.699)
group('Tuš',1)
box('Stijena','glass',3.879,1.174,.014,4.609,1.19,2.215)
box('Profil','Bronca',3.865,1.165,.013,3.887,1.199,2.216)
box('Kanalica','Grafit',4.501,.387,.001,4.557,1.109,.006)
line('Tuš','Bronca',[(4.613,.767,.964),(4.613,.767,2.18),(4.21,.767,2.18)],.017)
disk('Ruža','Bronca',4.21,.767,2.139,2.18,.148)
rod('Miješalica','Bronca',(4.601,.611,.984),(4.601,.942,.984),.032)
for x,y in [(.9,.821),(1.524,1.583),(3.729,1.98)]:lamp(1,x,y,2.386,.108)
group('Vrtni stol');tr.translation.z=-.024
for j in range(11):box('Letvica','walnut',.701,-1.949+j*.082,.717,2.599,-1.874+j*.082,.759,.006)
for x in [.858,2.441]:
 for y in [-1.851,-1.149]:box('Noga','walnut',x-.037,y-.037,0,x+.037,y+.037,.72,.008)
 box('Prečka','walnut',x-.039,-1.91,.652,x+.039,-1.09,.72)
plant(1.65,-1.5,.76,.648);plant(4.44,-.469,0,1.84);plant(4.05,-.362,0,1.28)
for j in range(3):
 for y,a in [(-2.218,0),(-.782,pi)]:chair('Terasa',1.012+j*.638,y,a)
group('Lođa',1)
seat(8.884,.384,9.557,2.386)
for j,m in enumerate(['Kadulja','Lan','Kadulja']):
 y=.722+j*.661
 box('Naslon','walnut',9.481,y-.334,.312,9.549,y+.334,.89,.009)
 pillow(9.384,y,.703,.631,.485,.221,m,-pi/2,1.32)
for y in [1.02,1.681]:disk('Noga','walnut',8.49,y,.003,.368,.119)
box('Stolić','Kvarc',8.217,.849,.358,8.769,1.852,.415,.027);plant(8.499,1.137,.415,.512);books(8.473,1.592,.415);plant(7.768,.652,0,1.63)
for old in list(s.objects):
 if old.name.startswith('Rub umivaonika') and old.location.z<5:b.data.objects.remove(old,do_unlink=True)
group('Mali WC')
plant(4.594,1.56,1.2,.51)
group('Kupaonica',1)
for j in range(3):
 y=1.952+j*.093;disk('Dozator','Kadulja',4.53,y,1.2,1.343+j*.017,.04);disk('Čep','Bronca',4.53,y,1.343+j*.017,1.37+j*.017,.022)
group('Apartman',1)
books(.625,4.902,.492)
plant(.618,7.429,.492,.54)
group('Terasa');tr.translation.z=-.024
for x in [1.01,2.29]:
 for y in [-1.25,-1.75]:
  disk('Podmetač','Lan',x,y,.759,.765,.171)
  disk('Tanjur','Slonovaca',x,y,.765,.784,.099,.129)
  ring('Obod','Kvarc',x,y,.783,.126,.004)
  disk('Šalica','Kadulja',x+.19,y,.76,.841,.031,.042)
  disk('Kava','darkwood',x+.19,y,.841,.842,.037)
b.context.view_layer.update()
script=Path('../R01/gradnja.py').read_text(encoding="utf-8-sig")
script=script.replace("if not ob.hide_render and ob['part'] in", "if not ob.hide_render and ob.get('R02') and ob.location.z+ob.dimensions.z/2>i*2.75+1.201:\n    for v in ob.data.vertices:v.co.z=min(v.co.z,i*2.75+1.201-ob.location.z)\n   if not ob.hide_render and ob['part'] in")
exec(script[script.index('s.timeline_markers.clear()'):].replace('Kuca_R01','Kuca_Interijer').replace("s.cycles.device='CPU'","s.cycles.device='GPU'").replace("['Prizemlje','Kat','Tavan']","['Plan0','Plan1']").replace('1180','1888').replace('920','1472').replace('samples=6','samples=16'))


