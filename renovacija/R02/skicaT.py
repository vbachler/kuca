from pathlib import Path
src=Path('izvjestajT.py').read_text(encoding="utf-8-sig").replace("Terakota4K","PokusT").replace("exec(src)", """src=src.replace("Path('Obilazak/", "Path('probeT/'+n+'.png'),Path('Obilazak/").replace("tmp/pdfs/skica.pdf","tmp/pdfs/skicaT.pdf")
exec(src)""")
exec(src)
