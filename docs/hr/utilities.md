# Alati

## Popis procesa

*Alati > Popis procesa* prikazuje pokrenute procese.

![Prozor Popis procesa: osam procesa s korisnikom, stanjem, udjelom procesora, memorijom i naredbom](shots/process-list.svg)

| Tipka | Što radi |
|---|---|
| Tipkanje, `F4` | Filtrira popis na procese čija naredba, naziv, korisnik ili broj sadrži tekst; `Esc` ga briše |
| `Ctrl+T` | Prikazuje procese kao stablo roditelja i potomaka |
| `Ctrl+H` | Prikazuje samo vaše procese |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Razvrstavaju po broju, korisniku, stanju, opterećenju procesora, memoriji, naredbi |
| `Left`, `Right` | Pomiču duge naredbe |
| `F3` | Prikazuje pojedinosti procesa |
| `F7` | Šalje signal koji odaberete |
| `F8`, `Del` | Završava proces, nakon pitanja |
| `Ctrl+R` | Ponovno čita popis |

Klik na naslov stupca razvrstava po njemu. Kad je signal odbijen zbog nedostatka dopuštenja, nudi vam se da ga
pošaljete kao root.

## Usluge

*Alati > Usluge* navodi usluge sustava i upravlja njima, putem systemd, OpenRC, runit ili SysVinit.

![Prozor Usluge: sedam jedinica s njihovim stanjem i pokreću li se pri podizanju sustava](shots/services.svg)

| Tipka | Što radi |
|---|---|
| `Enter` | Prikazuje pojedinosti usluge |
| `F3` | Prikazuje njezin dnevnik i prati ga |
| `F4` | Uređuje njezinu konfiguraciju |
| `F5`, `F6`, `F7` | Pokreće, ponovno pokreće, ponovno učitava |
| `F8`, `Del` | Zaustavlja, nakon pitanja |
| `Ctrl+E`, `Ctrl+D` | Uključuje i isključuje pokretanje pri podizanju sustava |
| `Ctrl+U` | Prikazuje vaše vlastite usluge |
| `Ctrl+A` | Prikazuje jedinice svih vrsta |
| `Ctrl+S` | Filtrira popis |
| `Ctrl+R` | Ponovno čita popis |

Mijenjanje usluge sustava obično traži root, što vam se nudi.

## Nadzor sustava

*Alati > Nadzor sustava* prikazuje opterećenje svakog procesora, upotrijebljenu memoriju i swap, te temperature i
brzine ventilatora koje stroj javlja.

![Prozor Nadzor sustava: traka za svaki procesor, memoriju i swap, te dvije temperature](shots/system-monitor.svg)

## Uređivanje okruženja

*Alati > Uredi okruženje* prikazuje varijable okruženja koje dobivaju programi pokrenuti iz Navigatora i omogućuje
vam da ih mijenjate.

![Uređivač varijabli okruženja: varijable na popisu i vrijednost one pod pokazivačem](shots/environment.svg)

- *Varijable* navodi nazive. Vrijednost one pod pokazivačem je u retku *Vrijed.*, gdje je možete urediti.
- *Preimenuj* daje varijabli drugi naziv.
- *Dodaj* dodaje novu varijablu.
- *Izbriši* uklanja varijablu pod pokazivačem.
- *OK* zadržava promjene; *Odustani* odbacuje sve.

Promjene od tada dopiru do programa koje Navigator pokreće: vanjskog preglednika i uređivača, naredbi korisničkog
izbornika i ljuske u konzoli. Traju dok ne napustite Navigator.

## Podaci o sustavu

*Alati > Podaci o sustavu* prikazuje što je stroj: *Matična ploča* i procesor, *Diskovni pogoni*, *Memorija*, a pod
*Ostalo* sustav, njegova jezgra, naziv računala i koliko dugo radi.

![Okvir Podaci o sustavu: matična ploča, diskovi, memorija i sustav](shots/system-information.svg)

## Kalendar

