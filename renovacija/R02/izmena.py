from pathlib import Path
p=Path('kuhinja.py')
s=p.read_text(encoding="utf-8-sig").replace('(i*w,-w,h+.21)','(i*w*.92,-w+.036,h+.204)').replace('(i*w*.93,-w*.82,h-.091)','(i*w*.86,-w*.83,h-.091)')
s=s.replace('if bar:ring(\'Oslonac\',\'Bronca\',0,0,.231,.232,.011)',"""if bar:ring('Oslonac','Bronca',0,0,.231,.230,.011)""")
i=s.index(' for j in range(13):');j=s.index('for j in range(3):\n chair',i)
s=s[:i]+""" bm=bmesh.new();rows=[]
 for j in range(25):
  u=(j-12)/12
  rows.append([bm.verts.new((u*(w+.014),-w+.069*u*u+dy,h+dz)) for dy,dz in [(-.033,.108),(.006,.108),(.006,.236 if bar else .304),(-.033,.236 if bar else .304)]])
 for j in range(1,len(rows)):
  a,c=rows[j-1],rows[j]
  for k in range(4):bm.faces.new([a[k-1],a[k],c[k],c[k-1]])
 bm.faces.new(rows[0][::-1]);bm.faces.new(rows[-1])
 obj('Naslon','Kadulja' if bar else 'walnut',bm,(0,0,0),rad=.011)
"""+s[j:]
s=s.replace("group('R02 • Otok')","""for y,Y in [(5.15,5.818),(6.46,7.12)]:
 box('Profil','Celik',.543,y,1.485,.574,Y,1.5)
 box('Traka','opal',.547,y,1.482,.570,Y,1.486,.001)
group('R02 • Otok')""")
p.write_text(s,encoding="utf8")
p=Path('boravak.py');s=p.read_text(encoding='utf-8-sig');s='\n'.join(l for l in s.splitlines() if 'if False' not in l)
s=s.replace("ball('List','List',p.x+.032*cos(u),p.y+.032*sin(u),p.z,.042,.016,.005,u)","o=ball('List','List',p.x+.032*cos(u),p.y+.032*sin(u),p.z,.046,.017,.005,u);o.rotation_euler.y=random.uniform(-.57,.22);o.rotation_euler.x=random.uniform(-.71,.72)")
p.write_text(s,encoding="utf8")
p=Path('imanje.py');s=p.read_text(encoding='utf-8-sig').replace('20,1.15','20,2.1').replace('s.render.resolution_x=800;s.render.resolution_y=500;s.cycles.samples=7','s.render.resolution_x=1440;s.render.resolution_y=900;s.cycles.samples=24;s.cycles.adaptive_threshold=.016')
s=s.replace("('Blagovaonica',(6.63,4.70,1.585),(3.86,6.35,1.068),19,.45)","('Blagovaonica',(6.73,4.55,1.66),(4.34,6.44,1.06),17,.45)").replace('s.frame_start=1;',"""for o in lightset.objects:
 if o.location.z<2.6:o.data.energy*=.74
s.frame_start=1;""")
p.write_text(s,encoding='utf8')

