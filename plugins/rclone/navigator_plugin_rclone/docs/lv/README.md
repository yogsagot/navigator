# rclone

rclone spraudnis atver panelī jebkuru attālo krātuvi, ko pazīst `rclone`: Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, WebDAV serveri un vēl kādus septiņdesmit citus. Tās var pārlūkot, failus skatīt un
rediģēt, kā arī kopēt failus turp un atpakaļ ar `F5`. Vajadzīga komanda `rclone`; bez tās ieraksts ir pelēks.

## Attālās krātuves atvēršana

`Rīki > Savienojumi > rclone krātuve...` (vai *rclone krātuve* daļā *Savienojumi* lodziņā `Alt+F1`/`Alt+F2`) atver
savienojumu pārvaldnieku tādu pašu kā citiem protokoliem (palīdzības lapa *Savienojumi*). Zem jūsu saglabātajiem
savienojumiem tas uzskaita visas attālās krātuves, ko iestatījis `rclone config`, ar to veidu; izvēlieties vienu un
spiediet *Savienot*. `Ctrl+R` nolasa sarakstu vēlreiz.

- *Attālā krātuve* ir attālās krātuves nosaukums, tieši tāds, kādu tai devis `rclone config`.
- *Direktorija* ir vieta, kur panelis sākas; tukša nozīmē attālās krātuves sakni.
- *Konfigurēt...* palaiž `rclone config` logā, lai iestatītu, mainītu vai noņemtu attālās krātuves.

Šifrēti glabāta rclone konfigurācija paroli prasa vienreiz, un to var glabāt darbvirsmas atslēgu saišķī.

No komandrindas: `nav rclone://REMOTE/dir`.

## Kas darbojas

Saraksta nolasīšana, skatīšana, rediģēšana, kopēšana turp un atpakaļ, direktoriju veidošana, pārdēvēšana un dzēšana
darbojas kā uz diska, ciktāl pakalpojums to atļauj: attālajā krātuvē, kas nevar pārdēvēt direktoriju, direktorija
tiek nokopēta un oriģināls izdzēsts.
