# Dijeljenje putem weba

Dodatak za dijeljenje putem weba šalje datoteke na telefon, tablet ili drugo računalo u istoj mreži, bez kabela,
oblaka ili aplikacija: Navigator nudi datoteke na privremenoj web-stranici, a drugi uređaj otvara je skeniranjem QR
koda.

## Dijeljenje

Odaberite datoteke (i mape) pa izaberite `Alati > Dodaci > Dijeljenje putem weba...` ili *Dijeli na mreži...* u izborniku
desnog klika (pod *Dodaci*). Otvara se prozor s:

- QR kodom: skenirajte ga kamerom telefona da biste otvorili stranicu;
- adresom, za upisivanje u preglednik drugog računala (*Kopiraj adresu* stavlja je u međuspremnik);
- brojem preuzimanja, u naslovu i pokraj adrese.

Stranica navodi što se dijeli: svaku datoteku za preuzimanje, svaku mapu kao zip njezina sadržaja i, kad ih je više,
sve zajedno kao jedan zip. Zatvorite prozor ili pritisnite *Zaustavi* da biste završili dijeljenje; ono završava i kad
Navigator završi. Dok dijeli, možete nastaviti raditi u Navigatoru.

## Što je dobro znati o sigurnosti

- Adresa sadrži nasumičan kod. Uređaj bez njega (ili s pogrešnim kodom) dobiva *not found* i ništa mu se drugo nikad
  ne nudi: samo ono što ste odabrali, nikad druge datoteke s računala. Poveznica unutar dijeljene mape koja vodi izvan
  nje izostavlja se iz njezina zipa.
- Dijeljenje je samo u lokalnoj mreži i traje samo dok je njegov prozor otvoren.
- Stranica je obični HTTP, a ne HTTPS: svatko u istoj mreži tko vidi adresu mogao bi preuzeti datoteke. Koristite ga u
  mreži kojoj vjerujete (kod kuće, ne na Wi-Fi mreži kafića).
- Vatrozid na ovom računalu može blokirati druge uređaje: dopustite priključak (port) prikazan u adresi ili postavite
  stalan priključak (vidi niže) i dopustite njega.

## Primanje datoteka

Kad je `allow_upload` uključen, stranica ima i *Send files here* (pošaljite datoteke ovamo): datoteke poslane s
telefona stižu u mapu ploče, pod svojim nazivima (s brojem ako je naziv zauzet), svaka ne veća od ograničenja. U
početku isključeno.

## Postavke

U `navigator.ini`, pod `[plugin_share]`:

| Postavka | Što radi |
|---|---|
| `allow_upload` | Stranica prima datoteke koje joj se pošalju (u početku isključeno) |
| `max_upload_mib` | Najveća datoteka koja se može poslati, u MiB (2048) |
| `address` | Adresa na kojoj se dijeli; prazno: adresa ovog računala u lokalnoj mreži |
| `port` | Priključak; 0 (u početku): bilo koji slobodan |

Za QR kod potreban je Python paket `segno`; bez njega prozor prikazuje samo adresu.
