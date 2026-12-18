# Glazba

Dodatak music čita oznake vaših pjesama – MP3, FLAC, Ogg, Opus, M4A i drugih –, prikazuje ih na pločama, preimenuje
pjesme prema njima i uređuje ih.

## Na pločama

Okvir *Postavljanje stupaca* (`Alt+K`) ima, za detaljni prikaz, *Izvođač*, *Album*, *Naslov*, *Pjesma* (`3/12`) i
*Trajanje* (`3:45`), isprva sve isključene. `Alt+B` (redoslijed) ima *po albumu i pjesmi*: po izvođaču albuma, albumu,
disku i pjesmi, onako kako se album reproducira.

Pjesme se čitaju samo dok je prikazan jedan od tih stupaca ili je ploča poredana po albumu, pa mapa u kojoj ih ne
koristite ne stoji ništa.

## Preimenovanje po oznakama

Odaberite pjesme i izaberite `Alati > Dodaci > Glazbene oznake > Preimenuj po oznakama...` (i u
`Datoteka > Alati za preimenovanje`). Otvara se okvir višestrukog preimenovanja (`Alt+A`) s oznakama svake pjesme kao
poljima maske naziva, počevši od `[F:track] - [F:title]`: `track01.mp3` postaje `01 - Hells Bells.mp3`. Promijenite
masku po volji:

| Polje | Što umeće |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Izvođača, izvođača albuma |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, naslov pjesme, njezin žanr |
| `[F:track]`, `[F:disc]` | Broj pjesme, dvoznamenkasti (`03`); broj diska |
| `[F:year]` | Godinu |

`/` u oznaci (`AC/DC`) postaje `_`, a pjesma bez oznake ostavlja to polje prazno. Sve što okvir radi dostupno je:
pregled svakog novog naziva, provjere i `Ctrl+Z`.

## Uređivanje oznaka

`Alati > Dodaci > Glazbene oznake > Uredi oznake...` ili *Glazba: uredi oznake...* u izborniku desnog klika na pjesmi (pod
*Dodaci*) prikazuje naslov, izvođača, album, izvođača albuma, godinu, pjesmu, disk i žanr. Kad je odabrano više
pjesama, polje prikazuje ono što sve imaju zajedničko, a prazno je gdje se razlikuju: zapisuju se samo polja koja
promijenite, u svaku odabranu pjesmu. Pražnjenje polja koje su sve imale uklanja tu oznaku.

Pjesme se zapisuju u zasebnoj niti, uz okvir napretka kad ih je mnogo. `Datoteka > Poništi` (`Ctrl+Z`) vraća stare
oznake.

Dodatak treba Python paket `mutagen`; bez njega su naredbe zasivljene i to navode.
