# FTP

De plugin FTP opent de bestanden van een FTP- of FTPS-server in een paneel: blader erdoor, bekijk en bewerk bestanden, en kopieer ze heen en terug met `F5`. Er hoeft niets voor geïnstalleerd te worden: FTP is onderdeel van Python.

## Een server openen

`Hulpmiddelen > Link > FTP...` (of *FTP* onder *Link* in de lijst van `Alt+F1`/`Alt+F2`) opent een verbindingsbeheerder zoals die van de andere protocollen (de helppagina *Verbindingen*), met één regel meer:

- *Versleutelen met TLS (FTPS)*: aangevinkt gaan de sessie en de gegevens over TLS (`ftps://`); niet aangevinkt is het gewone FTP (`ftp://`). Een nieuwe verbinding begint niet aangevinkt.

Met een lege *Gebruiker* wordt anoniem ingelogd. Om een wachtwoord wordt gevraagd als de server er een wil, en het kan in de sleutelbos van het bureaublad worden bewaard.

Vanaf de opdrachtregel: `nav ftp://user@host/dir` of `nav ftps://host/`.

## Wat werkt

Bestanden opsommen, bekijken, bewerken, heen en terug kopiëren, mappen maken, hernoemen, verwijderen en rechten wijzigen werken zoals op de schijf. Een server die zijn bestanden met `MLSD` opsomt, geeft hun exacte tijden; de `LIST` van een oudere server wordt zo goed mogelijk gelezen. Een verbinding die de server verbreekt, wordt opnieuw gemaakt.