*Alati > Kalendar* prikazuje mjesec, s označenim današnjim danom. Ispod tjedana dan pod pokazivačem ispisan je u
obliku datuma iz postavki [Zemlja](settings.md#zemlja).

![Prozor Kalendar s prikazom siječnja 2026.](shots/calendar.svg)

| Tipka | Što radi |
|---|---|
| Strelice | Pomiču s dana na dan |
| `PgUp`, `PgDn` | Prethodni i sljedeći mjesec |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Prethodna i sljedeća godina |
| `M`, `Y` | Odabir mjeseca ili godine s popisa |
| `T` | Idi na današnji dan; također gumb *Na današnji datum* |
| `C` | Prebacuje između drugog kalendara i gregorijanskog |
| `Esc` | Zatvara kalendar |

Izbornik *Kalendar* ima iste naredbe i još dvije. *Kalendarski sustav* prikazuje mjesec u drugom kalendaru, poput
hebrejskog, islamskog ili perzijskog. *Prikaz kalendara* određuje što se od njega prikazuje uz gregorijanski
mjesec: samo njegov mjesec, dan ispisan u njemu ispod gregorijanskog mjeseca, njegov mjesec s gregorijanskim danom
ispisanim ispod, ili oba mjeseca jedan uz drugi.

## Tablica znakova

`Ctrl+B`, ili *Alati > Tablica znakova*, pronalazi znak i upisuje ga tamo gdje je pokazivač.

![Okvir Tablica znakova: blokovi s lijeve strane, znakovi bloka Basic Latin te naziv i kodovi odabranog znaka](shots/character-table.svg)

- *Traži* pronalazi znakove po nazivu, poput `arrow` ili `euro`.
- Popis s lijeve strane odabire skupinu znakova, a redak ispod njega sužava skupine po nazivu.
- Mreža s desne strane prikazuje skupinu. Znak pod pokazivačem opisan je na dnu.
- *Umetni* upisuje znak, a *Kopiraj* ga stavlja u međuspremnik.

Na terminalu postavljenom na obične ASCII znakove tablica je *ASCII tablica* iz DOS Navigatora: 256 znakova, s
kodom znaka pod pokazivačem decimalno i heksadecimalno.

## SmartPad

`Alt+Q`, ili *SmartPad* u izborniku `≡`, otvara bilježnicu koja se čuva iz sesije u sesiju. Svaki put kad se otvori,
na kraj dodaje redak s datumom i vremenom i stavlja pokazivač ispod njega, tako da se bilježnica čita kao dnevnik.
To je prozor [uređivača](editor.md) i sprema se sam kad ga zatvorite.

## Sistemski izbornik

Izbornik `≡`, na lijevom kraju trake izbornika, sadrži ono što pripada Navigatoru kao cjelini.

| Stavka | Što radi |
|---|---|
| *O programu* | Prikazuje inačicu, licenciju i autora |
| *Paleta naredbi* | Pronalazi bilo koju [naredbu](windows.md#paleta-naredbi) po nekoliko njezinih slova |
| *Osvježi zaslon* | Ponovno iscrtava cijeli zaslon, preko onoga što je drugi program na njemu ostavio |
| *Odmor zaslona* | Odmah pokreće čuvar zaslona |
| *Snimač zaslona*, `Shift+Alt+Ins` | Kopira pravokutnik zaslona u međuspremnik |
| *Korisnički zaslon*, `Alt+F5` | Prikazuje [konzolu](console.md#konzola) dok se ne pritisne tipka |
| *Prozor izlaza*, `Ctrl+O` | Sklanja prozore radi tipkanja u konzoli i vraća ih |
| *SmartPad*, `Alt+Q` | Otvara [bilježnicu](#smartpad) |
| *Smeće uklj./isklj.* | Prikazuje ili skriva kantu za smeće na koju se spuštaju datoteke radi brisanja |
| *Igre > Tetris i Pentix*, `Alt+F9` | Otvara [igru](game.md) |

`Alt+X` napušta Navigator. Prvo pita; *Ne pitaj ponovno* u pitanju, ili *Potvrda izlaza* na stranici
[Potvrde](settings.md#potvrde), isključuje pitanje.
