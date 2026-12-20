from kamereTM import *
import shutil
cams=json.loads(Path('flow.json').read_text())
def params(n):
 (x,y,z),(a,b,c),f,e=cams[n]
 return (100*x,-100*y,100*z,math.degrees(math.atan2(y-b,a-x)),math.degrees(math.atan2(c-z,math.hypot(y-b,a-x))),0.,math.degrees(2*math.atan(18/f)))
def num(x):return struct.pack('<d',x)
def flt(x):return struct.pack('<f',x)
def get(p,k):return next(v for t,w,v in parse(p) if t==k)
def setup(n):
 dest='R02_Kamere.tm'
 assert not Path(dest).exists()
 shutil.copyfile('R02_Obilazak.tm',dest)
 c=sqlite3.connect(dest)
 for g,k,v in objs(c):
  if k not in [1010,1011]:continue
  p=get(v,k)
  d=c.execute('select data from ObjectBlobs where guid=?',(g,)).fetchone()[0]
  if k==1011 and get(p,1)==0:
   for j,values in enumerate([params(n)[:3],params(n)[3:6]],2):
    vs=get(p,j);rep=b''.join(vi(i*8+1)+num(a) for i,a in enumerate(values,1));assert len(rep)==len(vs) and d.count(vs)==1;d=d.replace(vs,rep)
  elif k==1010:
   assert d.count(p)==1;d=d.replace(p,p[:1]+flt(params(n)[-1])+p[5:])
  else:continue
  c.execute('update ObjectBlobs set data=? where guid=?',(d,g))
 c.commit();c.close()
if __name__=='__main__':setup('Stol')
