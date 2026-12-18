# rclone

rclone-pluginnet åbner ethvert remote, som `rclone` kender, i et panel -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, en WebDAV-server og omkring halvfjerds flere: gennemse dem, vis og rediger filer, og
kopiér dem ind og ud med `F5`. Det kræver kommandoen `rclone`; uden den er dets punkt gråt.

## Åbne et remote

`Værktøjer > Link > rclone-fjern...` (eller *rclone-fjern* under *Link* i listen fra `Alt+F1`/`Alt+F2`) åbner en
linkhåndtering som de andre protokollers (Hjælps side *Forbindelser*). Under dine gemte links viser den hvert remote,
som `rclone config` har sat op, med dets type; vælg et og *Forbind*. `Ctrl+R` læser listen igen.

- *Fjernlager* er remotets navn, præcis som `rclone config` navngav det.
- *Mappe* er, hvor panelet starter; tom er remotets rod.
- *Konfigurér...* kører `rclone config` i et vindue for at sætte remotes op, ændre dem eller fjerne dem.

En rclone-konfiguration, der gemmes krypteret, spørger om sin adgangskode én gang, og den kan gemmes i skrivebordets
nøglering.

Fra kommandolinjen: `nav rclone://REMOTE/dir`.

## Hvad virker

Visning af listen, visning, redigering, kopiering ind og ud, oprettelse af mapper, omdøbning og sletning virker som
på disken, så vidt tjenesten tillader det: på et remote, der ikke kan omdøbe en mappe, bliver mappen kopieret og
originalen slettet.
