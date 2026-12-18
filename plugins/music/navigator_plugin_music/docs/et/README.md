# Muusika

Plugin music loeb teie lugude silte (MP3, FLAC, Ogg, Opus, M4A ja teised), näitab neid paneelidel, nimetab lood nende järgi ümber ja muudab neid.

## Paneelidel

Dialoogis *Veergude seadistus* (`Alt+K`) on detailse vaate jaoks veerud *Esitaja*, *Album*, *Pealkiri*, *Lugu* (`3/12`) ja *Kestus* (`3:45`), mis on alguses kõik väljas. `Alt+B` (järjestus) pakub valikut *albumi ja loo järgi*: albumi esitaja, albumi, plaadi ja loo järgi, nii nagu album mängib.

Lugusid loetakse ainult siis, kui mõni neist veergudest on näha või paneel on sorditud albumi järgi, nii et kataloog, kus te neid ei kasuta, ei maksa midagi.

## Nimeta siltide järgi ümber

Märkige lood ja valige `Tööriistad > Pluginad > Muusika sildid > Nimeta siltide järgi ümber...` (ka menüüs `Fail > Ümbernimetamise tööriistad`). See avab mitme faili ümbernimetamise kasti (`Alt+A`), kus iga loo sildid on nimemaski väljad, alustades mustrist `[F:track] - [F:title]`: `track01.mp3` muutub nimeks `01 - Hells Bells.mp3`. Muutke maski oma soovi järgi:

| Väli | Mida see lisab |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Esitaja, albumi esitaja |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, loo pealkiri, selle žanr |
| `[F:track]`, `[F:disc]` | Loo number kahekohalisena (`03`); plaadi number |
| `[F:year]` | Aasta |

Märk `/` sildis (`AC/DC`) muutub märgiks `_`, ja kui lool silti pole, jääb see väli tühjaks. Kõik, mida kast teeb, on olemas: iga uue nime eelvaade, kontrollid ja `Ctrl+Z`.

## Muuda silte

`Tööriistad > Pluginad > Muusika sildid > Muuda silte...` või loo paremklõpsumenüüs (all *Pluginad*) *Muusika: muuda silte...* näitab pealkirja, esitajat, albumit, albumi esitajat, aastat, lugu, plaati ja žanri. Kui märgitud on mitu lugu, näitab väli seda, mis neil kõigil on ühine, ja jääb tühjaks, kus need erinevad: kirjutatakse ainult teie muudetud väljad, igasse märgitud lukku. Kui tühjendate välja, mis oli kõigil, eemaldatakse see silt.

Lood kirjutatakse eraldi lõimes, paljude puhul edenemiskasti all. `Fail > Võta tagasi` (`Ctrl+Z`) paneb vanad sildid tagasi.

Plugin vajab Pythoni paketti `mutagen`; ilma selleta on käsud hallid ja ütlevad seda.
