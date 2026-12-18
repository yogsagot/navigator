# rclone

De plugin rclone opent elke remote die `rclone` kent in een paneel — Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, een WebDAV-server en zo'n zeventig andere: blader erdoor, bekijk en bewerk bestanden, en kopieer ze heen en terug met `F5`. Hij heeft de opdracht `rclone` nodig; zonder die is zijn menu-item grijs.

## Een remote openen

`Hulpmiddelen > Link > rclone-remote...` (of *rclone-remote* onder *Link* in de lijst van `Alt+F1`/`Alt+F2`) opent een verbindingsbeheerder zoals die van de andere protocollen (de helppagina *Verbindingen*). Onder uw opgeslagen verbindingen toont hij elke remote die `rclone config` heeft ingesteld, met zijn soort; kies er een en *Verbinden*. `Ctrl+R` leest de lijst opnieuw.

- *Remote* is de naam van de remote, precies zoals `rclone config` hem noemde.
- *Map* is waar het paneel begint; leeg is de root van de remote.
- *Configureren...* voert `rclone config` uit in een venster, om remotes in te stellen, te wijzigen of te verwijderen.

Een rclone-configuratie die versleuteld wordt bewaard, vraagt één keer om haar wachtwoord, en dat kan in de sleutelbos van het bureaublad worden bewaard.

Vanaf de opdrachtregel: `nav rclone://REMOTE/dir`.

## Wat werkt

Opsommen, bekijken, bewerken, heen en terug kopiëren, mappen maken, hernoemen en verwijderen werken zoals op de schijf, voor zover de dienst het toelaat: bij een remote die een map niet kan hernoemen, wordt de map gekopieerd en het origineel verwijderd.
