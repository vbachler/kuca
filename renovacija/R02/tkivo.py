import struct,json
from pathlib import Path
src=Path('TerakotaR02.glb').read_bytes()
sz=struct.unpack_from('<I',src,12)[0]
a=json.loads(src[20:20+sz])
k='KHR_materials_sheen'
for m in a['materials']:
 if k in m.get('extensions',{}):
  m['extensions'].pop(k)
  if not m['extensions']:del m['extensions']
  m['name']='Mat '+m['name']
a['extensionsUsed'].remove(k)
data=json.dumps(a,separators=(',',':')).encode()
data+=b' '*(-len(data)%4)
Path('MaslinaR02.glb').write_bytes(src[:8]+struct.pack('<II',len(src)+len(data)-sz,len(data))+src[16:20]+data+src[20+sz:])
