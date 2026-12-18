# SMB (Windows kūplītuojums)

SMB spraudnis attaisa panelī Windows voi Samba kūplītuojuma failus: jūs var puorlyukuot, apsavērt i redigēt, i
kopēt failus turp i atpakaļ ar `F5`. Vajag Python pakūtnis `smbprotocol`, kū atnas spraudņa instalēšona.

## Kūplītuojuma attaiseišona

`Reiki > Savīnuojumi > SMB (Windows kūplītuojums)...` (voi *SMB* daļā *Savīnuojumi* lūgā `Alt+F1`/`Alt+F2`)
attaisa savīnuojumu puorvaldnīku taidu pošu kai cytim protokolim (Paleiga lopa *Savīnuojumi*). Rindys
*Kūplītuojums/dir.* pyrmais nūsaukums ir kūplītuojums, a tys, kas seik piec juo, ir direktoreja tymā: `public/docs`.
Ka rinda palikta tukša, panelis puorskaita servera kūplītuojumus.

Parole teik vaicuota, kod servers jū grib, i jū var glabuot dorbavērsmys atslāgu saiškī. Ka *Lītuotuojs* palikts
tukšs, Navigator pīsaslēdz kai vīsis voi ar Kerberos biļeti, kura jums jau ir.

Nu komandrindys: `nav smb://user@server/share/dir`.

## Kas dorbojās

Saroksta nūlaseišona, apsavieršona, redigēšona, kopēšona turp i atpakaļ, direktoreju taiseišona, puorsaukšona i
dzēšona dorbojās kai diskā. Windows atļaujis nateik ni ruodeitys, ni maineitys.
