# FTP

Insticksprogrammet FTP öppnar en FTP- eller FTPS-servers filer i en panel: bläddra, visa och redigera dem, och
kopiera dem in och ut med `F5`. Det behöver inget installerat: FTP är en del av Python.

## Öppna en server

`Verktyg > Länk > FTP...` (eller *FTP* under *Länk* i listan `Alt+F1`/`Alt+F2`) öppnar en länkhanterare som de andra
protokollens (Hjälpens sida *Anslutningar*), med en rad till:

- *Kryptera med TLS (FTPS)*: markerad går sessionen och data över TLS (`ftps://`); avmarkerad, vanlig FTP
  (`ftp://`). En ny länk börjar avmarkerad.

En *Användare* som lämnas tom loggar in som anonymous. Ett lösenord efterfrågas när servern vill ha ett, och kan
sparas i skrivbordets nyckelring.

Från kommandoraden: `nav ftp://user@host/dir`, eller `nav ftps://host/`.

## Vad som fungerar

Listning, visning, redigering, kopiering in och ut, att skapa kataloger, byta namn, ta bort och ändra behörigheter
fungerar som på disken. En server som listar sina filer med `MLSD` ger deras exakta tider; en äldre servers `LIST`
läses så gott det går. En anslutning som servern bryter upprättas igen.
