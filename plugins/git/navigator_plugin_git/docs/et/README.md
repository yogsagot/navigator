# Git

Git-plugin toob giti Navigatorisse: iga faili oleku ja haru paneelidel ning PyCharmi git-tööriistad -- hoidla ajaloo
koos selle harudega, akna muudatuste indeksisse lisamiseks ja commit'imiseks ning harude kasti. See töötab hoidlaga,
milles aktiivne paneel on, ja käivitab ise käsu `git`, nii et vajab ainult paigaldatud giti.

| Käsk | Klahv | Mida avab |
|---|---|---|
| `Tööriistad > Pluginad > Git > Ajalugu` | `Ctrl+Shift+G` | [Ajalugu](#ajalugu) |
| `Tööriistad > Pluginad > Git > Commit...` | `Alt+Shift+G` | [Commit'i aken](#commiti-aken) |
| `Tööriistad > Pluginad > Git > Harud...` | `Ctrl+Shift+B` | [Harud](#harud) |

Klahv, mida juba kasutab mõni teine plugin või teie enda klahviseosed, jäetakse vabaks; `Valikud > Konfiguratsioon >
Klahviseosed` loetleb akende klahvid jaotistes *Giti ajalugu* ja *Git commit*. Väljaspool hoidlat on käsud hallid ja
menüü ütleb, miks. Paneeli faili kontekstimenüüs (jaotises *Pluginad*) on *Git: faili ajalugu*, mis avab ainult selle
faili Ajaloo.

## Ajalugu

Vasakul on harud: *Kõik harud*, välja võetud haru (*HEAD*), kohalikud, kaugharud kaughoidlate kaupa ja sildid.
`Enter` harul näitab selle ajalugu.

Paremal on commit'id, uusimad eespool, igaühel commit'ide graafik, sellel olevad harud ja sildid, teema, autor,
kuupäev ja lühike räsi. Trükitu läheb nende kohal olevale reale *Filter*, mis jätab alles commit'id, mille teemas,
autoris või räsis esineb iga trükitud sõna. Ajalugu loeb nii palju commit'e, kui ütleb `Valikud > Seaded > Git`
(alguses 1000).

Commit'ide all on kursori all olev commit (selle räsi, autor, kuupäev ja kogu teade) ning failid, mida see muutis.
`Enter` või `F3` failil näitab seda kõrvuti selle versiooniga enne commit'i.

| Klahv | Mida teeb |
|---|---|
| `Tab`, `Shift+Tab` | Liigub harude, commit'ide ja failide vahel |
| `Enter` | Harul näitab selle ajalugu; commit'il läheb selle failidele; failil näitab selle muudatusi |
| `F3` | Kursori all olev fail kõrvuti selle versiooniga enne commit'i |
| `Ctrl+A` | Kõigi harude ajalugu |
| `Ctrl+R` | Loeb hoidla uuesti |
| `Esc` | Sulgeb akna |

## Commit'i aken

Tööpuu muudatused jaotistes *Konfliktid*, *Indeksis*, *Muudatused* ja *Jälgimata*, iga fail tähega, mille paneelid
talle annavad: `M` muudetud, `A` lisatud, `D` kustutatud, `R` ümber nimetatud, `?` jälgimata, `U` konfliktis. Fail,
mida on muudetud nii indeksis kui ka pärast seda, on loetletud kaks korda.

| Klahv | Mida teeb |
|---|---|
| `Space`, `Ins` | Lisab kursori all oleva faili indeksisse või, kui see on indeksis, eemaldab selle sealt; grupi päisel kogu grupi. Konfliktis faili indeksisse lisamine märgib selle lahendatuks |
| `Gray +`, `Gray -` | Lisab kõik muudatused indeksisse, eemaldab kõik indeksist |
| `Enter`, `F3` | Fail kõrvuti selle teise versiooniga: indeksis olev fail HEAD-i omaga, teised indeksis olevaga |
| `F4` | Redigeerib faili |
| `Ctrl+Enter` | Teeb commit'i |
| `Ctrl+R` | Loeb tööpuu uuesti |

Kirjutage teade reale *Teade* või kogu teade Navigatori redaktoris nupuga *Teade...*: salvestage see seal ja aken
võtab selle tagasi. Märkige *Paranda*, et muuta viimast commit'i uue tegemise asemel; tühi teade täidetakse siis
viimase commit'i teatega. *Commit* on hall, kui indeksis pole midagi või teade puudub. *Tühista...* võtab pärast
küsimist tagasi kursori all oleva faili muudatused (või terve grupi omad, selle päisel); failid, mida git ei jälgi,
jäetakse puutumata.

Aken loeb tööpuu uuesti iga kord, kui Navigator salvestab faili või lõpetab kopeerimise, teisaldamise või kustutamise.

Teised pluginad saavad akna menüüsse *Git* lisada viise teate kirjutamiseks: assistant-plugina *Soovita teadet
(Assistent)...* kirjutab selle indeksis oleva põhjal.

## Harud

Harude kast: välja võetud haru on selle pealkiri, seejärel *Uus haru...*, *Lülitu sildile või versioonile...*,
kohalikud harud ja kaugharud. Haru valimine avab selle, mida sellega teha saab:

- *Lülitu* lülitub sellele. Kaugharu võetakse välja uue kohaliku haruna, mis seda jälgib.
- *Uus haru siit...* loob sealt algava haru ja lülitub sellele.
- *Ühenda praegusega* ühendab selle välja võetud haruga. Kui ühendamine peatub konfliktidel, ütleb seda kast:
  lahendage need, lisage failid Commit'i aknas indeksisse ja tehke commit.
- *Nimeta ümber...* nimetab kohaliku haru ümber.
- *Kustuta* kustutab kohaliku haru pärast küsimist. Haru, mille commit'e pole üheski teises harus, kustutatakse alles
  pärast teist küsimust.

Kui git keeldub (näiteks tööpuu muudatuste tõttu, mille väljavõtmine üle kirjutaks), näidatakse tema enda teadet.
Pärast iga muudatust loevad paneelid ja plugina avatud aknad hoidla uuesti.

## Olek paneelidel

Giti tööpuus lõpeb iga fail ja kataloog, mida paneel loetleb, tähega `Valikud > Värvid` kirjete *VCS* värvides:

| Täht | Tähendus |
|---|---|
| `M` | Muudetud |
| `A` | Lisatud (indeksis) |
| `D` | Kustutatud |
| `R` | Ümber nimetatud või kopeeritud |
| `?` | Jälgimata |
| `!` | Eiratud |
| `U` | Ühendamata: lahendamist vajav konflikt |

Kataloog saab tugevaima tähe sellest, mis tema all on muutunud (`U`, siis `M`, `D`, `R`, `A`, `?`); eiratud fail ei
ütle oma kataloogi kohta midagi. Paneeli pealkiri nimetab haru ja seda, kui palju see on oma ülesvoolu harust ees ja
maas (`main ↑2↓1`; lahutatud HEAD näitab oma commit'i), ning pealkirja vihje ütleb sama sõnadega. Haru annab ruumi
enne, kui tee lõigataks lugemiseks liiga lühikeseks.

Giti loetakse pärast iga loetelu plugina enda lõimes, nii et aeglane `git status` ei pea paneeli kunagi kinni. Kui
*Paneelide autovärskendus* on sees (`Valikud > Failihaldur > Seadistus`), on väljaspool Navigatori tehtud `git add` või
`git commit` kohe näha. Loetakse ainult kohalikku ketast, mitte kunagi arhiivi ega loetelu *Otsi:*.

## Seaded

`Valikud > Seaded > Git`:

| Seade | Mida teeb |
|---|---|
| *Commit'e korraga loetakse* | Mitu commit'i Ajalugu loeb |
| *Joonista commit'ide graafik* | Graafik teemade kõrval |
| *Ava ajalugu kõigi harudega* | Ajalugu algab kõigi harude ajaloost, muidu välja võetud harust |
| *Giti olek* | Iga faili täht ja haru paneelidel ([Olek paneelidel](#olek-paneelidel)) |
