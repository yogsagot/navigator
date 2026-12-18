# Fotografii

Pluginul photos afișează în panouri ce spune EXIF-ul unei imagini, redenumește imaginile după momentul în care au fost
fotografiate și transformă multe imagini deodată. Are nevoie de Pillow, biblioteca de imagini pentru Python
(`pip install Pillow`); fără ea comenzile sunt gri și spun asta.

## În panouri

Caseta *Configurare coloane* (`Alt+K`) are pentru vizualizarea detaliată trei coloane, dezactivate la început:

| Coloană | Ce afișează |
|---|---|
| *Fotografiat* | Când a fost fotografiată imaginea, așa cum a înregistrat camera |
| *Cameră* | Producătorul și modelul camerei |
| *Pixeli* | Lățimea și înălțimea ei, așa cum se vede (o imagine pe care camera a înregistrat-o ca rotită este afișată rotită) |

`Alt+B` (ordinea de sortare) are *după data fotografierii*: imaginile de la cea mai veche, apoi fișierele care nu spun
când au fost fotografiate.

Imaginile sunt citite doar cât timp este afișată una dintre aceste coloane sau panoul este sortat după data
fotografierii, așa că pluginul nu costă nimic într-un director în care nu le folosiți. Se citesc imagini JPEG, TIFF,
PNG, WebP și (cu pluginurile Pillow pentru ele) HEIC și AVIF.

## Redenumire după data fotografierii

Selectați imaginile și alegeți `Utilitare > Pluginuri > Fotografii (EXIF) > Redenumire după data fotografierii...`
sau aceeași intrare din meniul de clic dreapta al unei imagini (sub *Pluginuri*). Se deschide caseta Redenumire
multiplă (`Alt+A`) cu data fotografierii fiecărei imagini drept ora ei și masca de nume `[Y]-[M]-[D]_[h][m][s]`, așa
că `IMG_4021.jpg` devine `2026-07-14_183302.jpg`. Tot ce face caseta este acolo: schimbați masca
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), vedeți fiecare nume nou înainte să fie redenumit ceva și anulați redenumirea cu
`Ctrl+Z`. O imagine care nu spune când a fost fotografiată folosește ora fișierului ei.

Masca cu care ați început aici nu este păstrată ca masca proprie a casetei: următorul `Alt+A` pornește de la cea pe
care ați folosit-o ultima dată acolo.

## Transformarea imaginilor

Selectați imaginile și alegeți `Utilitare > Pluginuri > Fotografii (EXIF) > Transformare imagini...`:

| Opțiune | Ce face |
|---|---|
| *Rotire în poziția înregistrată de cameră* | Rotește fiecare imagine după cum a înregistrat camera că a fost ținută, ca să apară cu partea corectă în sus peste tot |
| *Micșorare* | Micșorează o imagine a cărei latură cea mai lungă depășește numărul de pixeli dat; una mai mică rămâne cum este |
| *Ștergere metadate* | Omite EXIF-ul (camera, setările, locul unde a fost fotografiată) și profilul de culoare. Faceți asta înainte de a partaja imagini |
| *Păstrare ore fișiere* | Fișierele noi păstrează orele de modificare ale originalelor |
| *Format fișier* | Salvează ca JPEG, PNG, WebP sau TIFF, ori fiecare în propriul format |
| *Calitate* | Pentru JPEG și WebP: 95 abia se deosebește de original, mai mic înseamnă fișier mai mic |
| *Scriere* | Peste originale sau ca fișiere noi cu sufixul adăugat la nume (`photo_edited.jpg`) |

Salvarea din nou a unui JPEG pierde puțină calitate de fiecare dată, orice s-ar alege. Conversia în alt format scrie un
fișier nou (`photo.png`) și lasă originalul. Fiecare imagine este scrisă întreagă sau deloc: una care eșuează este
listată la sfârșit, iar celelalte sunt făcute.
