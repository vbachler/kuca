import json,os,subprocess
from pathlib import Path
os.environ['NODE_PATH']=os.environ['TEMP']+r'\kucaview\node_modules'
subprocess.run([os.environ['NODE_PATH']+r'\@esbuild\win32-x64\esbuild.exe','obilazak.js','--bundle','--minify','--outfile=R02_3D.js'],check=True)
d=json.loads(Path('flow.json').read_text())
t=Path('opisiT.txt').read_text(encoding='utf-8-sig').splitlines()
a=[[n,k.split('|')[0],d[n]] for n,k in zip(d,t)]
Path('R02_3D.html').write_text(Path('obilazak.html').read_text(encoding='utf-8-sig').replace('VIEWS',json.dumps(a)),encoding='utf8')
p=Path('R02_Terakota.html')
s=p.read_text(encoding='utf8')
if 'R02_3D.html' not in s:
 p.write_text(s.replace('<div><button id="prev">','<div><a id="tour" style="background:#18392d;color:white;text-decoration:none;padding:9px 14px;border-radius:20px;display:inline-block" href="R02_3D.html">3D obilazak</a> <button id="prev">').replace("location.hash=key","$('#tour').href='R02_3D.html#'+key;location.hash=key"),encoding='utf8')
