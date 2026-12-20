from tmview import *
def enc(seq):
 return b''.join(vi(t*8+w)+(vi(v) if w==0 else (vi(len(v))+v if w==2 else v)) for t,w,v in seq)
def msg(d,t,val):
 return enc((k,w,val if k==t else p) for k,w,p in parse(d))
def swap(d,path,val):
 if not path:return val
 i,*j=path
 return msg(d,i,swap(get(d,i),j,val))
def wrap(d,src):
 pre=src[:src[4]+5];p=b'\0'+vi(len(d))+d
 return pre+vi(len(p))+p
def blob(k,v):
 return enc([(1,2,enc([(k,2,v)]))])
def ref(g):return uuid.UUID(g).bytes
def refs(g):return enc([(1,2,ref(g))])
def sid():return str(uuid.uuid4())
def readall(c):
 return {g:(k,v,c.execute('select data from ObjectBlobs where guid=?',(g,)).fetchone()[0]) for g,k,v in objs(c)}
if __name__=='__main__':
 a=readall(db('R02_Kamere.tm'))
 print(sum(wrap(blob(k,v),src)!=src for k,v,src in a.values()))
 print([(g,k,len(v)) for g,(k,v,src) in a.items() if k==1015])
