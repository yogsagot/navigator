# Glasba

Vtičnik music bere oznake vaših skladb (MP3, FLAC, Ogg, Opus, M4A in drugih), jih prikazuje na ploščah, po njih
preimenuje skladbe in jih ureja.

## Na ploščah

Okno *Nastavitev stolpcev* (`Alt+K`) ima za podroben pogled *Izvajalec*, *Album*, *Naslov*, *Skladba* (`3/12`) in
*Dolžina* (`3:45`), na začetku vse izklopljene. `Alt+B` (vrstni red razvrščanja) ima *po albumu in skladbi*: po
izvajalcu albuma, albumu, plošči in skladbi, tako kot se album predvaja.

Skladbe se berejo le, kadar je prikazan eden od teh stolpcev ali je plošča razvrščena po albumu, zato mapa, v kateri
jih ne uporabljate, ne stane ničesar.

## Preimenuj po oznakah

Označite skladbe in izberite `Orodja > Vtičniki > Glasbene oznake > Preimenuj po oznakah...` (tudi v
`Datoteka > Orodja za preimenovanje`). Odpre se okno za množično preimenovanje (`Alt+A`), v katerem so oznake vsake
skladbe polja maske imena, z začetkom `[F:track] - [F:title]`: `track01.mp3` postane `01 - Hells Bells.mp3`. Masko
spremenite po želji:

| Polje | Kaj vstavi |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Izvajalca, izvajalca albuma |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, naslov skladbe, njeno zvrst |
| `[F:track]`, `[F:disc]` | Številko skladbe na dve števki (`03`); številko plošče |
| `[F:year]` | Leto |

`/` v oznaki (`AC/DC`) postane `_`, skladba brez oznake pa pusti to polje prazno. Vse, kar okno zmore, je na voljo:
predogled vsakega novega imena, preverjanja in `Ctrl+Z`.

## Uredi oznake

`Orodja > Vtičniki > Glasbene oznake > Uredi oznake...` ali *Glasba: uredi oznake...* v kontekstnem meniju skladbe (pod
*Vtičniki*) prikaže naslov, izvajalca, album, izvajalca albuma, leto, skladbo, ploščo in zvrst. Kadar je označenih več
skladb, polje pokaže, kar imajo vse skupnega, in je prazno, kjer se razlikujejo: zapišejo se le polja, ki jih
spremenite, in to v vsako označeno skladbo. Če izpraznite polje, ki so ga imele vse, se ta oznaka odstrani.

Skladbe se zapisujejo v ločeni niti, pri mnogih z oknom napredka. `Datoteka > Razveljavi` (`Ctrl+Z`) vrne stare
oznake.

Vtičnik potrebuje Pythonov paket `mutagen`; brez njega so ukazi sivi in povedo, zakaj.
