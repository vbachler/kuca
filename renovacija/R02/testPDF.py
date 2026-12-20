from pypdf import PdfReader
from pathlib import Path
import sys
for p in sys.argv[1:]:
 pdf=PdfReader(p)
 ids={page.indirect_reference.idnum:i for i,page in enumerate(pdf.pages)}
 assert len(ids)==92
 for i,page in enumerate(pdf.pages):
  dest=[ids[a.get_object()['/Dest'][0].idnum] for a in page['/Annots']]
  if 0<i<91:
   assert (i+1 if i%2 else i-1) in dest and 0 in dest,(i,dest)
   assert (i+2 if i<89 else 91) in dest,(i,dest)
   assert (i-2 if i>2 else 0) in dest,(i,dest)
   resources=page['/Resources']['/XObject']
   dims=[(o.get_object()['/Width'],o.get_object()['/Height']) for o in resources.values()]
   if '4K' in p:assert ((1920,1080) if i%2 else (3840,2160)) in dims,(i,dims)
 print(p,len(ids),Path(p).stat().st_size)
