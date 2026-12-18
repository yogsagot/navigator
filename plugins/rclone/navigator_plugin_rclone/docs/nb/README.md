# rclone

Utvidelsen rclone åpner enhver remote som `rclone` kjenner, i et panel — Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, en WebDAV-tjener og rundt sytti til: bla gjennom dem, vis og rediger filer, og kopier dem inn og ut med `F5`. Den trenger kommandoen `rclone`; uten den er menypunktet grått.

## Åpne en remote

`Verktøy > Kobling > rclone-fjern...` (eller *rclone-fjern* under *Kobling* i `Alt+F1`/`Alt+F2`-listen) åpner en koblingsbehandler som for de andre protokollene (hjelpesiden *Tilkoblinger*). Under de lagrede koblingene dine viser den hver remote som `rclone config` har satt opp, med typen sin; velg en og *Koble til*. `Ctrl+R` leser listen på nytt.

- *Fjernlager* er navnet på remoten, nøyaktig slik `rclone config` navnga den.
- *Mappe* er der panelet starter; tom betyr remotens rot.
- *Konfigurer...* kjører `rclone config` i et vindu, for å sette opp remoter, endre dem eller fjerne dem.

En rclone-konfigurasjon som holdes kryptert, spør om passordet sitt én gang, og det kan lagres i skrivebordets nøkkelring.

Fra kommandolinjen: `nav rclone://REMOTE/dir`.

## Hva som virker

Listing, visning, redigering, kopiering inn og ut, oppretting av mapper, endring av navn og sletting virker som på disken, så langt tjenesten tillater det: på en remote som ikke kan gi en mappe nytt navn, blir mappen kopiert og originalen slettet.
