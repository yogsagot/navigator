# SMB (Windows-share)

De plugin SMB opent de bestanden van een Windows- of Samba-share in een paneel: blader erdoor, bekijk en bewerk bestanden, en kopieer ze heen en terug met `F5`. Hij heeft het Python-pakket `smbprotocol` nodig, dat met de plugin mee wordt geïnstalleerd.

## Een share openen

`Hulpmiddelen > Link > SMB (Windows-share)...` (of *SMB* onder *Link* in de lijst van `Alt+F1`/`Alt+F2`) opent een verbindingsbeheerder zoals die van de andere protocollen (de helppagina *Verbindingen*). De eerste naam op de regel *Share/map* is de share, en wat erop volgt een map daarbinnen: `public/docs`. Blijft die leeg, dan toont het paneel de shares van de server.

Om een wachtwoord wordt gevraagd als de server er een wil, en het kan in de sleutelbos van het bureaublad worden bewaard. Zonder *Gebruiker* maakt Navigator verbinding als gast, of met een Kerberos-ticket dat u al hebt.

Vanaf de opdrachtregel: `nav smb://user@server/share/dir`.

## Wat werkt

Bestanden opsommen, bekijken, bewerken, heen en terug kopiëren, mappen maken, hernoemen en verwijderen werken zoals op de schijf. Windows-rechten worden niet getoond of gewijzigd.
