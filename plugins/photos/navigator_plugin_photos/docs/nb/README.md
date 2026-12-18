# Bilder

Utvidelsen photos viser i panelene hva et bildes EXIF sier, gir bilder nye navn etter når de ble tatt, og omformer
mange bilder på én gang. Den trenger Pillow, Pythons bildebibliotek (`pip install Pillow`); uten det er kommandoene
grå og sier fra om det.

## I panelene

Boksen *Kolonneoppsett* (`Alt+K`) har tre kolonner for den detaljerte visningen, av i begynnelsen:

| Kolonne | Hva den viser |
|---|---|
| *Tatt* | Når bildet ble tatt, slik kameraet registrerte det |
| *Kamera* | Kameraets merke og modell |
| *Oppløsning* | Bredden og høyden, slik bildet ses (et bilde kameraet registrerte som dreid, vises dreid) |

`Alt+B` (sorteringsrekkefølge) har *etter opptaksdato*: bildene fra det eldste, deretter filene som ikke sier når de
ble tatt.

Bildene leses bare mens én av disse kolonnene vises, eller panelet er sortert etter opptaksdato, så utvidelsen koster
ingenting i en mappe der du ikke bruker dem. JPEG-, TIFF-, PNG-, WebP- og (med Pillows utvidelser for dem) HEIC- og
AVIF-bilder leses.

## Nytt navn etter opptaksdato

Merk bildene og velg `Verktøy > Utvidelser > Bilder (EXIF) > Gi nytt navn etter opptaksdato...`, eller samme
oppføring i et bildes høyreklikkmeny (under *Utvidelser*). Den åpner masseomdøpingsboksen (`Alt+A`) med hvert bildes
opptaksdato som tid og navnemasken `[Y]-[M]-[D]_[h][m][s]`, så `IMG_4021.jpg` blir `2026-07-14_183302.jpg`. Alt
boksen gjør, er der: endre masken (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), se hvert nytt navn før noe får nytt navn, og
angre omdøpingen med `Ctrl+Z`. Et bilde som ikke sier når det ble tatt, bruker filens tid.

Masken du begynte med her, beholdes ikke som boksens egen: neste `Alt+A` begynner med den du sist brukte der.

## Omforme bilder

Merk bildene og velg `Verktøy > Utvidelser > Bilder (EXIF) > Omform bilder...`:

| Valg | Hva det gjør |
|---|---|
| *Snu opp* | Dreier hvert bilde slik kameraet registrerte at det ble holdt, så det vises riktig vei opp overalt |
| *Gjør mindre* | Krymper et bilde der den lengste siden er mer enn det oppgitte antallet piksler; et mindre bilde blir som det er |
| *Fjern metadata* | Utelater EXIF (kamera, innstillinger, stedet det ble tatt) og fargeprofilen. Gjør dette før du deler bilder |
| *Behold filtider* | De nye filene beholder originalenes endringstider |
| *Filformat* | Lagrer som JPEG, PNG, WebP eller TIFF, eller hvert i sitt eget format |
| *Kvalitet* | For JPEG og WebP: 95 er knapt til å skille fra originalen, lavere er mindre |
| *Skriv* | Over originalene, eller som nye filer med suffikset lagt til navnet (`photo_edited.jpg`) |

Å lagre en JPEG på nytt taper litt kvalitet hver gang, uansett hva som er valgt. Å konvertere til et annet format
skriver en ny fil (`photo.png`) og lar originalen være. Hvert bilde skrives helt eller ikke i det hele tatt: et som
mislykkes, listes opp til slutt, og de andre blir gjort.
