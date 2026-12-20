from startTM import start
from pathlib import Path
import sys
src=Path('izradiTM.py').read_text(encoding='utf-8-sig')
src=src.replace("dest=Path(sys.argv[1]+'.tm')","dest=Path('tmp/pdfs/'+sys.argv[1]+'.tm')").replace('def add(n):',"""def add(n):
 global testmode,ev
 name=n
 n,mode,num=n.split('_')
 testmode=mode;ev=-float(num)""").replace('4],n.encode()', '4],name.encode()').replace('su(3840)','su(960)').replace('su(2160)','su(540)').replace('[1112,2,10],32','[1112,2,10],6').replace(" if pr=='Camera':",""" if pr=='mAutoExposureToggle':p=swap(p,[1112,2,3],0 if testmode=='m' else 1)
 elif pr in ('mManualExposureBias','mAutoExposureBias'):p=swap(p,[1112,2,12],flt(ev))
 elif pr=='mPathTracerUsesEmissive':p=swap(p,[1112,2,3],0 if testmode=='e' else 1)
 elif pr=='Camera':""")
exec(src)
start(dest,sys.argv[1]+'.tm')
