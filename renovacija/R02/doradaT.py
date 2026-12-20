from pathlib import Path
src=Path('terakota.py').read_text(encoding="utf-8-sig")
src=src.replace(" if g=='IVAR 1':",""" if n in ('Krilo WC','Pant R01','Kvaka R01','Rozeta R01') and 4.8<o.location.x<5.13 and 2.12<o.location.y<2.94 and o.location.z<2.1:
  b.data.objects.remove(o,do_unlink=True);continue
 if g=='IVAR 1':""").replace("ball('Plafonjera','Svila',5.128,2.12,2.39,.141,.141,.088)","""box('Klizna vodilica','Slonovaca',4.077,3.04,2.05,5.75,3.122,2.122,.008)
box('Klizna vrata','Slonovaca',4.133,3.071,.012,4.957,3.114,2.06,.006)
for y in [3.069,3.115]:box('Ukopna ručica','Bronca',4.863,y-.003,.885,4.901,y+.003,1.078,.005)
""").replace("light(5.128,2.12,2.259,14,.18)","").replace("ball('Gredica','Humus',x,-3.22,-.51,.35,.59,.409)","ball('Gredica','Humus',x,-3.185,-.54,.281,.439,.363)").replace('range(3):\n  y=-3.11-j*.282;z=-.19-.145*j','range(4):\n  y=-3.085-j*.239+R(-.07,.07);z=-.186-.127*j+R(-.055,.046)').replace('v.co.z*=.174','v.co.z*=R(.168,.245)').replace('v.co.y*=.225','v.co.y*=.253').replace('smooth=True)\n if i%2:continue','smooth=False)\n if i%2:continue').replace('R(.02,.24)','R(.02,.302)').replace('z=R(.025,.205)','z=R(.032,.285)')
exec(src)
