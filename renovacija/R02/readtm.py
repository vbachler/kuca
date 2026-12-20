from paket import *
import ctypes as ct
def extract(d):
 q,i=read(d,11);l,j=read(d,i)
 if d[10]==0:return unpack(d)
 size,n=struct.unpack_from('<II',d,j)
 assert len(d)==j+12+size and l==n and d[j+8:j+10]==b'\x8c\x06' and n<10000000,(len(d),j,size,l,n)
 inp=ct.create_string_buffer(d[j+8:]+bytes(64));out=ct.create_string_buffer(n+128)
 lib=ct.CDLL(str(Path('tmp/ooz/readtm.dll').resolve()))
 assert lib.unpack_tm(inp,size,out,n)==n
 val=out.raw[:n];s,i=read(val,1)
 return val[i:]
c=db('tmp/pdfs/Kadar.tm')
g,d=c.execute("select guid,data from ObjectBlobs where guid like 'c451%'").fetchone()
D=extract(d);print(len(D),D[:65]) if __name__=='__main__' else None


