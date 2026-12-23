import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
const $=id=>document.getElementById(id),info=$('info'),scene=new T.Scene(),camera=new T.PerspectiveCamera(71,1,.035,220),r=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'}),el=r.domElement
document.body.append(el)
function size(){camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();r.setPixelRatio(Math.min(1.3,devicePixelRatio));r.setSize(innerWidth,innerHeight)}
size();onresize=size
scene.background=new T.Color(0xb9d8e9);scene.fog=new T.FogExp2(0xd0dfeb,.010)
r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=.86
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.shadowMap.autoUpdate=false
const sun=new T.DirectionalLight(0xffebce,3.05)
sun.position.set(1.7,20,16);sun.target.position.set(2,1,1)
sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);Object.assign(sun.shadow.camera,{left:-14,right:14,top:14,bottom:-14,near:.1,far:65});sun.shadow.camera.updateProjectionMatrix();sun.shadow.normalBias=.012;sun.shadow.bias=-.00015
scene.add(sun,sun.target,new T.HemisphereLight(0xfffaff,0xd7bda0,1.42))
const lamps=[],emitters=new Map()
$('lum').oninput=e=>{r.toneMappingExposure=+e.target.value;dirty=true}
$('on').onclick=()=>{let on=$('on').classList.toggle('active');lamps.forEach(o=>o.visible=on);emitters.forEach((v,m)=>m.emissiveIntensity=on?v:0);dirty=true}
for(const [x,y,z,p] of [[1.70,3.35,-2.18,1.5],[1.88,2.8,-6.17,.95],[4.64,2.64,-6.06,.53],[5.41,3.33,-6.17,1.85],[6.58,2.52,-6.1,.22]]){let lamp=new T.PointLight(0xffe6c6,p,4,1.8);lamp.position.set(x,y,z);lamps.push(lamp);scene.add(lamp)}
const choices={'Indukcija':[5.92,2.89,-5.15,4.62,2.14,-6.06],'Kuhinja':[3.12,2.675,-6.04,6.35,2.315,-6.07],'Boravak':[3.43,2.665,-4.02,1.83,2.215,-1.86],'Stol':[3.65,2.725,-4.55,1.7,2.275,-6.2],'Prema vrtu':[2.9,2.7,-4.83,2.9,2.41,.2],'Šank':[6.1,2.755,-7.36,2.48,2.225,-5.71],'Terasa':[2.23,2.7,4.76,2.4,2.64,.38],'Zimski vrt':[3.39,2.6,1.82,1.18,1.95,.87],'Otok':[3.16,2.705,-4.59,5.4,2.275,-6.16],'Kauč':[3.67,2.575,-1.95,1.49,1.825,-3.31],'Prijelaz':[3.55,2.685,-5.39,1.73,2.105,-3.21],'Garaža':[9,1.71,12.63,2.4,2.95,1.2],'Mlin':[-2.95,1.1,18.02,2.4,2.95,1.2],}
let yaw=0,pitch=0,walk=0,offset=0,dirty=true,keys={},trees=[],ground=[]
const pos=camera.position,buttons=[]
function jump(i){stop();let [x,y,z,a,b,c]=Object.values(choices)[i];pos.set(x,y,z);yaw=Math.atan2(a-x,c-z);pitch=Math.atan2(b-y,Math.hypot(a-x,c-z));offset=0;dirty=true;buttons[i].className='active'}
function stop(){walk=0;$('go').textContent='▶ Prošetaj';buttons.forEach(b=>b.className='')}
Object.keys(choices).forEach((name,i)=>{const a=document.createElement('button');buttons.push(a);a.textContent=name;a.onclick=()=>jump(i);$('views').append(a)})
$('go').onclick=()=>{if(walk)return stop();jump(4);walk=1;$('go').textContent='Ⅱ Zaustavi'}
$('tree').onclick=()=>{const v=$('tree').classList.toggle('active');trees.forEach(o=>o.visible=v);dirty=r.shadowMap.needsUpdate=true}
onkeydown=e=>{let k=e.key.toLowerCase();if(k==="0")return jump(9);if(+k>0&&+k<=9)return jump(+k-1);keys[k]=true;if(walk)stop()}
onkeyup=e=>keys[e.key.toLowerCase()]=false;onblur=()=>keys={}
document.querySelectorAll('[data-k]').forEach(a=>{a.onpointerdown=e=>{stop();a.setPointerCapture(e.pointerId);keys[a.dataset.k]=true};a.onlostpointercapture=()=>keys[a.dataset.k]=false})
el.onpointerdown=e=>{stop();el.setPointerCapture(e.pointerId)}
el.onpointermove=e=>{if(el.hasPointerCapture(e.pointerId)){yaw-=e.movementX*.004;pitch=T.MathUtils.clamp(pitch-e.movementY*.004,-1.5,1.5);dirty=true}}
const ray=new T.Raycaster(new T.Vector3(),new T.Vector3(0,-1,0),0,20)
function floor(x,z){if(x>0&&x<9.94&&z>=-8.06&&z<0||x>0&&x<5.6&&z>=0&&z<5)return 1.115
 ray.ray.origin.set(x,1.47,z);return ray.intersectObjects(ground,false)[0]?.point.y??.05}
