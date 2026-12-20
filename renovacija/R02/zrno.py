def grains(x,y,z,m,w,d):
 bm=bmesh.new()
 for i in range(90):
  u=random.uniform(-w,w);v=random.uniform(-d,d)
  a=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.0045,matrix=Matrix.Translation((u,v,random.uniform(.0003,.002)))@Matrix.Diagonal((1,.78,.49,1)))
 obj('Zrna',m,bm,(x,y,z),smooth=True)
def jar(x,z,j):
 y=random.uniform(-.041,.051);h=[.092,.131,.118,.074,.122][j%5];m=['Glina','Zob','Jezgra','Glina','Zrno'][j%5]
 disk('KORKEN','glass',x,y,z+.004,z+.124,.058)
 disk('KORKEN','glass',x,y,z+.124,z+.14,.058,.045)
 disk('Sadržaj',m,x,y,z+.01,z+h,.054)
 grains(x,y,z+h,m,.035,.035)
 disk('Brtva','Slonovaca',x,y,z+.141,z+.149,.049)
 disk('Poklopac','glass',x,y,z+.149,z+.163,.051)
 for u,r in [(.127,.055),(.154,.052)]:ring('Zatvarač','Celik',x,y,z+u,r,.0016)
 line('Kopča','Celik',[(x+dx,y+.061,z+v) for dx,v in [(-.015,.145),(-.012,.094),(.012,.094),(.015,.145)]],.002)
def closed(x,z):
 for k in [-1,1]:
  u=x+k*.39
  box('Bok','wood',u-.01,-.15,z,u+.01,.13,z+.83)
  box('Fronta','wood',x+.19*k-.188,.13,z+.004,x+.19*k+.188,.15,z+.826,.002)
 box('Leđa','wood',x-.38,-.15,z,x+.38,-.14,z+.83)
 for t in [0,.28,.55,.812]:box('Polica ormarića','wood',x-.38,-.139,z+t,x+.38,.125,z+t+.018)

