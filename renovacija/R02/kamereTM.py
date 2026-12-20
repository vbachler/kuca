from pathlib import Path
import sqlite3,struct,uuid,sys,json,collections,math
def vi(n):
 return bytes([(n&127)|128])+vi(n>>7) if n>=128 else bytes([n])
def read(d,i=0):
 n=0
 for j in range(10):
  a=d[i+j];n|=(a&127)<<(7*j)
  if a<128:return n,i+j+1
 raise ValueError()
def parse(d):
 i=0;l=[]
 while i<len(d):
  tag,i=read(d,i);w=tag&7
  if tag<8 or w not in [0,1,2,5]:raise ValueError()
  if w==0:p,i=read(d,i)
  else:
   if w==2:n,i=read(d,i)
   else:n=4 if w==5 else 8
   p=d[i:i+n];i+=n
   if len(p)!=n:raise ValueError()
  l.append((tag>>3,w,p))
 return l
def unpack(d):
 i=d[4]+5;n,i=read(d,i);a,i=read(d,i);m,i=read(d,i)
 if a!=0 or len(d)-i!=m:raise ValueError()
 return d[i:]
def pprint(d,dep=2,prefix=''):
 for tag,w,p in parse(d):
  key=prefix+str(tag)
  if w==0:v=p
  elif w==5:v=struct.unpack('<f',p)[0]
  elif w==1:v=struct.unpack('<d',p)[0]
  elif len(p)==16:v=str(uuid.UUID(bytes=p))
  elif dep>0 and p:
   try:pprint(p,dep-1,key+'.');continue
   except: v=repr(p[:50])
  else:v=f'{len(p)}b {p[:22]!r}'
  print(key,v)
def db(name='R02_Obilazak.tm'):return sqlite3.connect('file:'+name+'?mode=ro',uri=True)
def objs(c):
 for g,d in c.execute('select guid,data from ObjectBlobs'):
  try:
   p=parse(unpack(d))[0][2];k,_,v=parse(p)[0]
  except:continue
  yield g,k,v
if __name__=='__main__':
 c=db();rows=list(objs(c))
 print(collections.Counter(k for g,k,v in rows))
 if 'root' in sys.argv:pprint(unpack(c.execute('select data from ProjectInfo').fetchone()[0]))
 for g,k,v in rows:
  if g in sys.argv or str(k) in sys.argv:
   print(g,k,len(v));pprint(v,3);break
