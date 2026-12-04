# Arkiver

Navigator viser et arkiv som en mappe: `Enter` på en zip- eller tar-fil går inn i den, og filene i den kan vises og
kopieres ut som alle andre. Denne siden handler om å åpne, lage og pakke ut arkiver.

## Åpne et arkiv

![En zip-fil åpnet i et panel i detaljert visning: mappene og filene med størrelse, pakket størrelse, forhold og dato, og pakket størrelse og forhold for filen under markøren](shots/open-archive.svg)

`Enter` eller `Ctrl+PgDn` på et arkiv går inn i det; `..` øverst går ut igjen. `Enter` kjenner igjen et arkiv på
navnet: `.zip`, `.tar.gz`, `.7z`, `.deb` og lignende. *Fil > Arkiv > Åpne arkiv*, eller `Ctrl+PgDn`, åpner filen under
markøren som et arkiv uansett navn, og slik ser du inni et statisk bibliotek (`.a`) eller et AppImage, som `Enter`
ville kjørt. Når *ENTER åpner arkiv* er avmerket på siden [Filpaneler](settings.md#filpaneler) i innstillingene,
er det bare `Ctrl+PgDn` som gjør det.

Inne i arkivet kopierer `F5` filer ut. Der formatet kan endres, sletter `F8` filer, og filer kan også kopieres inn.
Detaljert visning viser hver fils pakkede størrelse og hvor mye den ble pakket.

| Format | Hva det trenger | Kan endres |
|---|---|---|
| ZIP, TAR, og TAR pakket med gzip, bzip2 eller xz | Ingenting | Ja |
| Én enkelt fil pakket med gzip, bzip2, xz eller lzma | Ingenting | Bare den ene filen |
| TAR eller én enkelt fil pakket med zstd | Programmet `zstd`, før Python 3.14 | Ja; en enkelt fil, bare den filen |
| 7Z | 7-Zip (`7z`, `7zz` eller `7za`) | Ja |
| RAR | `unrar`, eller 7-Zips `7z` eller `7zz` | Bare med RARLABs `rar` |
| Debian- og RPM-pakker, CPIO, statiske biblioteker (`.a`) | Ingenting | Nei |
| SquashFS-avbilder og AppImage | `unsquashfs`, fra squashfs-tools | Nei |

Når et program mangler, sier `Enter` hvilket som må installeres i stedet for å kjøre filen. Et arkiv med passord ber
om det.

## Test et arkiv

*Fil > Arkiv > Test arkiv*, inne i et arkiv, leser gjennom de valgte filene og kontrollerer hver av dem, eller hele
arkivet når markøren står på `..` og ingenting er merket. En fil som ikke består kontrollen, nevnes ved navn. *Bare
test* i boksen [Pakk ut](#pakk-ut-filer) gjør det samme utenfra.

## Opprett et arkiv

`Shift+F1`, eller *Fil > Arkiv > Opprett arkiv*, pakker utvalget inn i et nytt arkiv.

![Boksen Opprett arkiv: arkivets navn, typen, komprimeringen og tre valg](shots/create-archive.svg)

- *Arkiver til* er arkivets navn. Linjen åpner på det andre panelets mappe; et navn uten mappe lager arkivet i den
  gjeldende. *Tre* velger mappen fra et tre. Finnes arkivet allerede, blir du spurt om du vil legge til i det eller
  erstatte det.
- *Arkivtype* velger formatet. Endelsen på navnet følger typen, og når du skriver en endelse, velges typen. En type
  som trenger et program du ikke har installert, er nedtonet, og linjen over knappene sier hvilket.
- *Komprimering* veksler tid mot størrelse, fra *Ingen* til *Ultra*. Nivåer et format ikke har, er nedtonet; en ren
  TAR har ingen.
- *Passord* krypterer arkivet. Det er tilgjengelig for ZIP og 7Z når 7-Zip er installert, og for RAR. Du blir bedt
  om å skrive det en gang til.

Valg:

- *Lagre stinavn* beholder hver fils mapper inne i arkivet, ikke bare navnet.
- *Flytt filer* sletter filene når de er i arkivet.
- *Følg symlenker* pakker det en lenke peker på, ikke selve lenken.

## Pakk ut filer

![Boksen Pakk ut filer: hvor det skal pakkes ut, Pakk ut med stinavn avmerket, Bare test, og knappene OK, Avbryt, Tre og Hjelp](shots/extract.svg)

`Shift+F2` på et arkiv, eller *Fil > Arkiv > Pakk ut arkiv*, pakker det ut i mappen du oppgir. Inne i et arkiv
pakker *Pakk ut til* ut utvalget.

- *Pakk ut med stinavn* lager arkivets mapper. Uten det havner hver fil rett i målmappen.
- *Bare test* kontrollerer arkivet for feil og skriver ingenting.

*Tre* velger målmappen fra et tre.
