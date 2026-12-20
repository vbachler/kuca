from pathlib import Path
import bpy as b,json
from mathutils import Vector
s=b.context.scene
s.timeline_markers.clear();s.animation_data_clear()
a=json.loads(Path('flow.json').read_text())
s.frame_start=1;s.frame_end=len(a)
col=b.data.collections.new('Obilazak R02');s.collection.children.link(col)
for i,(n,(p,t,l,e)) in enumerate(a.items(),1):
 name=f'{i:02d} {n}'
 cam=b.data.cameras.new(name);cam.lens=l;cam.clip_start=.025;cam.display_size=.077
 ob=b.data.objects.new(name,cam);col.objects.link(ob)
 ob.location=p;ob.rotation_euler=(Vector(t)-ob.location).to_track_quat('-Z','Y').to_euler()
 m=s.timeline_markers.new(name,frame=i);m.camera=ob
 s.view_settings.exposure=e;s.view_settings.keyframe_insert('exposure',frame=i)
 if i==15:s.camera=ob
s.frame_set(15)
s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.resolution_percentage=100
s.render.filepath="//Put/"
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(Path('R02_Terakota.blend').resolve()))
