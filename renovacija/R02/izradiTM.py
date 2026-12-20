from readtm import *
from PIL import Image,ImageOps
from math import *
src=readall(c)
src[g]=(1062,get(get(D,1),1062),src[next(iter(src))][2])
dest=Path(sys.argv[1]+'.tm')
assert not dest.exists()
shutil.copyfile('R02_Kamere.tm',dest)
con=sqlite3.connect(dest)
A=readall(con)
def target(k):return next(x for x in A if A[x][0]==k)
def typ(k):return next(x for x in src if src[x][0]==k)
def guid(p):return str(uuid.UUID(bytes=get(p,1)))
env=get(A[target(1027)][1],1027)
tracks={}
for x,(k,p,s) in src.items():
 if k==1114:
  part=get(p,1114)
  tracks[guid(get(get(p,1137),2))]=get(part,2).decode()
 elif k==1110:tracks[guid(get(get(p,1137),2))]='Camera'
objs1=[x for x in src if src[x][0] in [1062,1110,1112,1114,1054,1097] or (src[x][0]==1806 and b'Image1' in src[x][1])]
deps={x:[r[0] for r in c.execute('select dependency_guid from ObjectToObjectDependencies where object_guid=?',(x,))] for x in objs1}
assert not {h for v in deps.values() for h in v if h not in A and h not in objs1}
roots=[];images=[]
def su(v):return struct.pack('<I',v)
def vector(v):return enc((i,1,num(t)) for i,t in enumerate(v,1))
def adjust(p,n,pr):
 X,Y,Z,yaw,pitch,roll,fov=params(n);y=radians(yaw)/2;t=radians(pitch)/2
 if pr=='Camera':
  p=swap(p,[1112,2,18,1],vector((sin(y)*sin(t),-cos(y)*sin(t),sin(y)*cos(t),cos(y)*cos(t))))
  p=swap(p,[1112,2,18,2],vector((X,Y,Z)))
 elif pr=='mDate':
  value=get(get(env,5),1)
  if n=='Vecer':value=(value//864000000000)*864000000000+int(21.3*36000000000)
  p=swap(p,[1112,2,19,1],value)
 elif pr=='mCoordinates':p=swap(p,[1112,2,20],get(env,4))
 elif pr=='mFieldOfView':p=swap(p,[1112,2,12],flt(fov))
 elif pr=='mPathTracerSamplesPerPixel':p=swap(p,[1112,2,10],32)
 elif pr=='mPathTracerMaxBounces':p=swap(p,[1112,2,10],8)
 return p
def add(n):
 m={x:sid() for x in objs1}
 roots.extend([m[g],m[next(x for x in objs1 if src[x][0]==1806)]])
 images.append(m[g])
 for x in objs1:
  k,p,s=src[x]
  for h in [x]+deps[x]:
   if h in m:p=p.replace(ref(h),ref(m[h]))
  if k==1112:p=adjust(p,n,tracks[x])
  if k in [1054,1062]:
   for i in [2,8]:p=swap(p,[1134,i],enc([(1,5,su(3840)),(2,5,su(2160))]))
  if k==1062:
   p=swap(p,[1000,4],n.encode())
   path=next(r for r in [Path('Obilazak/'+n+'.png'),Path('S02'+n+'.png'),Path('probe/'+n+'.png')] if r.exists())
   im=ImageOps.fit(Image.open(path).convert('RGB'),(262,148))
   pixels=bytes(round(255*(((c/255+.055)/1.055)**2.2)) for c in im.convert('RGBA').tobytes('raw','BGRA'))
   p=swap(p,[1134,9,901,7],pixels)
  if k==1806:p=swap(p,[1000,4],('Revert for '+n).encode())
  con.execute('insert into ObjectBlobs values(?,0,?)',(m[x],wrap(blob(k,p),s)))
  for h in deps[x]:con.execute('insert into ObjectToObjectDependencies values(?,?)',(m[x],m.get(h,h)))
for n in (sys.argv[2:] or cams):add(n)
key=target(1015)
k,v,s=A[key]
v=msg(v,1015,enc(parse(get(v,1015))+[(7,2,refs(z)) for z in images]))
con.execute('update ObjectBlobs set data=? where guid=?',(wrap(blob(k,v),s),key))
con.executemany('insert into ObjectToObjectDependencies values(?,?)',[(key,z) for z in images])
p=con.execute('select data from ProjectInfo').fetchone()[0]
seq=parse(unpack(p))
j=max(i for i,r in enumerate(seq) if r[0]==3)+1
seq[j:j]=[(3,2,refs(z)) for z in roots]
con.execute('update ProjectInfo set data=?',(wrap(enc(seq),p),))
con.commit();print(len(images),con.execute('pragma quick_check').fetchone());con.close()
