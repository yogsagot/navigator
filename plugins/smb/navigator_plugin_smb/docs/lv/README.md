# SMB (Windows koplietojums)

SMB spraudnis atver panelī Windows vai Samba koplietojuma failus: tos var pārlūkot, skatīt un rediģēt, kā arī kopēt
failus turp un atpakaļ ar `F5`. Tam vajadzīga Python pakotne `smbprotocol`, ko atnes spraudņa instalēšana.

## Koplietojuma atvēršana

`Rīki > Savienojumi > SMB (Windows koplietojums)...` (vai *SMB* daļā *Savienojumi* lodziņā `Alt+F1`/`Alt+F2`) atver
savienojumu pārvaldnieku tādu pašu kā citiem protokoliem (palīdzības lapa *Savienojumi*). Rindas *Koplietojums/dir.*
pirmais nosaukums ir koplietojums, un tas, kas seko aiz tā, ir direktorija tajā: `public/docs`. Ja rinda atstāta
tukša, panelis uzskaita servera koplietojumus.

Parole tiek prasīta, kad serveris to vēlas, un to var glabāt darbvirsmas atslēgu saišķī. Ja *Lietotājs* atstāts
tukšs, Navigator pieslēdzas kā viesis vai ar Kerberos biļeti, kas jums jau ir.

No komandrindas: `nav smb://user@server/share/dir`.

## Kas darbojas

Saraksta nolasīšana, skatīšana, rediģēšana, kopēšana turp un atpakaļ, direktoriju veidošana, pārdēvēšana un dzēšana
darbojas kā uz diska. Windows atļaujas netiek ne rādītas, ne mainītas.
