# Fotod

Plugin photos näitab paneelidel, mida pildi EXIF ütleb, nimetab pildid ümber selle järgi, millal need pildistati, ja teisendab korraga palju pilte. See vajab Pythoni pilditeeki Pillow (`pip install Pillow`); ilma selleta on käsud hallid ja ütlevad seda.

## Paneelidel

Dialoogis *Veergude seadistus* (`Alt+K`) on detailse vaate jaoks kolm veergu, mis on alguses väljas:

| Veerg | Mida see näitab |
|---|---|
| *Pildistatud* | Millal pilt tehti, nii nagu kaamera selle salvestas |
| *Kaamera* | Kaamera tootja ja mudel |
| *Pikslid* | Pildi laius ja kõrgus nii, nagu seda nähakse (pilti, mille kaamera salvestas pööratuna, näidatakse pööratuna) |

`Alt+B` (järjestus) pakub valikut *pildistamise kuupäeva järgi*: pildid alates vanimast, seejärel failid, mis ei ütle, millal need pildistati.

Pilte loetakse ainult siis, kui mõni neist veergudest on näha või paneel on sorditud pildistamise kuupäeva järgi, nii et kataloogis, kus te neid ei kasuta, ei maksa plugin midagi. Loetakse JPEG-, TIFF-, PNG- ja WebP-pilte ning (Pillow' vastavate pluginatega) HEIC- ja AVIF-pilte.

## Ümbernimetamine pildistamise kuupäeva järgi

Märkige pildid ja valige `Tööriistad > Pluginad > Fotod (EXIF) > Nimeta pildistamise kuupäeva järgi ümber...` või sama kirje pildi paremklõpsumenüüs (all *Pluginad*). See avab mitme faili ümbernimetamise kasti (`Alt+A`), kus iga pildi ajaks on selle pildistamise kuupäev ja nimemaskiks `[Y]-[M]-[D]_[h][m][s]`, nii et `IMG_4021.jpg` muutub nimeks `2026-07-14_183302.jpg`. Kõik, mida kast teeb, on olemas: muutke maski (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), vaadake iga uut nime enne, kui midagi ümber nimetatakse, ja võtke ümbernimetamine tagasi klahviga `Ctrl+Z`. Pilt, mis ei ütle, millal see pildistati, kasutab oma faili aega.

Mask, millega siin alustasite, ei jää kasti enda maskiks: järgmine `Alt+A` alustab sellest, mida seal viimati kasutasite.

## Piltide teisendamine

Märkige pildid ja valige `Tööriistad > Pluginad > Fotod (EXIF) > Teisenda pilte...`:

| Valik | Mida see teeb |
|---|---|
| *Pööra püsti* | Pöörab iga pildi nii, nagu kaamera salvestas, et seda hoiti, nii et see on igal pool õiget pidi |
| *Vähenda* | Vähendab pilti, mille pikim külg ületab antud pikslite arvu; väiksem jäetakse nii, nagu see on |
| *Eemalda metaandmed* | Jätab välja EXIF-i (kaamera, seaded, pildistamise koht) ja värviprofiili. Tehke seda enne piltide jagamist |
| *Hoia failide ajad* | Uued failid säilitavad originaalide muutmisajad |
| *Failivorming* | Salvestab JPEG-, PNG-, WebP- või TIFF-vormingus või igaühe tema enda vormingus |
| *Kvaliteet* | JPEG-i ja WebP jaoks: 95 on originaalist vaevu eristatav, madalam annab väiksema faili |
| *Kirjuta* | Originaalide peale või uute failidena, mille nimele on lisatud järelliide (`photo_edited.jpg`) |

JPEG-i uuesti salvestamine kaotab iga kord veidi kvaliteeti, olenemata sellest, mis on valitud. Teise vormingusse teisendamine kirjutab uue faili (`photo.png`) ja jätab originaali alles. Iga pilt kirjutatakse kas tervikuna või üldse mitte: ebaõnnestunud pilt loetletakse lõpus ja ülejäänud tehakse valmis.
