c.bookmarkPage('p1');c.addOutlineEntry('Kuća uz mlin','p1');rect(0,0,W,H,ink)
pic('Salon',322,0,638,600)
txt(31,548,'VRAPČE      /      R02','B',12,light)
txt(31,356,'Kuća','S',58,cream);txt(31,297,'uz mlin','I',58,cream)
txt(33,239,'Interijer i terase','R',20,cream)
for j,color in enumerate(['#848975','#d7bb96','#ab5c3c','#405f65']):rect(34+32*j,139,27,6,color)
txt(33,55,'Studija uređenja    /    19. 12. 2026.','R',12,light)
c.showPage()
plan(0,'Prizemlje',[
('01     Ulaz i servis','Visoki ormari prate desni zid. Nasuprot su klupa, kukice i ogledalo. U praonici je radna ploha ispod prozora.'),
('02     Dnevni prostor','Kuhinjski otok ima tri sjedeća mjesta. Ovalni stol za šestero ostavlja slobodan prolaz prema boravku.'),
('03     Terasa uz vrt','Stol je pomaknut ulijevo gledano na tlocrtu. Desna strana terase ostaje slobodna za izlazak u vrt.')])
g='PRIZEMLJE';u='PRVI KAT'
scene('Ulaz','Mjesto za odlaganje',g,'Letvice od hrasta štite zid iza klupe. Zatvorene fronte u boji kadulje povezuju dva dijela ulaza.','#848975')
duo('Servis','Toalet','Praonica i mali WC',g,'Perilica i sušilica zauzimaju jedan stupac uz visoki ormar. Ploha ispod prozora ostaje slobodna za slaganje rublja.','Plitki ormarić nosi mali umivaonik. Okruglo ogledalo i slavina u tonu bronce ponavljaju detalje iz kupaonice na katu.')
scene('Kuhinja','Kuhinja s otokom',g,'Dvije opalne visilice osvjetljavaju otok. Tamni okvir prozora ponavlja boju ugradbenih uređaja.','#405f65')
scene('Objed','Za istim stolom',g,'Pet kugli na različitim visinama prati uzdužnu os stola. Boja vaze vraća se na slici uz prozor.','#ab5c3c')
scene('Salon','Boravak uz vrt',g,'Iznad sofe je širok pejzaž u bojama gline i masline. Podna svjetiljka uz sofu osvjetljava kutak za čitanje.','#848975')
scene('Vrt','Doručak na terasi','VRTNA TERASA','Letvičasti stol od 190 × 90 cm prima šest stolica. Za izvedbu treba odabrati drvo i presvlake otporne na vlagu.','#98613f')
duo('Pogled','Prolaz','Od vrta do kuhinje','PRIZEMLJE     /     DVA POGLEDA','Stol je uz lijevi dio ostakljene stijene. Na drugoj strani dvije posude s biljem označavaju rub terase.','Iz boravka se kroz široki otvor vide kuhinjski otok i blagovaonica. Rasvjeta iznad stola razlikuje ta dva mjesta za okupljanje.')
plan(1,'Prvi kat',[
('01     Glavna soba','Krevet 190 × 210 cm prati lijevi zid. U podnožju je tapecirana klupa, a iza pregrade dva reda garderobnih ormara.'),
('02     Dvije manje sobe','Obje imaju krevet 100 × 210 cm. Stolovi dubine 60 cm zauzimaju 145 cm u srednjoj i 160 cm u sobi uz balkon.'),
('03     Kupaonica i balkon','Dva umivaonika su u široj zoni kupaonice. Tuš je uz prozor. Balkon ima klupu duljine dva metra i niski stolić.')])
scene('Apartman','Maslina i lan',u,'Tapecirano uzglavlje čini pozadinu za slojeve svijetlog tekstila. Niske visilice oslobađaju plohe noćnih ormarića.','#6c7450')
duo('Detalj','Ormar','Od uzglavlja do garderobe',u,'Dvije visilice uokviruju grafiku iz iste serije kao u boravku. Brončani detalji ponavljaju se na ručkama garderobe.','Između dva niza ormara ostaje približno 148 cm prolaza. Kod narudžbe treba provjeriti širine krila i položaj dovratnika.')
scene('Plava','Plava soba',u,'Petrolej plava i nježnija siva razlikuju ovu sobu od susjedne. Otvorene police smještaju knjige iznad radne plohe.','#405f65')
duo('Oker','Rad','Soba s izlazom na balkon',u,'Prekrivač u boji terakote i svijetlo uzglavlje ističu krevet uz prozor. Niska klupa nastavlja liniju visokog ormara.','Stol završava uz prozor. Dnevno svjetlo dolazi sa strane, a mala stolna lampa ostavlja sredinu stola slobodnom.')
duo('Kupanje','Tus','Kupaonica u dvije cjeline',u,'Zajednička ploha spaja dva umivaonika. Ispod nje su široke ladice, a na zidu dva zasebna ogledala.','Fiksna staklena stijena odvaja tuš od WC-a. Prije izvedbe treba uskladiti pad poda, odvod, hidroizolaciju i otvaranje prozora.')
scene('Lodja','Balkon za dvoje','PRVI KAT     /     BALKON','Klupa s odvojenim jastucima prati bočni zid. Stolić od 55 × 100 cm ostavlja pristup vratima uz drugi rub balkona.','#848975')
page('Materijali i izvedba','ZAVRŠNE NAPOMENE')
pic('Prolaz',0,0,476,544)
txt(513,481,'Materijali i izvedba','S',30)
for j,(n,m) in enumerate(zip(['Lan','Hrast','Kadulja','Glina','Petrolej'],['#cfbda5','#b18458','#848975','#ac5c3c','#405f65'])):
 rect(514+82*j,398,73,43,m);txt(514+82*j,379,n,'R',11)
y=344
for head,body in [('Rasvjeta','Za visilice predlažem toplo bijelo svjetlo od 2700 K s prigušivanjem. Za radne plohe i ogledala odabrao bih 3000 K i CRI iznad 90.'),('Prije narudžbe','Provjeriti završne mjere niša, dimnjak u srednjoj sobi, otvaranje vrata te priključke u praonici i kupaonici. Prikazi su idejno rješenje.'),('Podloga','GRAĐEVINSKI RADOVI, listovi 21 i 22. Raspored slijedi odabranu varijantu. Materijali, svjetiljke i slike su prijedlog za R02. Prikazi su izrađeni u Blenderu, u pogonu Cycles.')]:
 txt(514,y,head,'B',13,rust);y=para(514,y-22,body,404,12.6)-23
c.showPage();c.save()

