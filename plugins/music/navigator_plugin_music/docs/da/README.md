# Musik

Pluginet music læser tags i dine sange – MP3, FLAC, Ogg, Opus, M4A og andre –, viser dem i panelerne, omdøber sange efter dem og redigerer dem.

## I panelerne

Boksen *Kolonneopsætning* (`Alt+K`) har til den detaljerede visning *Kunstner*, *Album*, *Titel*, *Nummer* (`3/12`) og *Længde* (`3:45`), alle slået fra fra start. `Alt+B` (sorteringsrækkefølge) har *efter album og nummer*: efter albumkunstner, album, disk og nummer, sådan som et album spilles.

Sangene læses kun, mens en af disse kolonner vises, eller panelet er sorteret efter album, så en mappe, hvor du ikke bruger dem, koster ingenting.

## Omdøb efter tags

Markér sange, og vælg `Værktøjer > Plugins > Musikfil-tags > Omdøb efter tags...` (også i `Fil > Omdøbningsværktøjer`). Den åbner masseomdøbningsboksen (`Alt+A`) med hver sangs tags som felter i navnemasken, begyndende med `[F:track] - [F:title]`: `track01.mp3` bliver til `01 - Hells Bells.mp3`. Ret masken, som du vil:

| Felt | Hvad det indsætter |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Kunstneren, albummets kunstner |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albummet, sangens titel, dens genre |
| `[F:track]`, `[F:disc]` | Nummeret, to cifre bredt (`03`); disknummeret |
| `[F:year]` | Året |

Et `/` i et tag (`AC/DC`) bliver til `_`, og en sang uden tagget lader det felt stå tomt. Alt, hvad boksen kan, er med: forhåndsvisningen af hvert nyt navn, kontrollerne og `Ctrl+Z`.

## Redigér tags

`Værktøjer > Plugins > Musikfil-tags > Redigér tags...`, eller *Musik: redigér tags...* i en sangs højrekliksmenu (under *Plugins*), viser titel, kunstner, album, albumkunstner, år, nummer, disk og genre. Med flere sange markeret viser et felt det, de alle har, og er tomt, hvor de er forskellige: kun de felter, du ændrer, skrives, til hver markeret sang. Tømmer du et felt, som de alle havde, fjernes det tag.

Sangene skrives i en tråd, med en statusboks, når de er mange. `Fil > Fortryd` (`Ctrl+Z`) sætter de gamle tags tilbage.

Pluginet kræver Python-pakken `mutagen`; uden den er kommandoerne grå og siger det.
