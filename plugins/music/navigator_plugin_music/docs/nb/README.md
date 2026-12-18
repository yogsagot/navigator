# Musikk

Utvidelsen music leser taggene i sangene dine – MP3, FLAC, Ogg, Opus, M4A og andre –, viser dem i panelene, gir
sangene nye navn etter dem og redigerer dem.

## I panelene

`Alternativer > Kolonner` (i den detaljerte visningen) har *Artist*, *Album*, *Tittel*, *Spor* (`3/12`) og *Lengde*
(`3:45`), alle av i begynnelsen. `Alt+B` (sorteringsrekkefølge) har *etter album og spor*: etter albumartist, album,
plate og spor, slik et album spilles.

Sangene leses bare mens én av disse kolonnene vises, eller panelet er sortert etter album, så en mappe der du ikke
bruker dem, koster ingenting.

## Nytt navn etter tagger

Merk sanger og velg `Verktøy > Utvidelser > Musikkopplysninger > Gi nytt navn etter tagger...` (også i
`Fil > Navneverktøy`). Den åpner masseomdøpingsboksen (`Alt+A`) med taggene til hver sang som felt i navnemasken, og
begynner med `[F:track] - [F:title]`: `track01.mp3` blir `01 - Hells Bells.mp3`. Endre masken som du vil:

| Felt | Hva det setter inn |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artisten, albumets artist |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumet, sangens tittel, sjangeren |
| `[F:track]`, `[F:disc]` | Spornummeret, to sifre bredt (`03`); platenummeret |
| `[F:year]` | Året |

En `/` i en tagg (`AC/DC`) blir `_`, og en sang uten taggen lar det feltet stå tomt. Alt boksen gjør, er der:
forhåndsvisningen av hvert nytt navn, kontrollene og `Ctrl+Z`.

## Rediger tagger

`Verktøy > Utvidelser > Musikkopplysninger > Rediger tagger...`, eller *Musikk: rediger tagger...* i en sangs
høyreklikkmeny (under *Utvidelser*), viser tittel, artist, album, albumartist, år, spor, plate og sjanger. Med flere
sanger merket viser et felt det de alle har, og er tomt der de er forskjellige: bare feltene du endrer, skrives, til
hver merkede sang. Tømmer du et felt de alle hadde, fjernes den taggen.

Sangene skrives i en egen tråd, med en fremdriftsboks når de er mange. `Fil > Angre` (`Ctrl+Z`) setter de gamle
taggene tilbake.

Utvidelsen trenger Python-pakken `mutagen`; uten den er kommandoene grået ut og sier det.
