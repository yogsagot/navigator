# Varukoopiad

Plugin backups avab paneelil hoidlaid, mille on loonud [restic](https://restic.net) või
[BorgBackup](https://www.borgbackup.org). Hoidla hetktõmmised on loetletud kataloogidena ja igaühe sees on see, mille
see salvestas. `F3` näitab faili sellisena, nagu see tollal oli, ja `F5` kopeerib faile ja katalooge teisele paneelile:
saate taastada ainult selle, mida vajate, ilma tervet hetktõmmist taastamata. Hoidlas ei saa siit midagi muuta.

Plugin käivitab ise käsu `restic` või `borg`, nii et see, mida kasutate, peab olema paigaldatud. Kui käsk puudub, on
selle menüükirje hall ja ütleb, mida paigaldada.

## Hoidla avamine

- `Tööriistad > Ühendus > restic-hoidla...` või `borg-hoidla...`, või samad kirjed `Alt+F1`/`Alt+F2` loendi osas
  *Ühendus*. Sisestage hoidla nii, nagu annaksite selle tööriistale: kataloog, näiteks `/srv/backup`, või kaughoidla,
  näiteks `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` või `ssh://ann@nas/./borg`.
- Paneelil hoidla kataloogil kontekstimenüü (paremklõps) kirje *Pluginad > Ava varukoopiate hoidlana*.

`Alt+H` (Katkesta ühendus) sulgeb selle, nagu iga ühenduse.

## Mida näidatakse

| Kus | Mis |
|---|---|
| Juur | restic: iga hetktõmmis, nimetatud selle tegemise aja ja lühikese ID järgi (`2026-12-08_101500_ab12cd34`). borg: iga arhiiv oma nimega |
| Hetktõmmise sees | Failid ja kataloogid, mille see salvestas, koos suuruste, aegade ja õigustega; lingid näitavad, kuhu need osutasid |

restic loetleb korraga ühe kataloogi, nii et isegi tohutu hetktõmmis avaneb kiiresti. borg saab arhiivi loetleda ainult
tervikuna, nii et esimene samm borg-arhiivi sisse loeb kõik selle failinimed (üks kord: loend jäetakse alles). Suure
arhiivi puhul võib see võtta aega.

`F3` toob kõigepealt kogu faili, sest kumbki tööriist ei oska lugeda faili osa.

## Paroolid

Kui hoidla on krüptitud, küsib Navigator selle parooli (borg nimetab seda paroolifraasiks) ja *Salvesta võtmerõngasse*
hoiab seda töölaua võtmerõngas. Tööriistani jõuab see keskkonna kaudu (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), mitte
kunagi käsureal, mida teised programmid näha võiksid.

Kui teie keskkond annab tööriistale parooli juba ette (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` jms), ei küsita midagi.

Plugin loeb restic-hoidlaid neid lukustamata (`--no-lock`), nii et see saab neid sirvida ka siis, kui varundus
parajasti käib. borg'i puhul kasutatakse 1.x käsurida.
