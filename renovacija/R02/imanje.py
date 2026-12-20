from pathlib import Path
src=Path('../Eksterijer/serija38.py').read_text(encoding="utf-8-sig")
exec(src[:src.index('cams=[')])
exec(Path('../Eksterijer/ton38.py').read_text(encoding="utf-8-sig"))
cams=[('Kuhinja',(4.295,4.745,1.58),(.82,6.12,1.12),22,.57),('Blagovaonica',(6.73,4.55,1.66),(4.34,6.44,1.06),17,.45),('Boravak',(3.855,.64,1.521),(1.376,3.015,.926),20,.81),('Dnevna',(1.051,3.175,1.28),(3.557,1.74,1.084),18,.42),('Otok',(3.86,7.37,1.64),(1.68,6.053,1.135),21,.53),('Vrt',(3.8,-4.76,1.43),(2.91,.1,1.28),18,.15),('Prozori',(6.54,4.69,4.27),(5.16,7.85,4.02),20,2.1)]
lightset=b.data.collections.new('Dopunsko svjetlo za pregled');s.collection.children.link(lightset)
for i,(x,y,z,power) in enumerate([(2.3,5.85,2.54,44),(5.2,5.96,2.54,31),(2.14,1.98,2.54,15),(2.06,5.71,5.29,47),(1.6,3.13,5.29,18),(1.7,1.14,5.29,10),(4.55,3.59,5.29,12),(8.32,5.27,2.54,15)]):
 lamp=b.data.lights.new('Ispuna '+str(i),'AREA');lamp.energy=power;lamp.size=1.35;lamp.color=(1,.927,.817)
 o=b.data.objects.new(lamp.name,lamp);lightset.objects.link(o);o.location=(x,y,z)
for o in lightset.objects:
 if o.location.z<2.6:o.data.energy*=.74
s.frame_start=1;s.frame_end=len(cams)
for i,(n,eye,at,f,e) in enumerate(cams,1):
 c=cam.copy();c.data=cam.data.copy();c.name=n;s.collection.objects.link(c)
 c.data.type='PERSP';c.data.clip_start=.025;c.data.lens=f;c.location=eye;c.rotation_euler=(Vector(at)-c.location).to_track_quat('-Z','Y').to_euler()
 s.timeline_markers.new(n,frame=i).camera=c
 s.view_settings.exposure=e;s.keyframe_insert(data_path='view_settings.exposure',frame=i)
s.frame_set(1)
s.render.resolution_x=1440;s.render.resolution_y=900;s.cycles.samples=24
b.context.preferences.filepaths.save_version=0
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(Path('Imanje_R02.blend').resolve()))
s.render.resolution_x=1440;s.render.resolution_y=900;s.cycles.samples=24;s.cycles.adaptive_threshold=.016;s.render.threads_mode='FIXED';s.render.threads=9
for i,(name,*_) in enumerate(cams,1):
 s.frame_set(i);s.render.filepath=str(Path(name+'.png').resolve());b.ops.render.render(write_still=True)


