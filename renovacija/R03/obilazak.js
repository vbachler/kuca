import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
const $=id=>document.getElementById(id),views=window.views,sel=$('jump'),scene=new T.Scene(),cam=new T.PerspectiveCamera(42,1,.022,180),r=new T.WebGLRenderer({antialias:true,alpha:true}),el=r.domElement
r.setPixelRatio(Math.min(1.45,devicePixelRatio));document.body.append(el)
const orbit=new OrbitControls(cam,el);orbit.minDistance=2;orbit.maxDistance=44;orbit.maxPolarAngle=Math.PI*.499
const sun=new T.DirectionalLight(0xffeed3,2.1),sky=new T.HemisphereLight(0xfffbf4,0xeee4d9,2.25)
scene.add(sky,sun,sun.target);sun.position.set(1,15,7);sun.target.position.set(5,0,-4)
sun.castShadow=true;r.shadowMap.enabled=true;r.shadowMap.autoUpdate=false;r.shadowMap.type=T.PCFSoftShadowMap;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-10,right:10,bottom:-10,top:10,near:.1,far:40});sun.shadow.normalBias=.011;sun.shadow.bias=-.00015
let model,idx=0,mode=0,dirty=true,drag=null,keys=new Set(),hue=new T.Color(0xdce9ed)
const draw=()=>dirty=true;orbit.addEventListener('change',draw)
onresize=()=>{r.setSize(innerWidth,innerHeight);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();draw()};onresize()
views.forEach(([n,title],i)=>sel.add(new Option(String(i+1).padStart(2,'0')+'  '+title,i)))
function show(m){
 mode=m;keys.clear();orbit.enabled=m!==-1;scene.background=orbit.enabled?null:hue
 document.querySelectorAll('[data-l]').forEach(b=>b.classList.toggle('on',+b.dataset.l===m))
 $('walk').classList.toggle('on',!orbit.enabled)
 $('help').textContent=orbit.enabled?'Povuci za okretanje · kotačić za zum':'Povuci za pogled · WASD za hod · Q/E za visinu'
 model.traverse(o=>{if(o.isMesh)o.visible=m<0||m===3||o.userData.level===m})
 r.shadowMap.needsUpdate=true;draw()
}
const point=([x,y,z])=>new T.Vector3(x,z-.035,-y)
$('mjere').onclick=()=>$('nacrt').showModal()
let opened=false
function pull(a){
 if(!model)return
 opened=a
 for(let g of model.children)if(g.name.includes('Kosara'))g.position.z=a ? .425 : 0
 $('kos').textContent=a?'Zatvori košare':'Izvuci košare'
 r.shadowMap.needsUpdate=true;draw()
}
$('kos').onclick=()=>pull(!opened)
$('plan').onclick=()=>{
 if(!model)return
 level(1);cam.fov=13;cam.updateProjectionMatrix();orbit.target.set(2.48,2.77,-1.62);cam.position.set(2.48,2.77+Math.max(20,23/cam.aspect),-1.6);orbit.update()
 history.replaceState(null,'','#Tlocrt')
}
function pose(i){
 idx=(i+views.length)%views.length
 let [name,title,[a,b,l]]=views[idx];sel.value=idx;$('photo').href='R03_Kupaonica.html#'+name
 if(!model)return
 pull(name==="Kosare");show(-1);cam.position.copy(point(a));cam.rotation.order='YXZ';cam.lookAt(point(b));cam.fov=T.MathUtils.clamp(2*Math.atan(10.125/l)*180/Math.PI,45,91);cam.updateProjectionMatrix()
 history.replaceState(null,'','#'+name)
}
function level(m){
 if(!model)return
 show(m);let y=[0,2.75,5.5,3][m],z=m===0?-2.45:-4
 orbit.target.set(4.97,y,z);cam.fov=43;cam.updateProjectionMatrix()
 let d=Math.max(m===0?18:16,15/cam.aspect)
 cam.position.set(4.97+(m===3?10:0),y+d*(m===3?.46:.93),z+d*(m===3?.88:.38));orbit.update()
 history.replaceState(null,'','#etaža'+m)
}
document.querySelectorAll('[data-l]').forEach(b=>b.onclick=()=>level(+b.dataset.l))
$('walk').onclick=()=>pose(idx);$('next').onclick=()=>pose(idx+1);$('back').onclick=()=>pose(idx-1);sel.onchange=()=>{pose(+sel.value);sel.blur()}
el.onpointerdown=e=>{if(mode===-1){drag=[e.clientX,e.clientY];el.setPointerCapture(e.pointerId)}}
el.onpointermove=e=>{if(!drag||mode!==-1)return;cam.rotation.y-=(e.clientX-drag[0])*.004;cam.rotation.x=T.MathUtils.clamp(cam.rotation.x-(e.clientY-drag[1])*.004,-1.54,1.54);drag=[e.clientX,e.clientY];draw()}
el.onpointerup=el.onpointercancel=()=>drag=null
onkeydown=e=>{if(e.target===sel)return;let k=e.key.toLowerCase();if(k==='arrowleft'||k==='arrowright'){pose(idx+(k==='arrowleft'?-1:1));return}if(!e.ctrlKey&&!e.altKey)keys.add(k)}
onkeyup=e=>keys.delete(e.key.toLowerCase());onblur=()=>{keys.clear();drag=null}
let prev=0
function frame(t){
 requestAnimationFrame(frame);let step=Math.min(.06,(t-prev)/1000)*(keys.has('shift')?3.5:1.55);prev=t
 if(mode===-1&&keys.size){let x=keys.has('d')-keys.has('a'),z=keys.has('s')-keys.has('w'),y=keys.has('e')-keys.has('q')
 if(x||y||z){cam.position.add(new T.Vector3(x,y,z).applyAxisAngle(new T.Vector3(0,1,0),cam.rotation.y).multiplyScalar(step));draw()}}
 if(dirty&&model){r.render(scene,cam);dirty=false}
}
async function load(){
 let hash=decodeURIComponent(location.hash.slice(1)),bytes=Uint8Array.fromBase64?Uint8Array.fromBase64(window.modelR03):Uint8Array.from(atob(window.modelR03),x=>x.charCodeAt(0));window.modelR03=null
 let data=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 $('info').textContent='Pripremam prostorije…'
 model=(await new GLTFLoader().parseAsync(data,'')).scene
 let lights=[]
 for(let group of model.children)group.traverse(o=>{
 if(o.isLight)lights.push(o)
 if(!o.isMesh)return
 o.geometry.computeBoundingBox();let b=o.geometry.boundingBox,y=(b.max.y+b.min.y)/2
 o.userData.level=/^0[0-3]/.test(group.name)?Number(group.name[1]):y<2.66?0:y<5.4?1:2
 if(/^Ploča_plaster/.test(o.name))o.userData.level=Math.round((b.max.y+.02)/2.75)
 let m=o.material
 if(m.transparent){m.depthWrite=false;m.side=T.FrontSide}
 o.castShadow=!m.transparent;o.receiveShadow=true
 })
 lights.forEach(o=>o.removeFromParent())
 scene.add(model);pose(Math.max(0,views.findIndex(v=>v[0]===(hash||'Kupaonica'))))
 if(/^etaža[0-3]$/.test(hash))level(+hash.at(-1))
 if(hash==='Tlocrt')$('plan').click()
 frame(0);$('info').hidden=true
}
load().catch(e=>{$('info').textContent='Ne mogu učitati model. Provjeri datoteku R03_model.js.';console.error(e)})
