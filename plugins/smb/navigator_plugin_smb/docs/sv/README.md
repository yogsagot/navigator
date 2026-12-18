# SMB (Windows-delning)

Insticksprogrammet SMB öppnar en Windows- eller Samba-delnings filer i en panel: bläddra, visa och redigera dem, och
kopiera dem in och ut med `F5`. Det behöver Python-paketet `smbprotocol`, som följer med när insticksprogrammet
installeras.

## Öppna en delning

`Verktyg > Länk > SMB (Windows-delning)...` (eller *SMB* under *Länk* i listan `Alt+F1`/`Alt+F2`) öppnar en
länkhanterare som de andra protokollens (Hjälpens sida *Anslutningar*). Det första namnet på raden *Delning/kat.* är
delningen, och det som följer en katalog i den: `public/docs`. Lämnad tom listar panelen serverns delningar.

Ett lösenord efterfrågas när servern vill ha ett, och kan sparas i skrivbordets nyckelring. Utan *Användare* ansluter
Navigator som gäst, eller med en Kerberos-biljett du redan har.

Från kommandoraden: `nav smb://user@server/share/dir`.

## Vad som fungerar

Listning, visning, redigering, kopiering in och ut, att skapa kataloger, byta namn och ta bort fungerar som på disken.
Windows-behörigheter visas inte och ändras inte.
