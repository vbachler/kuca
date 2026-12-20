from paket import *
def start(src,dst):
 assert not Path(dst).exists()
 shutil.copyfile(src,dst)
 c=sqlite3.connect(dst)
 for g,k,v in objs(c):
  if k==1011 and get(get(v,k),1)==0:
   p=swap(v,[k,2],enc([(1,1,num(329)),(2,1,num(-750)),(3,1,num(2800))]))
   p=swap(p,[k,3],enc([(1,1,num(20)),(2,1,num(74)),(3,1,num(0))]))
   d=c.execute('select data from ObjectBlobs where guid=?',(g,)).fetchone()[0]
   c.execute('update ObjectBlobs set data=? where guid=?',(wrap(blob(k,p),d),g))
   break
 c.commit();c.close()
if __name__=='__main__':start(*sys.argv[1:])