let last=0
function frame(t){let dt=Math.min(.09,(t-last)/1000);last=t
let v=dt*(keys.shift?4.5:1.55),f=(!!(keys.w||keys.arrowup)-!!(keys.s||keys.arrowdown))*v,h=(!!(keys.d||keys.arrowright)-!!(keys.a||keys.arrowleft))*v,u=(!!keys.e-!!keys.q)*v
if(walk){pos.z+=dt*.94;dirty=true;if(pos.z>=4.07)stop()}
if(f||h||u){stop();pos.x+=Math.sin(yaw)*f-Math.cos(yaw)*h;pos.z+=Math.cos(yaw)*f+Math.sin(yaw)*h;offset+=u;pos.y=T.MathUtils.lerp(pos.y,floor(pos.x,pos.z)+1.58+offset,1-Math.exp(-dt*12));dirty=true}
if(dirty){camera.rotation.set(pitch,Math.PI+yaw,0,'YXZ');let a=(225.79-yaw*180/Math.PI)%360;a=(a+360)%360;$('az').textContent=['S','SI','I','JI','J','JZ','Z','SZ'][Math.round(a/45)%8]+' '+Math.round(a)%360+'°';r.render(scene,camera);dirty=false}
requestAnimationFrame(frame)}
onresize=()=>{size();dirty=true}
async function load(){
const response=await fetch('imanje.bin')
if(!response.ok)throw Error('HTTP '+response.status)
let bytes=0,total=+response.headers.get('Content-Length')||34704235
let stream=response.body.pipeThrough(new TransformStream({transform(block,ctrl){
bytes+=block.length;info.textContent='Učitavam imanje · '+Math.min(100,Math.floor(100*bytes/total))+' %';ctrl.enqueue(block)
}})).pipeThrough(new DecompressionStream('gzip'))
const data=new Uint8Array(await new Response(stream).arrayBuffer())
info.textContent='Pripremam materijale i sjene…'
const gl=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(data.buffer,'');scene.add(gl.scene)
gl.scene.traverse(o=>{if(o.name.match(/^Park(Lipa|Listanje)/))trees.push(o);if(!o.isMesh)return
const m=o.material
if(m.name.includes('Optimyst')){m.depthWrite=false;m.transparent=true}
if(m.name.startsWith('E_prozirno')){m.opacity=.045;m.depthWrite=false}
if(m.emissiveIntensity&&m.emissive?.getHex()&&!emitters.has(m)){m.emissiveIntensity=Math.min(.85,m.emissiveIntensity);emitters.set(m,m.emissiveIntensity)}
o.receiveShadow=true;o.castShadow=!o.material.transparent
if(/^(Vrt_Trava|Park37_Vrt_(Put|Trava)|Azuro_|Kamen_143|Terrace_)/.test(o.name))ground.push(o)})
lamps.forEach(o=>o.visible=$('on').classList.contains('active'));jump(10);r.shadowMap.needsUpdate=true;frame(0);info.remove()}
load().catch(e=>{info.textContent='Učitavanje nije uspjelo · '+e;console.error(e)})




