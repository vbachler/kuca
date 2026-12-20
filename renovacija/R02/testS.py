import hashlib,struct,json,csv
from pathlib import Path
for r in csv.DictReader(open('baseline.csv',encoding='utf-8-sig')):
 with open(r['Path'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest().upper()==r['Hash']
print('R01 OK')
for f in ['Spiza.glb','Okolis.glb']:
 with open(f,'rb') as fp:
  fp.seek(12);size=struct.unpack('<I',fp.read(4))[0];fp.read(4);d=json.loads(fp.read(size))
 names=[n['name'] for n in d['nodes']]
 if f=='Spiza.glb':
  print([n for n in names if n.startswith('R02')])
  assert sum(n.startswith('R02 • Stolac') for n in names)==6 and sum(n.startswith('R02 • Bar') for n in names)==3
  assert not any(n.startswith(('Roleta ','Kutija wood','Vodilica trim','Utor ','Štit ','Nosac brass')) and n != 'Utor walnut' and 'Nosac' not in n for n in names)
  assert len([n for n in names if n.startswith('R02 • Prozori')])==3
 else:
  assert all('mesh' not in d['nodes'][i] for i in [218,219])
 print(f,len(names))




with open('Spiza.glb','rb') as f:
 f.seek(12);size=struct.unpack('<I',f.read(4))[0];f.read(4);g=json.loads(f.read(size))
ls=g['extensions']['KHR_lights_punctual']['lights']
print(len(ls),ls[0],max(a['intensity'] for a in ls))
assert len(ls)==32 and all(a['type']=='point' and a['intensity']>0 for a in ls)
print([m['name'] for m in g['materials'] if 'Heritage' in m['name']])
