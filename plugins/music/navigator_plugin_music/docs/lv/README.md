# Mūzika

Mūzikas spraudnis nolasa jūsu dziesmu birkas -- MP3, FLAC, Ogg, Opus, M4A un citu --, rāda tās paneļos, pārdēvē
dziesmas pēc tām un tās rediģē.

## Paneļos

Logs *Kolonnu iestatīšana* (`Alt+K`) detalizētajam skatam piedāvā kolonnas *Izpildītājs*, *Albums*, *Nosaukums*,
*Celiņš* (`3/12`) un *Garums* (`3:45`), sākumā visas izslēgtas. `Alt+B` (kārtošana) piedāvā *pēc albuma un celiņa*: pēc
albuma izpildītāja, albuma, diska un celiņa, tādā secībā, kādā albums skan.

Dziesmas tiek nolasītas tikai tad, kad redzama kāda no šīm kolonnām vai panelis ir sakārtots pēc albuma, tāpēc
direktorijā, kur tās neizmantojat, tas neko nemaksā.

## Pārdēvēt pēc birkām

Atlasiet dziesmas un izvēlieties `Rīki > Spraudņi > Mūzikas birkas > Pārdēvēt pēc birkām...` (tas ir arī
`Fails > Pārdēvēšanas rīki`). Tas atver grupas pārdēvēšanas logu (`Alt+A`), kurā katras dziesmas birkas ir vārda maskas
lauki, sākot ar `[F:track] - [F:title]`: `track01.mp3` kļūst par `01 - Hells Bells.mp3`. Mainiet masku, kā vēlaties:

| Lauks | Ko tas ieliek |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Izpildītāju, albuma izpildītāju |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumu, dziesmas nosaukumu, tās žanru |
| `[F:track]`, `[F:disc]` | Celiņa numuru divu ciparu platumā (`03`); diska numuru |
| `[F:year]` | Gadu |

`/` birkā (`AC/DC`) kļūst par `_`, un dziesmai bez birkas šis lauks paliek tukšs. Viss, ko logs dara, ir pieejams:
katra jaunā nosaukuma priekšskatījums, pārbaudes un `Ctrl+Z`.

## Rediģēt birkas

`Rīki > Spraudņi > Mūzikas birkas > Rediģēt birkas...` vai *Mūzika: rediģēt birkas...* dziesmas konteksta izvēlnē (zem
*Spraudņi*) rāda nosaukumu, izpildītāju, albumu, albuma izpildītāju, gadu, celiņu, disku un žanru. Ja atlasītas
vairākas dziesmas, lauks rāda to, kas visām ir kopīgs, un ir tukšs, kur tās atšķiras: tiek ierakstīti tikai jūsu
mainītie lauki, katrā atlasītajā dziesmā. Iztukšojot lauku, kas bija visām, šī birka tiek noņemta.

Dziesmas tiek rakstītas pavedienā, un, ja to ir daudz, tiek rādīts progresa logs. `Fails > Atsaukt` (`Ctrl+Z`) atjauno
vecās birkas.

Spraudnim vajadzīga Python pakotne `mutagen`; bez tās komandas ir pelēkas un pasaka, kāpēc.
