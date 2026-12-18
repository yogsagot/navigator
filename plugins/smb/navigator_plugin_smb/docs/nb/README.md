# SMB (Windows-deling)

Utvidelsen SMB åpner filene i en Windows- eller Samba-deling i et panel: bla gjennom dem, vis og rediger filer, og kopier dem inn og ut med `F5`. Den trenger Python-pakken `smbprotocol`, som følger med når utvidelsen installeres.

## Åpne en deling

`Verktøy > Kobling > SMB (Windows-deling)...` (eller *SMB* under *Kobling* i `Alt+F1`/`Alt+F2`-listen) åpner en koblingsbehandler som for de andre protokollene (hjelpesiden *Tilkoblinger*). Det første navnet på linjen *Deling/mappe* er delingen, og det som følger etter, en mappe inni den: `public/docs`. Står den tom, viser panelet tjenerens delinger.

Det spørres om et passord når tjeneren vil ha et, og det kan lagres i skrivebordets nøkkelring. Uten *Bruker* kobler Navigator seg til som gjest, eller med en Kerberos-billett du allerede har.

Fra kommandolinjen: `nav smb://user@server/share/dir`.

## Hva som virker

Listing, visning, redigering, kopiering inn og ut, oppretting av mapper, endring av navn og sletting virker som på disken. Windows-tillatelser vises ikke og endres ikke.
