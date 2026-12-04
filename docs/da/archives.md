# Arkiver

Navigator viser et arkiv som en mappe: `Enter` på en zip- eller tar-fil går ind i den, og filerne i den kan vises og
kopieres ud som alle andre. Denne side handler om at åbne, oprette og udpakke arkiver.

## Åbn et arkiv

![En zip-fil åbnet i et panel i detaljeret visning: dens mapper og filer med størrelse, pakket størrelse, forhold og dato samt pakket størrelse og forhold for filen under markøren](shots/open-archive.svg)

`Enter` eller `Ctrl+PgDn` på et arkiv går ind i det; `..` øverst i det fører ud igen. `Enter` genkender et arkiv på
dets navn: `.zip`, `.tar.gz`, `.7z`, `.deb` og lignende. *Fil > Arkiv > Åbn arkiv*, eller `Ctrl+PgDn`, åbner filen
under markøren som et arkiv, uanset hvad den hedder, og det er sådan, man kigger ind i et statisk bibliotek (`.a`)
eller et AppImage, som `Enter` ellers ville køre. Hvis *ENTER åbner arkiv* er fjernet på siden
[Filpaneler](settings.md#filpaneler) i indstillingerne, gør kun `Ctrl+PgDn` det.

Indeni kopierer `F5` filer ud. Hvor formatet kan ændres, sletter `F8` filer, og der kan også kopieres filer ind. Den
detaljerede visning viser hver fils pakkede størrelse og hvor meget den er pakket.

| Format | Hvad det kræver | Kan ændres |
|---|---|---|
| ZIP, TAR og TAR pakket med gzip, bzip2 eller xz | Intet | Ja |
| En enkelt fil pakket med gzip, bzip2, xz eller lzma | Intet | Kun den ene fil |
| TAR eller en enkelt fil pakket med zstd | Programmet `zstd`, før Python 3.14 | Ja; en enkelt fil, kun den fil |
| 7Z | 7-Zip (`7z`, `7zz` eller `7za`) | Ja |
| RAR | `unrar` eller 7-Zips `7z` eller `7zz` | Kun med RARLABs `rar` |
| Debian- og RPM-pakker, CPIO, statiske biblioteker (`.a`) | Intet | Nej |
| SquashFS-aftryk og AppImages | `unsquashfs` fra squashfs-tools | Nej |

Når et program mangler, siger `Enter`, hvilket der skal installeres, i stedet for at køre filen. Et arkiv med
adgangskode beder om den.

## Test et arkiv

*Fil > Arkiv > Test arkiv* inde i et arkiv læser de valgte filer igennem og kontrollerer hver enkelt, eller hele
arkivet, når markøren står på `..`, og intet er markeret. En fil, der ikke består kontrollen, bliver nævnt ved navn.
*Kun test* i boksen [Udpak](#udpak-filer) gør det samme udefra.

## Opret et arkiv

`Shift+F1`, eller *Fil > Arkiv > Opret arkiv*, pakker markeringen i et nyt arkiv.

![Boksen Opret arkiv: arkivets navn, dets type, komprimeringen og tre indstillinger](shots/create-archive.svg)

- *Arkivér til* er arkivets navn. Linjen åbner på det andet panels mappe; et navn uden mappe opretter arkivet i den
  nuværende. *Træ* vælger mappen fra et træ. Hvis arkivet allerede findes, bliver du spurgt, om der skal føjes til
  det, eller om det skal erstattes.
- *Arkivtype* vælger formatet. Navnets endelse følger typen, og når du skriver en endelse, vælges typen. En type,
  der kræver et program, du ikke har installeret, er nedtonet, og linjen over knapperne siger hvilket.
- *Komprimering* afvejer tid mod størrelse, fra *Ingen* til *Ultra*. Niveauer, et format ikke har, er nedtonede; et
  almindeligt TAR har ingen.
- *Adgangskode* krypterer arkivet. Den er tilgængelig for ZIP og 7Z, når 7-Zip er installeret, og for RAR. Du
  bliver bedt om at skrive den en gang til.

Indstillinger:

- *Gem stinavne* beholder hver fils mapper inde i arkivet, ikke kun dens navn.
- *Flyt filer* sletter filerne, når de er i arkivet.
- *Følg symlinks* pakker det, et link peger på, ikke selve linket.

## Udpak filer

![Boksen Udpak filer: hvor der skal udpakkes til, Udpak med stinavne afkrydset, Kun test og knapperne OK, Annuller, Træ og Hjælp](shots/extract.svg)

`Shift+F2` på et arkiv, eller *Fil > Arkiv > Udpak arkiv*, pakker det ud i den mappe, du angiver. Inde i et arkiv
pakker *Udpak til* markeringen ud.

- *Udpak med stinavne* opretter arkivets mapper. Uden den lægges hver fil direkte i målmappen.
- *Kun test* kontrollerer arkivet for fejl og skriver intet.

*Træ* vælger målmappen fra et træ.
