b.context.preferences.filepaths.save_version=0
if full:
 s.timeline_markers.clear();s.animation_data_clear();cam=s.camera
 cams=[
 ('Kuhinja',(4.399,4.637,1.53),(.67,6.158,1.273),22,.57),
 ('Fronta',(3.627,6.217,1.298),(.438,6.132,1.326),24,.56),
 ('Ulaz',(8.611,7.642,1.506),(8.012,4.576,1.22),16,.74),
 ('Cipele',(8.902,5.384,1.376),(7.231,6.311,1.011),19,.64),
 ('Ostava',(7.843,2.872,1.542),(8.663,.591,1.046),15,.93),
 ('Suho',(5.305,2.895,1.365),(5.078,1.487,1.114),14,.84),
 ('Vrt',(4.731,-2.675,1.471),(1.835,-1.536,.612),18,.25),
 ('Terasa',(3.911,-3.645,1.479),(2.024,-.425,.947),21,.08),
 ('Zid',(7.419,2.352,4.152),(9.114,1.231,3.728),16,.48),
 ('Jasmin',(7.754,.416,3.908),(9.432,1.566,3.721),22,.41),
 ('Soba',(3.877,4.681,4.163),(.893,6.134,3.823),19,.68),
 ('Lan',(2.98,5.412,3.766),(.615,6.723,3.588),41,.59),
 ('More',(4.601,4.528,4.181),(5.463,6.977,3.81),17,.81),
 ('Glina',(7.62,3.51,4.132),(8.327,6.913,3.76),20,.79)]
 s.frame_start=1;s.frame_end=len(cams)
 from mathutils import Vector
 for i,(name,eye,at,f,e) in enumerate(cams,1):
  c=cam.copy();c.data=cam.data.copy();c.name='M '+name;s.collection.objects.link(c);c.data.lens=f;c.location=eye;c.rotation_euler=(Vector(at)-c.location).to_track_quat('-Z','Y').to_euler()
  s.timeline_markers.new(name,frame=i).camera=c;s.view_settings.exposure=e;s.keyframe_insert(data_path='view_settings.exposure',frame=i)
 s.frame_set(1)
 gpu=b.context.preferences.addons['cycles'].preferences;gpu.compute_device_type='OPTIX';gpu.get_devices()
 for d in gpu.devices:d.use=d.type=='OPTIX'
 s.cycles.device='GPU';s.render.use_persistent_data=True;s.render.threads_mode='FIXED';s.render.threads=9
 s.cycles.samples=24;s.render.resolution_x=1728;s.render.resolution_y=1080
 if 'test' in sys.argv:s.cycles.samples=4;s.render.resolution_x=560;s.render.resolution_y=350
 else:b.ops.wm.save_as_mainfile(filepath=str(Path('Imanje_Maslinik.blend').resolve()))
 for i,(name,*_) in enumerate(cams,1):
  s.frame_set(i);s.render.filepath=str(Path(('mtest' if 'test' in sys.argv else 'M')+name+'.png').resolve());b.ops.render.render(write_still=True)
else:b.ops.wm.save_as_mainfile(filepath=str(Path('Kuca_Maslinik.blend').resolve()))

