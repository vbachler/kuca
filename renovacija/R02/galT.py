from pathlib import Path
import json
names=list(json.loads(Path('flow.json').read_text()))
desc=Path('opisiT.txt').read_text(encoding='utf-8-sig').strip().splitlines()
frames=[]
for i,n in enumerate(names):
 f=Path('Terakota4K')/(n+'.png')
 if not f.exists():continue
 p=next(x for x in [Path('Put/'+n+'.png'),Path('Obilazak/'+n+'.png'),Path('S02'+n+'.png')] if x.exists())
 frames.append([n,*desc[i].split('|'),p.as_posix(),f.as_posix(),i+1])
page="""<!doctype html><html lang="hr"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Maslinik | Šetnja kroz R02</title>
<style>
*{box-sizing:border-box}body{max-width:1750px;margin:auto;background:#faf7ef;color:#18392d;font:16px/1.5 system-ui;padding:1.55vw 3vw}header,nav,footer{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}header{font-weight:600;letter-spacing:2px;font-size:12px;padding-bottom:14px;border-bottom:1px solid #bbbbaa}button,select{font:inherit;border:1px solid #b5bcad;background:transparent;color:inherit;padding:7px 12px;border-radius:4px;cursor:pointer}select{font-size:14px;letter-spacing:0;max-width:88vw}button:hover,button.active{background:#1b3c30;color:#fff}h1{font:normal clamp(25px,3vw,47px) Georgia;margin:13px 0}main{max-width:min(100%,128vh);margin:auto}figure{position:relative;overflow:hidden;margin:0;background:#222;aspect-ratio:16/9;--pos:50%}img{position:absolute;width:100%;height:100%;object-fit:cover}#bl{clip-path:inset(0 calc(100% - var(--pos)) 0 0)}input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;touch-action:pan-y;margin:0}figure:focus-within{outline:2px solid #c78652}#edge{position:absolute;top:0;bottom:0;left:var(--pos);width:2px;background:#fff;pointer-events:none}#edge:after{content:"↔";position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);border-radius:100%;padding:5px 10px;background:white;color:#19382d}figcaption{position:absolute;bottom:12px;background:#15271edb;padding:6px 12px;color:#fff;font-size:12px;letter-spacing:1px}#l{left:10px}#r{right:10px}p{margin:12px 0;max-width:810px}footer{margin-top:14px;padding-top:12px;border-top:1px solid #bbbbaa;font-size:13px}a{color:#884625}small{color:#58675d}#counter{font-variant-numeric:tabular-nums}nav button{font-size:14px}
</style><header><span>MASLINIK &nbsp; / &nbsp; R02</span><select id="jump" aria-label="Odabir kadra"></select><span id="counter"></span></header>
<main><nav><h1></h1><div><button id="prev">← Natrag</button> <button id="next">Dalje →</button></div></nav>
<figure><img id="tm" alt="Twinmotion"><img id="bl" alt="Blender"><figcaption id="l">BLENDER CYCLES</figcaption><figcaption id="r">TWINMOTION 4K</figcaption><div id="edge"></div><input type="range" min="0" max="100" aria-label="Usporedba rendera" value="50"></figure>
<p></p><nav><div><button data-pos="100">Blender</button> <button data-pos="50">Usporedi</button> <button data-pos="0">Twinmotion</button></div><a id="open" target="_blank">Otvori izvornu sliku 4K ↗</a></nav>
<footer><span>Povuci crtu za usporedbu. Strelicama tipkovnice mijenjaj kadar.</span><a href="output/pdf/R02_Terakota_pregled.pdf">Usporedni PDF</a></footer>
<small>Blender Cycles 1920 × 1080 i Twinmotion Path Tracer 3840 × 2160. Oba prikaza koriste isti položaj kamere.</small></main>
<script>const d=FRAMES,$=s=>document.querySelector(s),jump=$('#jump'),slide=$('input');let i=0;
d.forEach((f,j)=>jump.add(new Option(String(f[5]).padStart(2,'0')+'   '+f[1],j)))
function show(j){i=(j+d.length)%d.length;let [key,title,desc,b,t,num]=d[i];jump.value=i;$('h1').textContent=title;$('p').textContent=desc;$('#bl').src=b;$('#tm').src=t;$('#open').href=t;$('#counter').textContent=(i+1)+' / '+d.length;location.hash=key}
function compare(x){slide.value=x;$('figure').style.setProperty('--pos',x+'%');$('#l').hidden=x<28;$('#r').hidden=x>70;$('#edge').hidden=x==0||x==100;document.querySelectorAll('[data-pos]').forEach(b=>b.classList.toggle('active',b.dataset.pos==x))}
document.querySelectorAll('[data-pos]').forEach(b=>b.onclick=()=>compare(+b.dataset.pos));slide.oninput=()=>compare(+slide.value);jump.onchange=()=>show(+jump.value);$('#prev').onclick=()=>show(i-1);$('#next').onclick=()=>show(i+1);
document.onkeydown=e=>{if(e.target==jump||e.target==slide)return;if(e.key=='ArrowLeft')show(i-1);if(e.key=='ArrowRight')show(i+1)};
function hash(){let j=d.findIndex(f=>f[0]==location.hash.slice(1));show(j<0?0:j)}window.onhashchange=hash;hash();compare(50)</script></html>"""
Path('R02_Terakota.html').write_text(page.replace('FRAMES',json.dumps(frames,ensure_ascii=False)),encoding='utf8')

