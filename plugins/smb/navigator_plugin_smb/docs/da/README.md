# SMB (Windows-deling)

SMB-pluginnet åbner en Windows- eller Samba-delings filer i et panel: gennemse dem, vis og rediger filer, og kopiér dem
ind og ud med `F5`. Det kræver Python-pakken `smbprotocol`, som installationen af pluginnet medbringer.

## Åbne en deling

`Værktøjer > Link > SMB (Windows-deling)...` (eller *SMB* under *Link* i listen fra `Alt+F1`/`Alt+F2`) åbner en
linkhåndtering som de andre protokollers (Hjælps side *Forbindelser*). Det første navn i linjen *Deling/mappe* er
delingen, og det, der følger efter, en mappe i den: `public/docs`. Står den tom, viser panelet serverens delinger.

En adgangskode spørges om, når serveren vil have en, og kan gemmes i skrivebordets nøglering. Uden *Bruger* forbinder
Navigator som gæst eller med en Kerberos-billet, du allerede har.

Fra kommandolinjen: `nav smb://user@server/share/dir`.

## Hvad virker

Visning af listen, visning, redigering, kopiering ind og ud, oprettelse af mapper, omdøbning og sletning virker som
på disken. Windows-rettigheder vises og ændres ikke.
