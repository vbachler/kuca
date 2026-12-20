from pathlib import Path
p=Path('kat.py')
t=p.read_text(encoding="utf-8-sig")
t=t[:t.index(" disk('Keramika'")]+""" bm=bmesh.new();rows=[]
 for r,z in [(.001,.81),(.142,.81),(.156,.819),(.189,.905),(.20,.934),(.199,.94),(.19,.942),(.184,.939),(.178,.919),(.15,.866),(.131,.849),(.107,.84),(.015,.834)]:
  row=[bm.verts.new((t*(.302+r*cos(i*pi/32)),r*t*sin(i*pi/32),z)) for i in range(64)]
  if rows:
   for j in range(64):bm.faces.new([rows[-1][j-1],rows[-1][j],row[j],row[j-1]])
  rows.append(row)
 obj('Zdjela','porcelain',bm,(0,0,0),smooth=True)
 disk('Odvod','Bronca',.302*t,0,.833,.838,.021)
"""+t[t.index(" line('Slavina'"):]
t=t.replace('b.context.view_layer.update()',"""for old in list(s.objects):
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
b.context.view_layer.update()""")
p.write_text(t,encoding='utf-8')
p=Path('scene.py')
t=p.read_text(encoding='utf-8-sig').replace('7.43,2.941,4.16','7.406,2.381,4.271').replace('8.876,1.21,3.782),17,.15','8.927,1.226,3.545),15,.38').replace('3.353,-4.819','4.279,-3.577').replace('2.222,.234,1.227),24,-.26','1.934,-.101,1.203),20,.16').replace('5.215,2.836,1.51),(5.051,1.662,.91),13,.88','5.519,1.498,1.542),(4.987,2.22,1.058),11,.42').replace('3.735,4.729,4.142','3.707,4.515,4.165').replace('6.105,3.874),21','6.105,3.811),19').replace('25,-.11','25,.21').replace('1.171,2.966,1.12','1.171,2.966,1.033')
p.write_text(t,encoding='utf-8')

