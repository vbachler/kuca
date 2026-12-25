# Kuća · Maslinik

[Odabir verzije](https://vbachler.github.io/kuca/)

| Verzija | Obilazak | Usporedba rendera | Izvještaj |
| --- | --- | --- | --- |
| R16 · Cijela kuća i atelje | [3D](https://vbachler.github.io/kuca-r16-atelje/) | [59 rendera u 4K](https://vbachler.github.io/kuca-r16-atelje/galerija.html) | [PDF](https://vbachler.github.io/kuca-r16-atelje/R16.pdf) |
| R16 · Otvoreni prolaz | [3D](https://vbachler.github.io/kuca/renovacija/R16/) | [10 rendera](renovacija/R16/Galerija.html) | [Tlocrt](renovacija/R16/nacrt.svg) |
| R11 · Eksterijer | [3D](renovacija/R11/R11_3D.html) | [Usporedba](renovacija/R11/Usporedba.html) | [PDF](renovacija/R11/report/R11_Eksterijer.pdf) |
| R03 · Spojena kupaonica | [3D](https://vbachler.github.io/kuca/renovacija/R03/R03_3D.html) | [8 pogleda](https://vbachler.github.io/kuca/renovacija/R03/R03_Kupaonica.html) | [PDF](https://vbachler.github.io/kuca/renovacija/R03/output/pdf/R03_Kupaonica.pdf) |
| R02 · Terakota i maslina | [3D](https://vbachler.github.io/kuca/renovacija/R02/R02_3D.html) | [45 pogleda](https://vbachler.github.io/kuca/renovacija/R02/R02_Terakota.html) | [PDF](https://vbachler.github.io/kuca/renovacija/R02/output/pdf/R02_Terakota_pregled.pdf) |

R03 sadrži cijelu kuću iz R02 s novom kupaonicom i prilagođenom garderobom na prvom katu. U 3D prikazu odaberi **Mjere** za [tlocrt](renovacija/R03/Tlocrt.svg) ili **Izvuci košare** za provjeru prolaza. U petom kadru Blender prikazuje izvučenu donju košaru, a Twinmotion obje zatvorene.

## Kretanje

- Povuci mišem za promjenu smjera pogleda. Tipke WASD pomiču kameru, a Q i E mijenjaju visinu.
- Odaberi prizemlje, prvi kat ili tavan za pregled odozgo. Tipke sa strelicama vode kroz spremljene položaje kamere.
- Galerija uspoređuje Blender Cycles u Full HD rezoluciji i Twinmotion Path Tracer u 4K. U R03 su za brzi pregled pripremljene manje slike. Poveznice otvaraju izvorne PNG datoteke.

## Lokalni pregled

Za R16 pokreni `python -m http.server 8000` u korijenu projekta i otvori http://localhost:8000/renovacija/R16/ u modernom pregledniku. Model koristi Meshopt i gzip.

Za R02 i R03 nakon preuzimanja repozitorija otvori index.html u Chromeu ili Edgeu. HTML i pripadajuće JS datoteke moraju ostati zajedno. Preglednik koristi Three.js 0.170.0. Datoteka modela sadrži gzip-komprimirani GLB u Base64 formatu.

Python skripte u mapi R02 dokumentiraju ranije faze izrade i ovise o lokalnim datotekama. Fotografije, videozapisi i izvorni arhitektonski nacrti ostaju u privatnoj lokalnoj arhivi.
