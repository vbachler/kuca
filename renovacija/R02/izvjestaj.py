import re,pymupdf as pdf
from pathlib import Path
from PIL import Image
html=Path('Galerija_R02.html').read_text(encoding="utf-8-sig")
pics=re.findall(r"\['((?:F[A-Z]|KatP|Plan)[^']*)',",html)
assert len(pics)==20 and len(set(pics))==20
for name in pics:
 with Image.open(name+'.png') as im:
  assert im.size==((1920,1200) if name.startswith('F') else (1888,1472))
  im.verify()
exec(Path('knjiga.py').read_text(encoding='utf-8-sig').replace("'Interijer.pdf'","'otisak.pdf'"))
doc=pdf.open('otisak.pdf')
doc.rewrite_images(quality=95)
doc.save('Interijer.pdf',garbage=4,deflate=True)
doc.close()
with pdf.open('Interijer.pdf') as doc:
 assert len(doc)==len(doc.get_toc())
 for pg in doc:
  assert len(pg.get_images()) and all(x>=0 and y>=0 and X<=961 and Y<=601 for x,y,X,Y,*_ in pg.get_text('words'))
 print(len(doc),Path('Interijer.pdf').stat().st_size)
