import numpy as np
from pathlib import Path
import struct,json
raw=Path('../Polaziste38/Okolis.glb').read_bytes()
size=struct.unpack_from('<I',raw,12)[0]
d=json.loads(raw[20:20+size]);buf=bytearray(raw[28+size:])
def arr(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']]
 return np.frombuffer(buf,dtype={5126:'<f4',5125:'<u4',5123:'<u2'}[a['componentType']],offset=v.get('byteOffset',0)+a.get('byteOffset',0),count=a['count']*(3 if a['type']=='VEC3' else 1)).reshape(-1,3)
omit={41,139,213,214,215,216,218,219,327,328}
assert d['nodes'][41]['name']=='Kuca Put' and d['nodes'][327]['name'].startswith('Obloga blagovaonice')
for j in [142,143,144,145,212,218,219,952,953,954,955]:
 n=d['nodes'][j]
 p=d['meshes'][n['mesh']]['primitives'][0];v=arr(p['attributes']['POSITION']);f=arr(p['indices'])
 if j in (142,144):
  clip=v[:,0]<5.06
  v[clip,0]=5.06
 if j==143:
  v[v[:,0]<4.9,0]=4.9
  continue
 x,y,z=v[f].mean(axis=1).T
 keep=(z>2.66) if j in [218,219] else (x>7 if j==212 else x>5.04)
 if j in (142,144):keep=(x>5.061)|(abs(v[f][:,:,0].max(axis=1)-v[f][:,:,0].min(axis=1))>.5)
 fi=f[keep].copy()
 if len(fi)==0:omit.add(j);continue
 f[:len(fi)]=fi
 a=d['accessors'][p['indices']];a['count']=fi.size;a['max']=[int(fi.max())];a['min']=[int(fi.min())]
for n in d['nodes']:
 if n['name'].startswith('Juniperus (0,'):
  p=d['meshes'][n['mesh']]['primitives'][0];v=arr(p['attributes']['POSITION'])
  v[:,1]+=np.maximum(10.71-v[:,1],0)*.62
  a=d['accessors'][p['attributes']['POSITION']];a['min']=v.min(axis=0).tolist();a['max']=v.max(axis=0).tolist()
for j in omit:
 del d['nodes'][j]['mesh']
d['scenes'][0]['nodes']=[i for i in d['scenes'][0]['nodes'] if i not in omit]
s=json.dumps(d,separators=(',',':')).encode();s+=b' '*(-len(s)%4)
Path('Okolis.glb').write_bytes(struct.pack('<4sIII4s',b'glTF',2,len(s)+len(buf)+28,len(s),b'JSON')+s+struct.pack('<I4s',len(buf),b'BIN\0')+buf)

