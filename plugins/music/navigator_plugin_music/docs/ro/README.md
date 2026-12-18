# Muzică

Pluginul music citește etichetele melodiilor – MP3, FLAC, Ogg, Opus, M4A și altele –, le afișează în panouri,
redenumește melodiile după ele și le editează.

## În panouri

Caseta *Configurare coloane* (`Alt+K`) are pentru vizualizarea detaliată *Artist*, *Album*, *Titlu*, *Pistă* (`3/12`) și
*Durată* (`3:45`), toate dezactivate la început. `Alt+B` (ordinea de sortare) are *după album și pistă*: după artistul
albumului, album, disc și pistă, așa cum se ascultă un album.

Melodiile sunt citite doar cât timp este afișată una dintre aceste coloane sau panoul este sortat după album, așa că
un director în care nu le folosiți nu costă nimic.

## Redenumire după etichete

Selectați melodii și alegeți `Utilitare > Pluginuri > Etichete muzicale > Redenumire după etichete...` (și în
`Fișier > Unelte de redenumire`). Se deschide caseta Redenumire multiplă (`Alt+A`) cu etichetele fiecărei melodii
drept câmpuri ale măștii de nume, începând cu `[F:track] - [F:title]`: `track01.mp3` devine `01 - Hells Bells.mp3`.
Schimbați masca după cum doriți:

| Câmp | Ce pune |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artistul, artistul albumului |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumul, titlul melodiei, genul ei |
| `[F:track]`, `[F:disc]` | Numărul pistei, pe două cifre (`03`); numărul discului |
| `[F:year]` | Anul |

Un `/` dintr-o etichetă (`AC/DC`) devine `_`, iar o melodie fără o etichetă lasă acel câmp gol. Tot ce face caseta
este acolo: previzualizarea fiecărui nume nou, verificările și `Ctrl+Z`.

## Editare etichete

`Utilitare > Pluginuri > Etichete muzicale > Editare etichete...` sau *Muzică: editare etichete...* din meniul de
clic dreapta al unei melodii (sub *Pluginuri*) afișează titlul, artistul, albumul, artistul albumului, anul, pista,
discul și genul. Cu mai multe melodii selectate, un câmp arată ce au toate și este gol acolo unde diferă: se scriu
doar câmpurile pe care le schimbați, în fiecare melodie selectată. Golirea unui câmp pe care îl aveau toate șterge
eticheta respectivă.

Melodiile sunt scrise pe un fir separat, cu o casetă de progres când sunt multe. `Fișier > Anulare` (`Ctrl+Z`) pune
înapoi etichetele vechi.

Pluginul are nevoie de pachetul Python `mutagen`; fără el comenzile sunt gri și spun acest lucru.
