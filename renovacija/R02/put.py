from pathlib import Path
import bpy as b, sys, json, math
from mathutils import Vector
s=b.context.scene
def camsfrom(file):
 src=Path(file+'.py').read_text(encoding='utf-8-sig').rsplit('cams=[',1)[1]
 return eval('['+src.split(')]',1)[0]+')]')
cams={a:(p,t,f,e) for file in ('scene','vizM','kadriS') for a,p,t,f,e in camsfrom(file)}
cams.update({
'Hod':((8.124,3.825,1.58),(3.069,3.648,1.37),20,.6),
'Van':((2.264,3.486,1.52),(3.133,-1.34,1.18),19,.12),
'Izlaz':((3.21,.86,1.58),(2.84,-2.62,1.16),19,.09),
'Prema':((2.477,.892,1.57),(5.4,.761,1.48),19,.33),
'Uspon':((4.144,.79,1.56),(6.33,.79,1.85),16,.53),
'Zavoj':((6.352,.727,2.911),(6.377,3.69,3.49),15,.41),
'Kat':((6.42,3.277,4.27),(3.023,3.704,4.046),16,.69),
'Silazak':((6.415,3.69,4.24),(6.373,1.081,1.783),16,.56),
'Natrag':((6.523,.819,2.855),(3.65,.772,.909),16,.29),
'IzKup':((1.02,1.202,4.29),(3.624,2.78,4.085),18,.57),
'IzTus':((3.703,.63,4.269),(3.302,2.987,4.12),16,.56),
'IzSobe':((1.307,6.53,4.22),(4.221,4.009,3.92),19,.62),
'IzBora':((1.143,1.472,1.43),(4.425,4.725,1.233),18,.41),
'Balkon':((7.843,3.731,4.29),(7.952,.31,3.89),18,.36),
'Prozor':((2.321,1.721,4.27),(2.118,-1.221,3.97),17,.04),
'Vani':((8.752,7.553,1.549),(8.127,3.616,1.224),17,.55)})
cams.update({
'Kupanje':((2.721,.545,4.139),(.661,1.18,3.876),16,.42),
'IzKup':((2.276,.61,4.212),(1.515,2.79,3.911),17,.38),
'IzTus':((3.522,1.38,4.241),(3.62,3.627,4.023),16,.43),
'IzSobe':((2.701,6.544,4.241),(3.718,3.84,3.872),18,.43),
'Balkon':((7.647,2.37,4.237),(8.27,.484,3.878),17,.12),
'Izlaz':((3.218,.079,1.512),(1.625,-2.62,1.146),17,.02),
'Suho':((5.332,2.469,1.482),(5.128,1.344,.964),13,.48),
'Spust':((6.422,2.12,3.718),(6.09,.61,1.261),16,1.45),
'Preko':((3.693,3.584,4.264),(3.397,1.482,3.94),16,.37),
'Umivaonik':((3.43,1.426,4.21),(4.386,2.924,3.746),16,.4),
'Povratak':((4.748,.764,1.911),(2.085,1.962,1.254),18,.05)})
for n in ('Uspon','Zavoj','Natrag','Silazak'):cams[n]=(*cams[n][:3],cams[n][3]+1.2)
cams['Rub']=((5.95,-5.612,1.165),(2.56,-2.2,-.174),22,.1)
cams['Umivaonik']=((3.36,1.677,4.19),(4.44,2.369,3.8),15,.41)
cams['Toalet']=((5.06,2.991,1.55),(5.117,1.646,.991),12,.45)
order='Vani Ulaz Hod Ostava Ivar Skrinja Hrana Krumpir Toalet Stol Police Kuhinja Otok Prolaz Salon IzBora Van Izlaz Terasa Vrt Rub Prema Uspon Zavoj Kat Preko Umivaonik Kupanje Prozor IzKup Tus IzTus Ormar Soba IzSobe More Glina Rad Balkon Jasmin Silazak Spust Natrag Povratak Vecer'.split()
Path('flow.json').write_text(json.dumps({a:cams[a] for a in order}))
s.timeline_markers.clear();s.animation_data_clear();cam=s.camera
for o in s.objects:
 if o.get('part') in ('Vrata','Vrata tavana','Cijev panta sobnih vrata'):o.hide_render=True
test='test' in sys.argv
s.render.engine='CYCLES';s.render.use_persistent_data=True;s.cycles.samples=3 if test else 32;s.cycles.use_denoising=True
s.render.resolution_x,s.render.resolution_y=(480,270) if test else (3840,2160)
if 'hd' in sys.argv and not test:s.render.resolution_x,s.render.resolution_y=1920,1080;s.cycles.samples=32;s.cycles.adaptive_threshold=.055
s.render.threads_mode='FIXED';s.render.threads=16
s.cycles.device='CPU'
if 'gpu' in sys.argv:
 gpu=b.context.preferences.addons['cycles'].preferences;gpu.compute_device_type='OPTIX';gpu.get_devices()
 for d in gpu.devices:d.use=d.type=='OPTIX'
 s.cycles.device='GPU'
D=Path('probeT' if test else ('Put' if 'hd' in sys.argv else 'Cycles4K'));D.mkdir(exist_ok=True)
for i,n in enumerate(order,1):
 if 'only' in sys.argv and n not in sys.argv:continue
 if 'skip' in sys.argv and (D/(n+'.png')).exists():continue
 if 'new' in sys.argv and Path('S02'+n+'.png').exists():continue
 p,t,f,e=cams[n];cam.location=p;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=f;s.view_settings.exposure=e
 if n=='Vecer':
  s.world.node_tree.nodes['Background'].inputs[1].default_value=.018
  for o in s.objects:
   if o.type=='LIGHT' and o.data.type!='POINT':o.data.energy*=.016
 s.render.filepath=str((D/(n+'.png')).resolve());b.ops.render.render(write_still=True)






