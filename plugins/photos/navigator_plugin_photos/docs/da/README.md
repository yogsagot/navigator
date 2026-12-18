# Fotos

Pluginet photos viser i panelerne, hvad et billedes EXIF siger, omdøber billeder efter, hvornår de blev taget, og omdanner mange billeder på én gang. Det kræver Pillow, Pythons billedbibliotek (`pip install Pillow`); uden det er kommandoerne grå og siger det.

## I panelerne

Boksen *Kolonneopsætning* (`Alt+K`) har tre kolonner til den detaljerede visning, slået fra fra start:

| Kolonne | Hvad den viser |
|---|---|
| *Taget* | Hvornår billedet blev taget, sådan som kameraet registrerede det |
| *Kamera* | Kameraets mærke og model |
| *Pixel* | Billedets bredde og højde, sådan som det ses (et billede, kameraet registrerede som drejet, vises drejet) |

`Alt+B` (sorteringsrækkefølge) har *efter optagelsesdato*: billederne fra det ældste, derefter de filer, der ikke siger, hvornår de blev taget.

Billederne læses kun, mens en af disse kolonner vises, eller panelet er sorteret efter optagelsesdato, så pluginet koster ingenting i en mappe, hvor du ikke bruger dem. Billeder i JPEG, TIFF, PNG, WebP og (med Pillows plugins til dem) HEIC og AVIF læses.

## Omdøbning efter optagelsesdato

Markér billederne, og vælg `Værktøjer > Plugins > Fotos (EXIF) > Omdøb efter optagelsesdato...` eller samme punkt i et billedes højreklikmenu (under *Plugins*). Den åbner masseomdøbningsboksen (`Alt+A`) med hvert billedes optagelsesdato som dets tid og navnemasken `[Y]-[M]-[D]_[h][m][s]`, så `IMG_4021.jpg` bliver til `2026-07-14_183302.jpg`. Alt, hvad boksen kan, er med: ret masken (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), se hvert nyt navn, før noget omdøbes, og fortryd omdøbningen med `Ctrl+Z`. Et billede, der ikke siger, hvornår det blev taget, bruger sin fils tid.

Den maske, du begyndte med her, gemmes ikke som boksens egen: næste `Alt+A` begynder med det, du sidst brugte der.

## Omdannelse af billeder

Markér billederne, og vælg `Værktøjer > Plugins > Fotos (EXIF) > Omdan billeder...`:

| Valg | Hvad det gør |
|---|---|
| *Vend op* | Drejer hvert billede, sådan som kameraet registrerede, at det blev holdt, så det vender rigtigt overalt |
| *Gør mindre* | Formindsker et billede, hvis længste side er over det angivne antal pixel; et mindre billede lades, som det er |
| *Fjern metadata* | Udelader EXIF (kamera, indstillinger, stedet, hvor det blev taget) og farveprofilen. Gør det, før du deler billeder |
| *Bevar filtider* | De nye filer beholder originalernes ændringstider |
| *Filformat* | Gemmer som JPEG, PNG, WebP eller TIFF eller hvert i sit eget format |
| *Kvalitet* | For JPEG og WebP: 95 kan næppe skelnes fra originalen, lavere er mindre |
| *Skriv* | Over originalerne eller som nye filer, hvis navne har fået tilføjet endelsen (`photo_edited.jpg`) |

Hver gang en JPEG gemmes igen, mister den lidt kvalitet, uanset hvad der er valgt. Konvertering til et andet format skriver en ny fil (`photo.png`) og lader originalen være. Hvert billede skrives helt eller slet ikke: et, der mislykkes, vises i en liste til sidst, og de andre bliver gjort færdige.
