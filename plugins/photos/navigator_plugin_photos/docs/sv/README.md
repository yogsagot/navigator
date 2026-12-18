# Foton

Insticksprogrammet photos visar i panelerna vad en bilds EXIF säger, byter namn på bilder efter när de togs och
omvandlar många bilder på en gång. Det behöver Pillow, Pythons bildbibliotek (`pip install Pillow`); utan det är
kommandona gråa och säger det.

## I panelerna

Rutan *Kolumninställningar* (`Alt+K`) har tre kolumner för den detaljerade vyn, av från början:

| Kolumn | Vad den visar |
|---|---|
| *Tagen* | När bilden togs, så som kameran registrerade det |
| *Kamera* | Kamerans märke och modell |
| *Pixlar* | Dess bredd och höjd, så som den syns (en bild som kameran registrerade som vriden visas vriden) |

`Alt+B` (sorteringsordning) har *efter tagningsdatum*: bilderna från den äldsta, sedan filerna som inte säger när de
togs.

Bilderna läses bara medan någon av dessa kolumner visas, eller panelen är sorterad efter tagningsdatum, så
insticksprogrammet kostar ingenting i en katalog där du inte använder dem. Bilder i JPEG, TIFF, PNG, WebP och (med
Pillows insticksprogram för dem) HEIC och AVIF läses.

## Byta namn efter tagningsdatum

Markera bilderna och välj `Verktyg > Insticksprogram > Foton (EXIF) > Byt namn efter tagningsdatum...`, eller samma
post i en bilds högerklicksmeny (under *Insticksprogram*). Det öppnar rutan för massnamnbyte (`Alt+A`) med varje bilds
tagningsdatum som dess tid och namnmasken `[Y]-[M]-[D]_[h][m][s]`, så att `IMG_4021.jpg` blir `2026-07-14_183302.jpg`.
Allt som rutan gör finns där: ändra masken (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), se varje nytt namn innan något byter
namn och ångra namnbytet med `Ctrl+Z`. En bild som inte säger när den togs använder filens tid.

Masken du började med här sparas inte som rutans egen: nästa `Alt+A` börjar från det du senast använde där.

## Omvandla bilder

Markera bilderna och välj `Verktyg > Insticksprogram > Foton (EXIF) > Omvandla bilder...`:

| Val | Vad det gör |
|---|---|
| *Vänd upprätt* | Vrider varje bild så som kameran registrerade att den hölls, så att den visas rätt vänd överallt |
| *Gör mindre* | Krymper en bild vars längsta sida är större än det angivna antalet pixlar; en mindre lämnas som den är |
| *Ta bort metadata* | Utelämnar EXIF (kamera, inställningar, platsen där den togs) och färgprofilen. Gör det innan du delar bilder |
| *Behåll filtider* | De nya filerna behåller originalens ändringstider |
| *Filformat* | Sparar som JPEG, PNG, WebP eller TIFF, eller var och en i sitt eget format |
| *Kvalitet* | För JPEG och WebP: 95 går knappt att skilja från originalet, lägre är mindre |
| *Skriv* | Över originalen, eller som nya filer vars namn fått suffixet tillagt (`photo_edited.jpg`) |

Att spara en JPEG igen förlorar lite kvalitet varje gång, vad som än väljs. Att konvertera till ett annat format skriver
en ny fil (`photo.png`) och lämnar originalet. Varje bild skrivs hel eller inte alls: en som misslyckas listas i slutet,
och de andra blir klara.
