# Kígyó

Vezessen egy kígyót a pályán az ennivalójához. Minden falat eggyel hosszabbá teszi, és pontot ér; ha falnak vagy
saját magának ütközik, vége a játéknak. Válassza a `≡ > Játékok > Kígyó` menüpontot.

## Játék

A játék az első nyílbillentyűre vár. Ezután a kígyó abba az irányba halad tovább, amerre utoljára fordították:

| Billentyű | Mit csinál |
|---|---|
| Nyilak | Fordulás. Két gyors fordulás közül mindkettő megmarad, így a szoros visszafordulás is működik; az egyenesen visszafelé fordulást a játék figyelmen kívül hagyja |
| `Space`, `F3` | Szünet, vagy folytatás (egy nyíl is folytatja) |
| `F2` | Új játék |
| `F4` | A legjobb eredmények |
| `F5` | Beállítások |
| `Esc` | Bezárja az ablakot |

A játék magától szünetel, valahányszor Ön másik ablakra vált. A pont, a kígyó hossza, a sebesség és az eddigi legjobb
eredmény a pálya fölött látható. Töltse ki a teljes pályát, és Ön nyert.

## Pontozás

Egy falat annyi pontot ér, amennyi a sebesség (1–9), falakkal a kétszeresét: a gyorsabb és nehezebb játék több pontot
ér.

## Legjobb eredmények

A tíz legjobb játék marad meg, falakkal és falak nélkül külön. Ha egy játék elég jó a listához, a nevét kéri.

## Beállítások

| Beállítás | Mit csinál |
|---|---|
| Sebesség | 1 (leglassabb) és 9 között |
| Falak | Be: a pálya széle véget vet a játéknak. Ki: a kígyó a túloldalon jön ki (és fele pontot kap) |

Az OK új játékot kezd. Mindkettő a `navigator.ini` fájlban, a `[plugin_snake]` alatt tárolódik (`speed`, `walls`).
