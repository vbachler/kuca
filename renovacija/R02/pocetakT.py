from pathlib import Path
src=Path('tmview.py').read_text(encoding="utf-8-sig").replace("R02_Kamere.tm","R02_Obilazak_4K.tm").replace("R02_Obilazak.tm","TerakotaMediji.tm").replace("setup('Stol')","setup('Salon')")
exec(src)

