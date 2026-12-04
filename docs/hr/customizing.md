# Tipke i boje

## Prečaci tipkovnice

*Mogućnosti > Konfiguracija > Prečaci tipkovnice* mijenja koja tipka što radi. Tipke su navedene po odjeljcima,
po jedan za svako mjesto na kojem djeluju: posvuda, upravitelj datoteka, uređivač, preglednik, dijaloški okviri i
tako dalje.

![Okvir Prečaci tipkovnice: odjeljci s lijeve strane, naredbe jednog od njih s tipkama i gumbi s desne](shots/key-bindings.svg)

Odaberite naredbu i pritisnite tipku koju želite za nju.

*Spremi* zapisuje cijeli skup u datoteku, a *Učitaj* je čita. Navigator dolazi s četiri skupa: svojim zadanim te
skupovima po uzoru na WordStar, DOS Navigator 1.51 i Emacs.

Prečaci se čuvaju u datoteci `keybindings.ini` u konfiguracijskoj mapi. Tipke koje pomiču pokazivač u popisima i
tekstu su nepromjenjive.

## Boje

*Mogućnosti > Boje* mijenja boje teme koja se upotrebljava.

![Okvir Boje: odabrana grupa Ploča datoteka, njezine stavke, boje prednjeg plana i pozadine, atributi i uzorak teksta](shots/colors.svg)

- *Grupa* i *Stavka* biraju što obojiti.
- *Prednji plan* i *Pozadina* biraju među šesnaest boja; retci uz njih primaju bilo koju boju, kao naziv ili kao
  `#rrggbb`.
- Pet okvira postavlja podebljano, prigušeno, kurziv, podcrtano i obrnuto. Okvir s oznakom `?` ostavlja atribut
  onakvim kakvim ga stavka nasljeđuje.

Zaslon prati dok mijenjate. *OK* zadržava promjene za ovu temu; *Odustani* vraća sve.

*Spremi paletu* sprema boje kao vlastitu temu, koju `--theme` i *Učitaj paletu* zatim pronalaze. *Učitaj paletu*
preuzima boje druge teme.

Za drugu temu pokrenite Navigator s `--theme NAME`; `--list-themes` navodi ih.
