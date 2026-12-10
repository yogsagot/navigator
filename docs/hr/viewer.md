# Preglednik

`F3` prikazuje datoteku pod pokazivačem bez mijenjanja. Otvara se odmah, bez obzira na to koliko je datoteka velika.

![Preglednik na Python datoteci, s obojenim tekstom i položajem u datoteci na donjem okviru](shots/viewer.svg)

## Tipke

| Tipka | Što radi |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Pomicanje |
| `F2` | Prelamanje dugih redaka ili prestanak prelamanja |
| `F4` | Prebacivanje između teksta, heksa i ispisa (dump) |
| `F5` | Idi na adresu |
| `F6` | Promjena filtra znakova |
| `F7` | Traženje; `Shift+F7` traži ponovno, `Ctrl+F7` unatrag |
| `Shift+F3` | Prikaz Markdown, HTML ili slične datoteke iscrtane ili kao izvornog teksta |
| `Shift+F4` | Uređivanje datoteke |
| `Shift+F5` | Spremanje datoteke pod drugim nazivom |
| `Shift+F6` | Odabir kodiranja u kojem se tekst čita |
| `Ctrl+T` | Praćenje kraja datoteke koja raste |
| `Ctrl+G` | Prikaz samo onih redaka koji odgovaraju tekstu |
| `Alt+PgDn` | Popis prethodno pregledanih datoteka |
| `Esc`, `F3` | Zatvaranje preglednika |

![Ista datoteka u heks načinu: pomak, bajtovi i znakovi koje oni predstavljaju](shots/viewer-hex.svg)

Iste su naredbe u izborniku *Pregled*, koji je na traci izbornika dok je preglednik otvoren.

U heks načinu možete mijenjati bajtove: upišite heksadecimalne znamenke preko njih ili pritisnite `Tab` i upišite
znakove. `Shift+F2` zapisuje promjene u datoteku.

## Otvaranje datoteke

