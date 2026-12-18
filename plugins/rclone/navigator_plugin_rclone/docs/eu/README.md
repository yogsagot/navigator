# rclone

rclone osagarriak `rclone` komandoak ezagutzen duen edozein urruneko panel batean irekitzen du (Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, WebDAV zerbitzari bat eta beste hirurogeita hamar bat): arakatu ditzakezu, fitxategiak ikusi eta editatu, eta barrura eta kanpora kopiatu `F5` teklarekin. `rclone` komandoa behar du; hura gabe, bere sarrera grisez agertzen da.

## Urruneko bat irekitzea

`Tresnak > Esteka > rclone urrunekoa...` aukerak (edo `Alt+F1`/`Alt+F2` zerrendako *Esteka* zatiko *rclone urrunekoa* aukerak) beste protokoloen antzeko esteka-kudeatzaile bat irekitzen du (Laguntzaren *Konexioak* orria). Gordetako esteken azpian `rclone config` komandoak konfiguratu dituen urruneko guztiak zerrendatzen ditu, beren motarekin; aukeratu bat eta sakatu *Konektatu*. `Ctrl+R` teklak zerrenda berriro irakurtzen du.

- *Urrunekoa* urrunekoaren izena da, `rclone config` komandoak jarri zion bezalaxe.
- *Karpeta* panela hasten den lekua da; hutsik, urrunekoaren erroa.
- *Konfiguratu...* aukerak `rclone config` exekutatzen du leiho batean, urrunekoak konfiguratzeko, aldatzeko edo kentzeko.

Zifratuta gordetako rclone konfigurazio batek bere pasahitza behin eskatzen du, eta mahaigainaren gako-sortan gorde daiteke.

Komando-lerrotik: `nav rclone://REMOTE/dir`.

## Zer dabilen

Zerrendatzea, ikustea, editatzea, barrura eta kanpora kopiatzea, karpetak sortzea, izena aldatzea eta ezabatzea diskoan bezala dabiltza, zerbitzuak uzten duen neurrian: karpeta bati izena aldatu ezin dion urrunekoan, karpeta kopiatu eta jatorrizkoa ezabatzen da.
