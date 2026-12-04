# Arhive

Navigator prikazuje arhivu kao mapu: `Enter` na zip ili tar datoteci ulazi u nju, a datoteke u njoj mogu se
pregledavati i kopirati van kao i sve druge. Ova stranica govori o otvaranju, stvaranju i raspakiravanju arhiva.

## Otvaranje arhive

![Zip datoteka otvorena u ploči u detaljnom prikazu: njezine mape i datoteke s veličinom, zapakiranom veličinom, omjerom i datumom te zapakiranom veličinom i omjerom datoteke pod pokazivačem](shots/open-archive.svg)

`Enter` ili `Ctrl+PgDn` na arhivi ulazi u nju; `..` na njezinu vrhu vraća van. `Enter` prepoznaje arhivu po
nazivu: `.zip`, `.tar.gz`, `.7z`, `.deb` i slično. *Datoteka > Arhiva > Otvori arhivu* ili `Ctrl+PgDn` otvara
datoteku pod pokazivačem kao arhivu bez obzira na naziv, što je način da se zaviri u statičku biblioteku (`.a`) ili
u AppImage, koji bi `Enter` pokrenuo. Kada *ENTER otvara arhivu* nije označeno na stranici [Ploče
datoteka](settings.md#ploče-datoteka) u postavkama, to čini samo `Ctrl+PgDn`.

Unutra `F5` kopira datoteke van. Gdje se format može mijenjati, `F8` briše datoteke, a datoteke se mogu i
kopirati unutra. Detaljni prikaz pokazuje zapakiranu veličinu svake datoteke i koliko je zapakirana.

| Format | Što mu treba | Može se mijenjati |
|---|---|---|
| ZIP, TAR i TAR zapakiran s gzip, bzip2 ili xz | Ništa | Da |
| Jedna datoteka zapakirana s gzip, bzip2, xz ili lzma | Ništa | Samo ta jedna datoteka |
| TAR ili jedna datoteka zapakirana sa zstd | Program `zstd`, prije Pythona 3.14 | Da; jedna datoteka, samo ta datoteka |
| 7Z | 7-Zip (`7z`, `7zz` ili `7za`) | Da |
| RAR | `unrar` ili 7-Zipov `7z` ili `7zz` | Samo uz RARLAB-ov `rar` |
| Debian i RPM paketi, CPIO, statičke biblioteke (`.a`) | Ništa | Ne |
| SquashFS slike i AppImage datoteke | `unsquashfs`, iz squashfs-tools | Ne |

Kada program nedostaje, `Enter` kaže koji treba instalirati umjesto da pokrene datoteku. Arhiva s lozinkom traži
je.

## Testiranje arhive

*Datoteka > Arhiva > Testiraj arhivu*, unutar arhive, čita do kraja odabrane datoteke i provjerava svaku, ili
cijelu arhivu kada je pokazivač na `..` i ništa nije označeno. Datoteka koja ne prođe provjeru navodi se po
nazivu. *Samo testiraj* u okviru [Raspakiraj](#raspakiravanje-datoteka) radi isto izvana.

## Stvaranje arhive

`Shift+F1` ili *Datoteka > Arhiva > Stvori arhivu* pakira odabir u novu arhivu.

![Okvir Stvori arhivu: naziv arhive, njezina vrsta, sažimanje i tri mogućnosti](shots/create-archive.svg)

- *Arhiviraj u* je naziv arhive. Redak se otvara s mapom druge ploče; naziv bez mape stvara arhivu u trenutnoj.
  *Stablo* bira mapu iz stabla. Ako arhiva već postoji, pita se želite li joj dodati ili je zamijeniti.
- *Vrsta arhive* bira format. Nastavak naziva slijedi vrstu, a upisivanje nastavka bira vrstu. Vrsta kojoj treba
  program koji nije instaliran prikazana je sivo, a redak iznad gumba kaže koji.
- *Sažimanje* mijenja vrijeme za veličinu, od *Bez* do *Ultra*. Razine koje format nema prikazane su sivo; običan
  TAR ih nema.
- *Lozinka* šifrira arhivu. Dostupna je za ZIP i 7Z kada je instaliran 7-Zip te za RAR. Traži se da je upišete
  drugi put.

Mogućnosti:

- *Spremi putanje* čuva mape svake datoteke unutar arhive, a ne samo njezin naziv.
- *Premjesti datoteke* briše datoteke nakon što su u arhivi.
- *Prati veze* pakira ono na što veza pokazuje, a ne samu vezu.

## Raspakiravanje datoteka

![Okvir Raspakiraj datoteke: kamo raspakirati, označeno Raspakiraj s putanjama, Samo testiraj te gumbi OK, Odustani, Stablo i Pomoć](shots/extract.svg)

`Shift+F2` na arhivi ili *Datoteka > Arhiva > Raspakiraj arhivu* raspakirava je u mapu koju navedete. Unutar
arhive *Raspakiraj u* raspakirava odabir.

- *Raspakiraj s putanjama* stvara mape iz arhive. Bez toga svaka datoteka ide izravno u odredišnu mapu.
- *Samo testiraj* provjerava ima li u arhivi grešaka i ništa ne zapisuje.

*Stablo* bira odredišnu mapu iz stabla.
