# Myndir

Viðbótin photos sýnir á spjöldunum hvað EXIF myndar segir, endurnefnir myndir eftir því hvenær þær voru teknar og
umbreytir mörgum myndum í einu. Hún þarf Pillow, myndvinnslusafn Python (`pip install Pillow`); án þess eru
skipanirnar gráar og segja frá því.

## Á spjöldunum

Glugginn *Dálkastillingar* (`Alt+K`) býður þrjá dálka fyrir nákvæmu sýnina, óvirka í fyrstu:

| Dálkur | Hvað hann sýnir |
|---|---|
| *Tekin* | Hvenær myndin var tekin, eins og myndavélin skráði það |
| *Myndavél* | Framleiðandi og gerð myndavélarinnar |
| *Dílar* | Breidd hennar og hæð, eins og hún sést (mynd sem myndavélin skráði sem snúna er sýnd snúin) |

`Alt+B` (röð) býður *eftir tökudegi*: myndirnar frá þeirri elstu, síðan skrárnar sem segja ekki hvenær þær voru
teknar.

Myndirnar eru aðeins lesnar á meðan einn þessara dálka er sýndur, eða spjaldinu er raðað eftir tökudegi, svo
viðbótin kostar ekkert í möppu þar sem þú notar þá ekki. JPEG-, TIFF-, PNG-, WebP- og (með viðbótum Pillow fyrir
þær) HEIC- og AVIF-myndir eru lesnar.

## Endurnefna eftir tökudegi

Veldu myndirnar og veldu `Tól > Viðbætur > Myndir (EXIF) > Endurnefna eftir tökudegi...`, eða sama atriði í
hægrismellivalmynd myndar (undir *Viðbætur*). Það opnar fjöl-endurnefnagluggann (`Alt+A`) með tökudegi hverrar
myndar sem tíma hennar og nafnamynstrinu `[Y]-[M]-[D]_[h][m][s]`, svo `IMG_4021.jpg` verður
`2026-07-14_183302.jpg`. Allt sem glugginn gerir er til staðar: að breyta mynstrinu (`[Y][M][D]_[C:3]`,
`[N]_[Y]`...), að sjá hvert nýtt nafn áður en nokkuð er endurnefnt og að afturkalla endurnefninguna með `Ctrl+Z`.
Mynd sem segir ekki hvenær hún var tekin notar tíma skrárinnar.

Mynstrið sem þú byrjaðir með hér er ekki geymt sem mynstur gluggans sjálfs: næsta `Alt+A` byrjar á því sem þú
notaðir þar síðast.

## Umbreyta myndum

Veldu myndirnar og veldu `Tól > Viðbætur > Myndir (EXIF) > Umbreyta myndum...`:

| Val | Hvað það gerir |
|---|---|
| *Rétta af* | Snýr hverri mynd eins og myndavélin skráði að henni var haldið, svo hún snúi rétt alls staðar |
| *Minnka* | Minnkar mynd þar sem lengsta hliðin er lengri en uppgefinn fjöldi díla; minni mynd er látin óbreytt |
| *Fjarlægja lýsigögn* | Sleppir EXIF (myndavél, stillingum, staðnum þar sem hún var tekin) og litasniðinu. Gerðu þetta áður en þú deilir myndum |
| *Halda skráartímum* | Nýju skrárnar halda breytingartímum frumritanna |
| *Skráarsnið* | Vistar sem JPEG, PNG, WebP eða TIFF, eða hverja á sínu eigin sniði |
| *Gæði* | Fyrir JPEG og WebP: 95 er varla hægt að greina frá frumritinu, lægra er minna |
| *Skrifa* | Yfir frumritin, eða sem nýjar skrár með viðskeytinu bætt við nafnið (`photo_edited.jpg`) |

Að vista JPEG aftur tapar dálitlum gæðum í hvert sinn, hvað sem er valið. Að umbreyta í annað snið skrifar nýja skrá
(`photo.png`) og skilur frumritið eftir. Hver mynd er skrifuð í heilu lagi eða alls ekki: sú sem mistekst er talin
upp í lokin og hinar eru kláraðar.
