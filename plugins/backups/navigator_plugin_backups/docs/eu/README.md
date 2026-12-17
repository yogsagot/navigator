# Babeskopiak

backups osagarriak [restic](https://restic.net) eta [BorgBackup](https://www.borgbackup.org) biltegiak panel batean
irekitzen ditu. Biltegi baten une-argazkiak karpeta gisa zerrendatzen dira, eta bakoitzaren barruan gorde zuena dago.
`F3` teklak fitxategi bat garai hartan zen bezala erakusten du, eta `F5` teklak fitxategiak eta karpetak beste panelera
kopiatzen ditu: behar duzuna bakarrik leheneratu dezakezu, une-argazki osoa leheneratu gabe. Hemendik ezin da biltegiko
ezer aldatu.

Osagarriak berak exekutatzen du `restic` edo `borg`; beraz, erabiltzen duzuna instalatuta egon behar da. Komando bat
falta denean, haren menu-sarrera grisez agertzen da, eta zer instalatu behar den esaten du.

## Biltegi bat irekitzea

- `Tresnak > Esteka > restic biltegia...` edo `borg biltegia...`, edo sarrera berak `Alt+F1`/`Alt+F2` zerrendako
  *Esteka* zatian. Idatzi biltegia tresnari emango zeniokeen bezala: karpeta bat, adibidez `/srv/backup`, edo urruneko
  bat, adibidez `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` edo `ssh://ann@nas/./borg`.
- Panel bateko biltegi-karpeta baten gainean, laster-menuko (eskuineko klikarekin) *Osagarriak > Ireki
  babeskopia-biltegi gisa*.

`Alt+H` teklak (Deskonektatu) ixten du, beste edozein konexio bezala.

## Zer erakusten den

| Non | Zer |
|---|---|
| Erroa | restic: une-argazki bakoitza, noiz egin zen eta bere ID laburraren arabera izendatuta (`2026-12-08_101500_ab12cd34`). borg: artxibo bakoitza bere izenarekin |
| Une-argazki baten barruan | Gorde zituen fitxategiak eta karpetak, beren tamaina, data eta baimenekin; estekek erakusten dute nora seinalatzen zuten |

restic-ek karpeta bat aldi berean zerrendatzen du; beraz, une-argazki erraldoi bat ere azkar irekitzen da. borg-ek
artxibo bat osorik bakarrik zerrenda dezake; beraz, borg artxibo batean lehen aldiz sartzean haren fitxategi-izen
guztiak irakurtzen dira (behin: zerrenda gordetzen da). Artxibo handi batek denbora pixka bat har dezake.

`F3` teklak fitxategi osoa ekartzen du lehenik, bi tresnetako batek ere ezin baitu fitxategi baten zati bat irakurri.

## Pasahitzak

Biltegia zifratuta dagoenean, Navigator-ek haren pasahitza eskatzen du (borg-ek pasaesaldia deitzen dio), eta *Gorde
gako-sortan* aukerak mahaigaineko gako-sortan gordetzen du. Tresnara bere ingurunearen bidez iristen da
(`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), inoiz ez beste programek ikus dezaketen komando-lerro batean.

Zure inguruneak dagoeneko ematen badio tresnari pasahitza (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` eta antzekoak), ez da ezer eskatzen.

Osagarriak restic biltegiak blokeatu gabe irakurtzen ditu (`--no-lock`); beraz, arakatu ditzake babeskopia bat egiten
ari den bitartean. borg-erako 1.x komando-lerroa erabiltzen da.
