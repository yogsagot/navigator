# Staðir aðrir en diskurinn

Spjald getur sýnt meira en möppur disksins þíns. Hvar sem það er eru skrár skoðaðar, þeim breytt, þær afritaðar og
þeim eytt á sama hátt.

## Safnskrár

`Enter` á safnskrá, eins og zip- eða tar-skrá, fer inn í hana eins og hún væri mappa. Afritaðu skrár út úr henni,
eða inn í hana, með `F5`. [Safnskrár](archives.md) fjallar um gerð og úrpökkun.

## Netþjónar, gámar og tæki

*Tól > Tenging* opnar spjald á annarri vél eða þjónustu. Hver færsla geymir lista yfir tengingarnar sem þú hefur
gert, til að tengjast aftur; [Tengingar](connections.md) lýsir glugga hennar.

| Færsla | Hverju hún nær til |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Netþjóns yfir SSH |
| *FTP* | FTP- eða FTPS-netþjóns |
| *SMB* | Windows-deilingar |
| *S3* | Fötu í S3 eða samhæfri þjónustu |
| *Docker-gámur*, *Podman-gámur* | Skránna inni í gámi sem er í gangi |
| *Android-tæki* | Síma eða spjaldtölvu, yfir `adb` |
| *rclone-fjarstaður* | Hvaða fjarstað sem er settur upp í `rclone`, eins og Google Drive eða Dropbox |
| *GVfs/KIO-tenging* | Því sem skjáborðið nær til, eins og síma yfir MTP eða WebDAV-netþjóns |

Færsla er grá þegar forritið sem hún þarfnast er ekki uppsett; ábendingin hennar nefnir forritið.

Þú getur líka skrifað vistfang þar sem beðið er um möppu, eins og `sftp://user@host/dir` eða `smb://host/share`.

*Tól > Fjarskel* opnar skel á netþjóninum, í gámnum eða á tækinu. *Tól > Aftengja*, `Alt+H`, lokar tengingu; spjald
sem sýndi hana fer aftur á diskinn.

## Drif

*Diskur > Drif* telur upp diska og færanlega miðla og tengir þá, aftengir og spýtir þeim út.

![Glugginn Drif: þrjú drif með tegund þeirra, hversu full þau eru, og laust pláss og stærð](shots/volumes.svg)

### Diskmyndir

`Enter` á diskmynd, `.iso`- eða `.img`-skrá, eða *Diskur > Tengja diskmynd* með bendilinn á einni, tengir hana
skrifvarða og opnar hana í spjaldinu. *Diskur > Aftengja diskmynd*, í myndinni eða á henni, aftengir hana aftur og
fer með spjöldin sem voru inni í henni aftur á myndskrána. Þetta krefst udisks2, sem flest skjáborð keyra; *ENTER
tengir diskmyndir* á síðunni [Skráaspjöld](settings.md#skráaspjöld) í stillingunum slekkur á hlut `Enter`.

## Ruslafatan

![Ruslafatan í spjaldi: mappa og fjórar skrár sem var eytt, og hvaðan sú undir bendlinum kom og hvenær henni var eytt](shots/trash.svg)

`F8` færir skrár á disknum í ruslið í stað þess að eyða þeim þegar *F8 færir í rusl* er hakað á síðunni
[Skráaspjöld](settings.md#skráaspjöld) í stillingunum. Glugginn [Eyðing](file-operations.md#eyða) hefur þá *Í
ruslið* hakað; taktu hakið af til að eyða skránum fyrir fullt og allt. [Afturkalla](file-operations.md#afturkalla),
`Ctrl+Z`, tekur síðustu færslu í ruslið til baka.

*Diskur > Ruslafata*, eða tvísmellur á ruslatunnuna, sýnir skrárnar í ruslinu í virka spjaldinu. Línan undir
spjaldinu segir hvaðan skráin undir bendlinum kom og hvenær henni var eytt.

- *Skrá > Endurheimta úr rusli* setur völdu skrárnar aftur þangað sem þær komu frá.
- `F8` þar eyðir þeim fyrir fullt og allt.
- `F5` afritar þær út, eins og úr hvaða möppu sem er.

*Diskur > Tæma ruslið* eyðir öllu í ruslinu fyrir fullt og allt, eftir að hafa spurt.

## Bókamerki

`Alt+F1` og `Alt+F2` opna lista yfir möppur með bókamerki fyrir vinstra og hægra spjaldið, og `Alt+C` fyrir það
virka. [Bókamerki](bookmarks.md) hefur lykla listans.
