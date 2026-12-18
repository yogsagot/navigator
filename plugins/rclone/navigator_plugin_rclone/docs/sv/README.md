# rclone

Insticksprogrammet rclone öppnar vilken fjärr som helst som `rclone` känner till i en panel -- Google Drive,
OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, en WebDAV-server och ett sjuttiotal till: bläddra i dem, visa och
redigera filer, och kopiera dem in och ut med `F5`. Det behöver kommandot `rclone`; utan det är dess alternativ grått.

## Öppna en fjärr

`Verktyg > Länk > rclone-fjärr...` (eller *rclone-fjärr* under *Länk* i listan `Alt+F1`/`Alt+F2`) öppnar en
länkhanterare som de andra protokollens (Hjälpens sida *Anslutningar*). Under dina sparade länkar listar den varje
fjärr som `rclone config` har ställt in, med dess typ; välj en och tryck på *Anslut*. `Ctrl+R` läser listan igen.

- *Fjärrlager* är fjärrens namn, precis som `rclone config` namngav den.
- *Katalog* är där panelen börjar; tomt är fjärrens rot.
- *Konfigurera...* kör `rclone config` i ett fönster, för att ställa in fjärrar, ändra dem eller ta bort dem.

En rclone-konfiguration som hålls krypterad frågar efter sitt lösenord en gång, och det kan sparas i skrivbordets
nyckelring.

Från kommandoraden: `nav rclone://REMOTE/dir`.

## Vad som fungerar

Listning, visning, redigering, kopiering in och ut, att skapa kataloger, byta namn och ta bort fungerar som på
disken, så långt tjänsten tillåter: en fjärr som inte kan byta namn på en katalog får den kopierad och originalet
borttaget.