| Tipka ili stavka | Što radi |
|---|---|
| `F3`, *Datoteka > Pregled > Kako jest* | Prikazuje datoteku pod pokazivačem na način koji najbolje odgovara njezinoj vrsti, vidi niže |
| `Alt+F3`, *Datoteka > Pregled > Drugi preglednik* | Prikazuje je u Navigatorovu pregledniku, nikad kao tablicu, arhivu ni programom iz `viewers.ini` |
| *Datoteka > Pregled > Kao tekst*, *Kao heks* | Otvara preglednik u tekstnom ili heks načinu |
| *Datoteka > Pregled > Kao bazu podataka* | Otvara dBase ili SQLite datoteku kao [tablicu](#tablice), bez obzira na njezin naziv |
| *Datoteka > Pregled > Kao proračunsku tablicu* | Otvara CSV ili TSV datoteku kao tablicu |
| *Datoteka > Pregled > Otvori* | Prikazuje datoteku koju odaberete u [okviru za datoteke](dialogs.md#odabir-datoteke), bez potrebe za upraviteljem datoteka |
| `Alt+PgDn` | Prikazuje datoteku s popisa prethodno pregledanih datoteka |

`F3` otvara dBase, SQLite ili CSV datoteku kao tablicu i ulazi u arhivu, kao i `Enter`. Inače, ako `viewers.ini`
navodi program za tu datoteku, prikazuje je taj program ([pridruživanje datoteka](user-menu.md#pridruživanja-datoteka));
u protivnom je prikazuje Navigatorov preglednik. Ako je na stranici [Sustav](settings.md#sustav) postavki
poništena mogućnost *Unutarnji preglednik*, `F3` pokreće program iz `viewers.ini`, a ako ga nema, `$PAGER`.

`F3` na mapi izračunava veličinu svega što je u njoj.

## Što se prikazuje posebno

Neke se datoteke prikazuju drukčije nego kao njihov tekst. `Shift+F3`, ili *Pregled > Iscrtani prikaz*, prebacuje
između toga i vlastitog teksta datoteke; oznaka na donjem okviru, poput `{Markdown}`, prekrižena je dok vidite
tekst, a klik na nju također prebacuje.

![Markdown datoteka prikazana kao stranica: podcrtani naslov, odlomak, popis s grafičkim oznakama i tablica, te {Markdown} na donjem okviru](shots/markup-view.svg)

- **Markdown i HTML** prikazuju se kao stranica: naslovi, popisi, tablice, citati i blokovi koda
  su raspoređeni, a odlomci prelomljeni prema širini prozora. Vaš terminal može otvoriti vezu na stranici.
  Traženje s `F7` pretražuje tekst same datoteke i pokazuje mjesto na stranici.
- S [dodatkom](plugins.md) *documents* **datoteke reStructuredText, EPUB, Word i OpenDocument** također se prikazuju kao
  stranica, a **PDF** kao tekst, stranicu po stranicu: slike u njemu izostavljaju se, a `F7` ne pronalazi tekst
  PDF-a, jer je on spakiran unutar datoteke.
- **ANSI grafika** (`.ans`) crta se u vlastitim bojama, onako kako ju je crtao DOS zaslon ili BBS: blokovi i linije
  iz kodne stranice 437, šesnaest VGA boja i pomaci kursora. `Shift+F3` umjesto toga prikazuje njezine kontrolne
  kodove.
- **Slika** se crta kao slika na terminalu koji to može, pomoću kittyjeva grafičkog protokola ili sixela. Većini
  vrsta slika potreban je Python paket Pillow (`pip install navigator-fm[images]`); bez njega se crta samo PNG na
  kittyju. Drugdje se prikazuju bajtovi slike. `--graphics` u [naredbenom retku](command-line.md#boje-i-znakovi)
  navodi što terminal može kad njegovo ispitivanje ne uspije.
- **JSON, YAML, TOML, XML i popisi svojstava** otvaraju se kao tekst, a `Shift+F3` ih prikazuje kao [stablo
  podataka](#stablo-podataka).
- **dBase, SQLite i CSV datoteke** otvaraju se kao [tablica](#tablice) zapisa u zasebnom prozoru.

Datoteka veća od 4 MB, ili slika veća od 64 MB, prikazuje se kao tekst. Postavke [Vrste
pregleda](settings.md#vrste-pregleda) navode koje se vrste prikazuju posebno i prema kojim maskama datoteka.

## Brzi pregled

`Ctrl+Q` prikazuje datoteku pod pokazivačem na mjestu druge ploče i prati pokazivač dok se pomiče. `Tab` prebacuje
tipkovnicu u pregled, gdje rade tipke preglednika.

![Brzi pregled na mjestu desne ploče: tekst datoteke LICENSE pod pokazivačem lijeve ploče](shots/quick-view.svg)

## Traženje

`F7` pretražuje datoteku. `Shift+F7` traži ponovno, a `Ctrl+F7` traži unatrag.

![Okvir za traženje u pregledniku: tekst, isti tekst kao heksadecimalni bajtovi, mogućnosti i smjer](shots/viewer-find.svg)

- *Traži* je tekst koji se traži. *Hex* je isto traženje zapisano kao bajtovi u heksadecimalnim znamenkama; tipkajte
  u onaj redak koji vam bolje odgovara za ono što tražite.
- *Razlikuj velika slova* razlikuje velika i mala slova.
- *Cijele riječi* preskače tekst tamo gdje je dio dulje riječi.
- *Smjer*: *Naprijed* prema kraju datoteke ili *Unatrag* prema njezinu početku.

Traženje u velikoj datoteci prikazuje napredak, a završava ga *Stop*, `Esc` ili `Enter`.

## Idi na adresu

`F5` u heks načinu traži *Adresu*, položaj u datoteci zapisan heksadecimalno, i prikazuje datoteku od tog mjesta.

## Filtriranje redaka

`Ctrl+G`, ili *Pregled > Filtriraj retke*, prikazuje samo retke koji sadrže neki tekst.

![Okvir Filtriraj retke: tekst error te mogućnosti Regularni izraz, Razlikuj velika slova i Obrni](shots/filter-lines.svg)

- *Regularni izraz* uzima tekst kao regularni izraz.
- *Razlikuj velika slova* razlikuje velika i mala slova.
- *Obrni (retci koji ne odgovaraju)* prikazuje retke koji ga ne sadrže.

## Stablo podataka

`Shift+F3` na JSON, YAML, TOML, XML datoteci ili popisu svojstava prikazuje njezine podatke kao stablo, a ponovni
`Shift+F3` vraća na tekst. Redak na dnu je putanja čvora pod pokazivačem.

![Stablo podataka JSON datoteke: njezini ključevi i vrijednosti, otvorene grane panels i servers, te .panels, putanja čvora pod pokazivačem, na dnu](shots/data-tree.svg)

| Tipka | Što radi |
|---|---|
| `F7` | Traži ključeve i vrijednosti; `Shift+F7` traži ponovno |
| `Ctrl+S` | Pronalazi ključ dok ga upisujete |
| `Ctrl+Ins` | Kopira putanju čvora u međuspremnik |
| `Ctrl+Shift+C` | Kopira vrijednost čvora u međuspremnik |
| `Shift+F4` | Uređuje datoteku |
| `Esc` | Zatvara prozor |

Izbornik *Podaci* ima iste naredbe, te *Raširi sve*.

## Traženje u tablici

`F7` u tablici pretražuje zapise za neki tekst. `Shift+F7` ponavlja traženje.

- *Tekst za traženje* je tekst koji se traži.
- *Razlikuj velika slova* razlikuje velika i mala slova.
- *Opseg*: *U polju pokazivača* traži samo u stupcu u kojem je pokazivač, *U svim poljima* u svakom stupcu.
- *Smjer*: *Naprijed* od pokazivača prema zadnjem zapisu, *Unatrag* prema prvom ili *Cijeli opseg* od prvog zapisa
  nadalje.

## Tablice

dBase, SQLite ili CSV datoteka otvara se kao tablica zapisa.

![CSV datoteka kao tablica: redak zaglavlja s pet stupaca i osam zapisa, te 1/8 na donjem okviru](shots/table-view.svg)

- `F2` prikazuje strukturu tablice: njezina polja i njihove vrste.
- `F3` na memo polju prikazuje tekst memoa u okviru, gdje rade tipke preglednika.
- `F6` na SQLite datoteci traži upit. Izvodi se samo upit koji čita; datoteka se nikad ne mijenja.
- `Shift+F6` na CSV ili TSV datoteci određuje kako se ona dijeli na ćelije: *Razdjelnik* (*Zarez*, *Točka-zarez*,
  *Tab*, *Cijev* ili *Ostalo* sa znakom upisanim pokraj), je li *Prvi redak je zaglavlje* te *Kodiranje*.
