cams=[
 ('Krumpir',(8.717,1.75,1.196),(8.085,.639,.432),33,.43),
 ('Ostava',(7.88,2.857,1.495),(8.382,.56,1.117),16,.71),
 ('Ivar',(8.793,2.37,1.452),(7.528,1.052,1.187),17,.81),
 ('Skrinja',(7.541,.708,1.485),(9.396,1.591,1.042),19,.67),
 ('Hrana',(8.569,1.482,1.174),(7.51,1.301,.944),26,.48),
 ('Kuhinja',(4.271,4.712,1.481),(.628,6.135,1.214),22,.57),
 ('Otok',(4.898,6.798,1.381),(1.671,5.973,1.135),25,.56),
 ('Stol',(3.29,7.503,1.441),(5.716,5.346,1.231),21,.42),
 ('Police',(5.452,5.698,1.669),(5.533,4.382,1.719),18,.035),
 ('Ulaz',(8.928,5.153,1.522),(7.229,5.804,1.17),19,.66),
 ('Vecer',(3.393,7.376,1.5),(5.671,5.136,1.291),21,-.68)]
src=Path('vizM.py').read_text(encoding='utf-8-sig')
s.timeline_markers.clear();s.animation_data_clear();cam=s.camera
import textwrap
exec(textwrap.dedent(src[src.index(' s.frame_start'):src.index(' else:b.ops.wm.save_as_mainfile')]).replace('samples=24','samples=32').replace('1728','1760').replace('1080','1100'))
if not 'test' in sys.argv and 'pack' in sys.argv:
 b.ops.wm.save_as_mainfile(filepath=str(Path('Imanje_Spiza.blend').resolve()),compress=True)
for i,(name,*_) in enumerate(cams,1):
 if 'only' in sys.argv and name not in sys.argv:continue
 s.frame_set(i)
 if name=='Vecer':
  s.world.node_tree.nodes['Background'].inputs[1].default_value=.018
  for o in s.objects:
   if o.type=='LIGHT' and o.data.type!='POINT':o.data.energy*=.016
 s.render.filepath=str(Path(('sTest' if 'test' in sys.argv else 'S02')+name+'.png').resolve());b.ops.render.render(write_still=True)
