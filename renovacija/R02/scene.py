from pathlib import Path
import sys
original=Path('imanje.py').read_text(encoding='utf-8-sig')
exec(original[:original.index('cams=[(')])
cams=[
('Salon',(4.039,.592,1.426),(1.171,2.966,1.033),22,.57),
('Objed',(3.032,4.52,1.39),(5.281,6.476,1.255),19,.58),
('Kuhinja',(5.957,4.676,1.53),(1.063,6.233,1.184),25,.61),
('Ulaz',(8.296,7.648,1.534),(8.165,4.078,1.097),16,.85),
('Servis',(7.449,2.727,1.497),(8.989,.94,1.117),16,1.06),
('Toalet',(5.519,1.498,1.542),(4.987,2.22,1.058),11,.42),
('Vrt',(4.474,-2.899,1.476),(1.546,-1.34,.864),25,.21),
('Apartman',(3.707,4.515,4.165),(.782,6.105,3.811),19,.71),
('Ormar',(1.676,4.688,4.185),(1.659,2.586,3.933),15,.93),
('Plava',(4.617,4.567,4.158),(5.626,6.981,3.792),17,.9),
('Oker',(7.579,3.359,4.231),(8.49,6.779,3.87),20,.81),
('Rad',(7.395,5.691,4.07),(9.369,6.977,3.98),24,.97),
('Kupanje',(2.881,.492,4.213),(.598,1.381,3.922),19,.62),
('Tus',(3.441,2.627,4.286),(4.048,.85,3.953),14,.6),
('Lodja',(7.406,2.381,4.271),(8.927,1.226,3.545),15,.38),
('Pogled',(4.279,-3.577,1.465),(1.934,-.101,1.203),20,.16),
('Detalj',(2.716,6.047,4.079),(.538,7.043,3.779),43,.54),
('Prolaz',(1.118,1.211,1.406),(3.776,5.983,1.193),24,.64)]
tail=original[original.index('lightset='):].replace('(8.32,5.27,2.54,15)','(8.32,5.27,2.54,31),(8.353,1.58,2.531,28),(5.131,2.21,2.52,23),(5.63,6.14,5.263,33),(8.41,5.86,5.273,32),(3.767,1.881,5.27,23),(8.38,3.664,5.29,11)').replace('Imanje_R02','Imanje_Interijer').replace('1440','1920').replace('900','1200').replace('samples=24','samples=32')
exec(tail[:tail.index('b.ops.file.pack_all()')])
if 'test' in sys.argv:
 s.render.resolution_x=576;s.render.resolution_y=360;s.cycles.samples=4;pref='t'
else:
 s.cycles.adaptive_threshold=.016;pref='F'
 b.ops.file.pack_all()
 b.ops.wm.save_as_mainfile(filepath=str(Path('Imanje_Interijer.blend').resolve()))
s.render.threads_mode='FIXED';s.render.threads=9
for i,(name,*_) in enumerate(cams,1):
 if 'only' in sys.argv and name not in sys.argv:continue
 if 'skip' in sys.argv and Path(pref+name+'.png').exists():continue
 s.frame_set(i);s.render.filepath=str(Path(pref+name+'.png').resolve());b.ops.render.render(write_still=True)

